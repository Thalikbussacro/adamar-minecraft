#!/usr/bin/env bash
# Sobe um servidor dedicado com um pack e confere se ele chega até o fim da carga.
# Usa a imagem itzg/minecraft-server, que instala NeoForge e lê o pack pelo packwiz.
# Só roda se o dono tiver aceitado o EULA da Mojang (arquivo ferramentas/eula-aceito).
#
# Variáveis: PACK (nome do pack) e TESTE ("<pack>.<teste>").
# Com um teste "mundo-N": usa a seed N de camadas/seeds.txt, pré-gera a área de
# camadas/mundo.env com o Chunksmith, grava o resumo do mundo (mundo.npz) e mede com
# ferramentas/mapa.py. RAIO_PEDIDO troca o raio de camadas/mundo.env.
# Se saida/guardado/mundo.npz já existir (mundo guardado de uma execução anterior), o
# servidor não sobe e só a medição é refeita.
set -uo pipefail
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
SAIDA="$RAIZ/saida"
mkdir -p "$SAIDA"
PACK="${PACK:-base}"
TESTE="${TESTE:-$PACK.servidor}"
NOME="${TESTE#*.}"
PASTA_PACK="$RAIZ/packs/$PACK"
REL="$SAIDA/$TESTE.md"
LIMITE_S="${LIMITE_S:-1200}"
GUARDADO="$SAIDA/guardado"
TMP="${RUNNER_TEMP:-/tmp}/adamar-$$"
mkdir -p "$TMP"

if [ ! -f "$RAIZ/ferramentas/eula-aceito" ]; then
  printf '# Servidor de teste\n\n- Resultado: PULADO. O EULA da Mojang ainda não foi aceito pelo dono.\n' > "$REL"
  cat "$REL"
  exit 0
fi

MC="$(python3 -c "import tomllib;print(tomllib.load(open('$PASTA_PACK/pack.toml','rb'))['versions']['minecraft'])")"
NEO="$(python3 -c "import tomllib;print(tomllib.load(open('$PASTA_PACK/pack.toml','rb'))['versions']['neoforge'])")"

MUNDO=0
SEED=""
N=""
RAIO=768
LIMITE_PREGERACAO_S=2400
if [[ "$NOME" == mundo-* ]]; then
  MUNDO=1
  N="${NOME#mundo-}"
  SEED="$(cat "$RAIZ"/camadas/seeds*.txt | awk -v n="$N" '$1==n {gsub(/"/,"",$2); print $2; exit}')"
  if [ -z "$SEED" ]; then
    printf '# Teste de mundo\n\n- Resultado: FALHA. A seed %s não existe em camadas/seeds*.txt.\n' "$N" > "$REL"
    cat "$REL"
    exit 1
  fi
  # shellcheck disable=SC1091
  . "$RAIZ/camadas/mundo.env"
  RAIO="${RAIO_PEDIDO:-$RAIO}"
  LIMITE_PREGERACAO_S="${LIMITE_PREGERACAO_PEDIDO:-$LIMITE_PREGERACAO_S}"
  # Ajustes do pack para o teste de mundo: raio, centro e limite (packs/<pack>/teste-de-mundo.env).
  CENTRO=""
  if [ -f "$PASTA_PACK/teste-de-mundo.env" ]; then
    # shellcheck disable=SC1091
    . "$PASTA_PACK/teste-de-mundo.env"
  fi
fi

mapa_py() {
  if [ ! -x "$TMP/venv/bin/python" ]; then
    python3 -m venv "$TMP/venv" >/dev/null 2>&1
    "$TMP/venv/bin/pip" -q install numpy scipy pillow > "$SAIDA/pip.log" 2>&1
  fi
  "$TMP/venv/bin/python" "$RAIZ/ferramentas/mapa.py" "$@"
}

estado="ok"
duracao=0
pregeracao="não pedida"
dur_p=0
reaproveitado=0
LOG="$SAIDA/servidor.log"

if [ "$MUNDO" = 1 ] && [ -s "$GUARDADO/mundo.npz" ] && [ -s "$GUARDADO/execucao.json" ]; then
  # Mundo guardado: só a medição é refeita.
  reaproveitado=1
  pregeracao="ok"
  cp "$GUARDADO/mundo.npz" "$SAIDA/mundo.npz"
  mkdir -p "$SAIDA/anexos"
  cp "$GUARDADO/execucao.json" "$SAIDA/anexos/execucao.json"
else
  # O pack é servido por HTTP local, porque a imagem espera um endereço de pack.toml.
  ( cd "$PASTA_PACK" && exec python3 -m http.server 8099 --bind 127.0.0.1 ) >/dev/null 2>&1 &
  HTTP_PID=$!
  sleep 1

  ENV_PACK=()
  if [ -f "$PASTA_PACK/servidor.env" ]; then
    grep -v -E '^\s*(#|$)' "$PASTA_PACK/servidor.env" > "$TMP/servidor.env"
    ENV_PACK=(--env-file "$TMP/servidor.env")
  fi
  # Datapack que precisa estar no mundo antes da criação (forma do mundo, por exemplo):
  # a imagem copia o que estiver em /datapacks para a pasta datapacks do mundo novo.
  VOL_DATAPACKS=()
  rm -rf "$TMP/datapacks"
  if [ -d "$PASTA_PACK/datapacks-do-mundo" ]; then
    cp -r "$PASTA_PACK/datapacks-do-mundo" "$TMP/datapacks"
    rm -f "$TMP/datapacks"/*.md
  fi
  # Lista de corte de biomas (packs/<pack>/corte-de-biomas.txt): o tipo de mundo ganha a tabela de biomas
  # por extenso, com os cortados trocados. Se o pack já tem um tipo de mundo próprio, a tabela entra nele.
  if [ -f "$PASTA_PACK/corte-de-biomas.txt" ]; then
    mkdir -p "$TMP/datapacks" "$SAIDA/anexos"
    corte_ok=1
    "$RAIZ/ferramentas/ci/relatorio-do-jogo.sh" "$MC" "$TMP/relatorio-do-jogo" > "$SAIDA/relatorio-do-jogo.log" 2>&1 || corte_ok=0
    tipo_do_pack="$(find "$TMP/datapacks" -path '*/data/ultraterraforged/worldgen/world_preset/ultraterraforged.json' | head -1)"
    base_tipo="${tipo_do_pack:-$RAIZ/presets/tipo-de-mundo-ultraterraforged.json}"
    if [ "$corte_ok" = 1 ]; then
      python3 "$RAIZ/ferramentas/biomas.py" montar "$TMP/relatorio-do-jogo/overworld.json" "$PASTA_PACK/corte-de-biomas.txt" \
        "$base_tipo" "$TMP/corte" > "$SAIDA/corte-de-biomas.log" 2>&1 || corte_ok=0
    fi
    if [ "$corte_ok" = 1 ]; then
      cp "$TMP/corte/corte-aplicado.json" "$SAIDA/anexos/corte-aplicado.json"
      if [ -n "$tipo_do_pack" ]; then
        cp "$TMP/corte/data/ultraterraforged/worldgen/world_preset/ultraterraforged.json" "$tipo_do_pack"
      else
        mkdir -p "$TMP/datapacks/adamar-biomas"
        cp -r "$TMP/corte/data" "$TMP/corte/pack.mcmeta" "$TMP/datapacks/adamar-biomas/"
      fi
    else
      echo "corte de biomas não aplicado" > "$SAIDA/anexos/corte-falhou.txt"
      cat "$SAIDA/relatorio-do-jogo.log" "$SAIDA/corte-de-biomas.log" 2>/dev/null | tail -30 >> "$SAIDA/anexos/corte-falhou.txt" || true
    fi
  fi
  if [ -d "$TMP/datapacks" ] && [ -n "$(ls -A "$TMP/datapacks")" ]; then
    chmod -R a+rX "$TMP/datapacks"
    lista="$(cd "$TMP/datapacks" && ls -1 | sed 's#^#/datapacks/#' | paste -sd, -)"
    VOL_DATAPACKS=(-v "$TMP/datapacks:/datapacks:ro" -e "DATAPACKS=$lista")
  fi
  docker rm -f adamar >/dev/null 2>&1 || true
  docker run -d --name adamar --network host "${ENV_PACK[@]}" "${VOL_DATAPACKS[@]}" \
    -e EULA=TRUE -e TYPE=NEOFORGE -e VERSION="$MC" -e NEOFORGE_VERSION="$NEO" \
    -e PACKWIZ_URL="http://127.0.0.1:8099/pack.toml" \
    -e MEMORY=8G -e MAX_TICK_TIME=-1 -e SERVER_PORT=25565 \
    -e SEED="$SEED" -e VIEW_DISTANCE=8 \
    itzg/minecraft-server:java21 >/dev/null

  console() { docker exec adamar rcon-cli "$@" 2>&1 | sed 's/\x1b\[[0-9;]*m//g'; }

  inicio=$SECONDS
  estado="tempo esgotado"
  while [ $((SECONDS - inicio)) -lt "$LIMITE_S" ]; do
    docker logs adamar > "$SAIDA/servidor.log" 2>&1 || true
    if grep -qE 'Done \([0-9.,]+s\)!' "$SAIDA/servidor.log"; then estado="ok"; break; fi
    if [ -z "$(docker ps -q --filter name=adamar)" ]; then estado="caiu"; break; fi
    sleep 10
  done
  duracao=$((SECONDS - inicio))

  if [ "$estado" = ok ] && [ "$MUNDO" = 1 ]; then
    {
      if [ -n "${CENTRO:-}" ]; then
        # shellcheck disable=SC2086
        { echo "> cs center $CENTRO"; console cs center $CENTRO; }
      else
        echo "> cs spawn";      console cs spawn
      fi
      echo "> cs shape square"; console cs shape square
      echo "> cs radius $RAIO"; console cs radius "$RAIO"
      echo "> cs start";        console cs start
    } >> "$SAIDA/servidor-comandos.txt"
    ini_p=$SECONDS
    pregeracao="tempo esgotado"
    while [ $((SECONDS - ini_p)) -lt "$LIMITE_PREGERACAO_S" ]; do
      docker logs adamar > "$SAIDA/servidor.log" 2>&1 || true
      if grep -q 'Task finished for' "$SAIDA/servidor.log"; then pregeracao="ok"; break; fi
      if [ -z "$(docker ps -q --filter name=adamar)" ]; then pregeracao="servidor caiu"; break; fi
      sleep 15
    done
    dur_p=$((SECONDS - ini_p))
    console save-all flush >> "$SAIDA/servidor-comandos.txt"
    sleep 8
  fi

  if [ "$estado" = ok ]; then
    for c in "list" "neoforge tps"; do
      echo "> $c" >> "$SAIDA/servidor-comandos.txt"
      console "$c" >> "$SAIDA/servidor-comandos.txt"
    done
    console stop >/dev/null
    sleep 15
  fi
  docker logs adamar > "$SAIDA/servidor.log" 2>&1 || true
  docker cp adamar:/data/mods "$TMP/mods-do-servidor" >/dev/null 2>&1 || true
  # Arquivos que o pack pede de volta do servidor, para leitura (por exemplo, a configuração que um mod grava).
  if [ -f "$PASTA_PACK/copiar-do-servidor.txt" ]; then
    mkdir -p "$SAIDA/anexos/servidor"
    grep -v -E '^\s*(#|$)' "$PASTA_PACK/copiar-do-servidor.txt" | while read -r caminho; do
      if [ "$caminho" = config ]; then
        # No teste de mundo da régua a pasta não entra: são muitos mundos e a configuração é a mesma.
        [ "$MUNDO" = 1 ] && continue
        # A pasta inteira entra filtrada: só arquivos de texto pequenos.
        rm -rf "$TMP/config-do-servidor"
        docker cp "adamar:/data/config" "$TMP/config-do-servidor" >/dev/null 2>&1 || true
        "$RAIZ/ferramentas/ci/guardar-config.sh" "$TMP/config-do-servidor" "$SAIDA/anexos/config"
        continue
      fi
      docker cp "adamar:/data/$caminho" "$SAIDA/anexos/servidor/" >/dev/null 2>&1 || echo "não achei $caminho" >> "$SAIDA/anexos/servidor/faltou.txt"
    done
  fi
  ls -1 "$TMP/mods-do-servidor" 2>/dev/null | grep -c '\.jar$' > "$SAIDA/mods-no-servidor.txt" || true
  docker cp adamar:/data/logs/latest.log "$SAIDA/servidor-latest.log" >/dev/null 2>&1 || true
  docker cp adamar:/data/crash-reports "$SAIDA/servidor-crash-reports" >/dev/null 2>&1 || true
  [ -s "$SAIDA/servidor-latest.log" ] && LOG="$SAIDA/servidor-latest.log"

  if [ "$MUNDO" = 1 ] && [ "$estado" = ok ]; then
    docker cp adamar:/data/world/region "$TMP/region" >/dev/null 2>&1 || true
    docker cp adamar:/data/server.properties "$SAIDA/server.properties" >/dev/null 2>&1 || true
    CENTRO="$(grep -o -E 'Center changed to -?[0-9]+, -?[0-9]+' "$SAIDA/servidor-comandos.txt" | head -1 | grep -o -E -- '-?[0-9]+' | tr '\n' ' ')"
    if ls "$TMP/region"/*.mca >/dev/null 2>&1 && [ -n "$CENTRO" ]; then
      du -sm "$TMP/region" | cut -f1 > "$SAIDA/tamanho-regiao.txt"
      # shellcheck disable=SC2086
      mapa_py ler "$TMP/region" "$SAIDA/mundo.npz" --centro $CENTRO --raio "$RAIO" > "$SAIDA/leitura.log" 2>&1 || true
    fi
    mkdir -p "$SAIDA/anexos"
    PACK="$PACK" TESTE="$TESTE" N="$N" SEED="$SEED" RAIO="$RAIO" CENTRO="$CENTRO" MC="$MC" NEO="$NEO" \
    DUR_P="$dur_p" PREGERACAO="$pregeracao" REGIAO_MB="$(cat "$SAIDA/tamanho-regiao.txt" 2>/dev/null || echo 0)" \
    python3 - "$LOG" "$SAIDA/anexos/execucao.json" <<'PY'
import json, os, re, sys
log = open(sys.argv[1], encoding="utf-8", errors="replace").read()
r = {"pack": os.environ["PACK"], "teste": os.environ["TESTE"], "seed_n": os.environ["N"],
     "seed": os.environ["SEED"], "raio": int(os.environ["RAIO"]),
     "centro": [int(v) for v in os.environ["CENTRO"].split()] or None,
     "minecraft": os.environ["MC"], "neoforge": os.environ["NEO"],
     "pregeracao": os.environ["PREGERACAO"], "espera_s": int(os.environ["DUR_P"]),
     "regiao_mb": int(os.environ["REGIAO_MB"] or 0)}
m = re.search(r"Done \(([0-9.,]+)s\)!", log)
r["carga_s"] = float(m.group(1).replace(",", ".")) if m else None
m = re.findall(r"Task finished for \S+ Processed: (\d+) chunks .*?Total time: (\d+):(\d+):(\d+) -- "
               r"(\d+) already generated \(skipped\), (\d+) newly generated", log)
if m:
    tot, h, mi, s, pulados, novos = m[-1]
    seg = int(h) * 3600 + int(mi) * 60 + int(s)
    r.update(chunks=int(tot), chunks_novos=int(novos), tarefa_s=seg,
             chunks_por_segundo=round(int(novos) / seg, 1) if seg else None)
r["erros_no_log"] = len(re.findall(r"/ERROR\]", log))
json.dump(r, open(sys.argv[2], "w", encoding="utf-8"), indent=2, ensure_ascii=False)
PY
    if [ "$pregeracao" = ok ] && [ -s "$SAIDA/mundo.npz" ]; then
      # Guarda o mundo lido para a medição poder ser refeita sem gerar de novo.
      mkdir -p "$GUARDADO"
      cp "$SAIDA/mundo.npz" "$GUARDADO/mundo.npz"
      cp "$SAIDA/anexos/execucao.json" "$GUARDADO/execucao.json"
    fi
  fi
  docker rm -f adamar >/dev/null 2>&1 || true
  kill "$HTTP_PID" >/dev/null 2>&1 || true
fi

mapa="não pedido"
if [ "$MUNDO" = 1 ] && [ "$estado" = ok ]; then
  mapa="falhou"
  if [ -s "$SAIDA/mundo.npz" ]; then
    mkdir -p "$SAIDA/anexos"
    FECHADO=()
    [ "${MUNDO_FECHADO:-0}" = 1 ] && FECHADO=(--fechado)
    if mapa_py analisar "$SAIDA/mundo.npz" "$SAIDA/anexos" --titulo "Pack $PACK, seed $N" "${FECHADO[@]}" > "$SAIDA/mapa.log" 2>&1; then
      mapa="ok"
    fi
    [ -f "$RAIZ/camadas/publicar-resumo" ] && cp "$SAIDA/mundo.npz" "$SAIDA/anexos/mundo.npz"
  fi
fi
rm -rf "$TMP"

RUIDO='Error loading class'
ESPERADOS="$(grep -L -E '^side *= *"client"' "$PASTA_PACK"/mods/*.pw.toml 2>/dev/null | wc -l)"
INSTALADOS="$(cat "$SAIDA/mods-no-servidor.txt" 2>/dev/null || echo 0)"
geral="OK"
[ "$estado" = ok ] || geral="FALHA ($estado)"
if [ "$geral" = OK ] && [ "$reaproveitado" = 0 ] && [ "$INSTALADOS" -lt "$ESPERADOS" ]; then
  geral="FALHA (o pack não foi instalado: $INSTALADOS arquivos na pasta mods, $ESPERADOS esperados)"
fi
if [ "$MUNDO" = 1 ] && [ "$estado" = ok ]; then
  [ "$pregeracao" = ok ] || geral="FALHA (pré-geração: $pregeracao)"
  [ "$mapa" = ok ] || [ "$geral" != OK ] || geral="FALHA (mapa: $mapa)"
fi
campo() { python3 -c "import json,sys;print(json.load(open(sys.argv[1])).get(sys.argv[2],'?'))" "$SAIDA/anexos/execucao.json" "$1" 2>/dev/null || echo '?'; }
{
  if [ "$MUNDO" = 1 ]; then echo "# Teste de mundo"; else echo "# Servidor de teste"; fi
  echo
  echo "- Resultado: $geral"
  echo "- Pack $PACK, Minecraft $MC, NeoForge $NEO"
  if [ "$reaproveitado" = 1 ]; then
    echo "- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita."
  else
    echo "- Tempo até a carga: ${duracao}s"
    echo "- Linha de carga: $(grep -m1 -o -E 'Done \([0-9.,]+s\)!' "$LOG" || true)"
    echo "- Erros no log: $(grep -c -E '/ERROR\]' "$LOG" || true)"
    echo "- Avisos no log: $(grep -c -E '/WARN\]' "$LOG" || true)"
    echo "- Arquivos .jar na pasta mods do servidor: $INSTALADOS. Mods de servidor no pack: $ESPERADOS"
  fi
  if [ "$MUNDO" = 1 ]; then
    echo "- Seed $N: \"$SEED\""
    echo "- Pré-geração: $pregeracao. Raio de $RAIO blocos em volta de $(campo centro)"
    echo "- Chunks novos: $(campo chunks_novos), em $(campo tarefa_s)s. Ritmo: $(campo chunks_por_segundo) chunks por segundo"
    echo "- Tamanho da pasta de regiões: $(campo regiao_mb) MB"
    echo "- Mapa: $mapa"
  fi
  if ls "$SAIDA"/servidor-crash-reports/* >/dev/null 2>&1; then
    echo
    echo "## Relatório de falha"
    echo
    echo '```'
    head -60 "$(ls -t "$SAIDA"/servidor-crash-reports/* | head -1)"
    echo '```'
  fi
  if [ "$reaproveitado" = 0 ]; then
    echo
    echo "## Primeiros erros"
    echo
    echo '```'
    grep -n -E '/ERROR\]|Exception|Mod loading has failed|Missing or unsupported mandatory dependencies' "$LOG" \
      | grep -v -E "$RUIDO" | head -25 | cut -c1-260
    echo '```'
    # Contexto da primeira exceção, para saber de quem é sem baixar o log inteiro.
    primeira="$(grep -n -E 'Exception' "$LOG" | grep -v -E "$RUIDO" | head -1 | cut -d: -f1)"
    if [ -n "$primeira" ]; then
      echo
      echo "## Contexto da primeira exceção"
      echo
      echo '```'
      sed -n "$((primeira > 6 ? primeira - 6 : 1)),$((primeira + 14))p" "$LOG" | cut -c1-240
      echo '```'
    fi
  fi
  if [ "$geral" != OK ]; then
    if [ "$reaproveitado" = 0 ]; then
      echo
      echo "## Fim do log"
      echo
      echo '```'
      tail -30 "$LOG" | cut -c1-260
      echo '```'
    fi
    for f in leitura.log mapa.log; do
      if [ -s "$SAIDA/$f" ]; then
        echo
        echo "## Saída de $f"
        echo
        echo '```'
        tail -25 "$SAIDA/$f" | cut -c1-260
        echo '```'
      fi
    done
  fi
  if [ "$reaproveitado" = 0 ] && [ -s "$PASTA_PACK/observar.txt" ]; then
    echo
    echo "## Linhas observadas"
    echo
    echo "Total: $(grep -c -i -E -f "$PASTA_PACK/observar.txt" "$LOG" || true)"
    echo
    echo '```'
    grep -i -E -f "$PASTA_PACK/observar.txt" "$LOG" | head -8 | cut -c1-240
    echo '```'
  fi
  if [ -s "$SAIDA/servidor-comandos.txt" ]; then
    echo
    echo "## Comandos no servidor"
    echo
    echo '```'
    head -40 "$SAIDA/servidor-comandos.txt" | cut -c1-200
    echo '```'
  fi
  if [ -s "$SAIDA/anexos/metricas.md" ]; then
    echo
    sed -e 's/^## /### /' -e 's/^# /## Medidas: /' \
        -e "s#](mapa.jpg)#]($TESTE/mapa.jpg)#" -e "s#](analise.jpg)#]($TESTE/analise.jpg)#" \
        -e "s#](biomas.png)#]($TESTE/biomas.png)#" "$SAIDA/anexos/metricas.md"
  fi
} > "$REL"
cat "$REL"
[ "$geral" = OK ]
