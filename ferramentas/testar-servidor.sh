#!/usr/bin/env bash
# Sobe um servidor dedicado com um pack e confere se ele chega até o fim da carga.
# Usa a imagem itzg/minecraft-server, que instala NeoForge e lê o pack pelo packwiz.
# Só roda se o dono tiver aceitado o EULA da Mojang (arquivo ferramentas/eula-aceito).
#
# Variáveis: PACK (nome do pack) e TESTE ("<pack>.<teste>").
# Com um teste "mundo-N": usa a seed N de camadas/seeds.txt, pré-gera a área de
# camadas/mundo.env com o Chunksmith e desenha o mapa com ferramentas/mapa.py.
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
RAIO=768
LIMITE_PREGERACAO_S=2400
if [[ "$NOME" == mundo-* ]]; then
  MUNDO=1
  N="${NOME#mundo-}"
  SEED="$(awk -v n="$N" '$1==n {gsub(/"/,"",$2); print $2}' "$RAIZ/camadas/seeds.txt")"
  if [ -z "$SEED" ]; then
    printf '# Teste de mundo\n\n- Resultado: FALHA. A seed %s não existe em camadas/seeds.txt.\n' "$N" > "$REL"
    cat "$REL"
    exit 1
  fi
  # shellcheck disable=SC1091
  . "$RAIZ/camadas/mundo.env"
fi

# O pack é servido por HTTP local, porque a imagem espera um endereço de pack.toml.
( cd "$PASTA_PACK" && exec python3 -m http.server 8099 --bind 127.0.0.1 ) >/dev/null 2>&1 &
HTTP_PID=$!
sleep 1

ENV_PACK=()
if [ -f "$PASTA_PACK/servidor.env" ]; then
  grep -v -E '^\s*(#|$)' "$PASTA_PACK/servidor.env" > "$TMP/servidor.env"
  ENV_PACK=(--env-file "$TMP/servidor.env")
fi
docker rm -f adamar >/dev/null 2>&1 || true
docker run -d --name adamar --network host "${ENV_PACK[@]}" \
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

pregeracao="não pedida"
dur_p=0
if [ "$estado" = ok ] && [ "$MUNDO" = 1 ]; then
  {
    echo "> cs spawn";        console cs spawn
    echo "> cs shape square"; console cs shape square
    echo "> cs radius $RAIO"; console cs radius "$RAIO"
    echo "> cs start";        console cs start
    echo "> cs confirm";      console cs confirm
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
docker cp adamar:/data/logs/latest.log "$SAIDA/servidor-latest.log" >/dev/null 2>&1 || true
docker cp adamar:/data/crash-reports "$SAIDA/servidor-crash-reports" >/dev/null 2>&1 || true

mapa="não pedido"
if [ "$MUNDO" = 1 ] && [ "$estado" = ok ]; then
  mapa="falhou"
  docker cp adamar:/data/world/region "$TMP/region" >/dev/null 2>&1 || true
  docker cp adamar:/data/server.properties "$SAIDA/server.properties" >/dev/null 2>&1 || true
  if ls "$TMP/region"/*.mca >/dev/null 2>&1; then
    python3 -m venv "$TMP/venv" >/dev/null 2>&1 && "$TMP/venv/bin/pip" -q install numpy scipy pillow > "$SAIDA/pip.log" 2>&1
    mkdir -p "$SAIDA/anexos"
    if "$TMP/venv/bin/python" "$RAIZ/ferramentas/mapa.py" "$TMP/region" "$SAIDA/anexos" \
         --titulo "Pack $PACK, seed $N" > "$SAIDA/mapa.log" 2>&1; then
      mapa="ok"
    fi
    du -sh "$TMP/region" | cut -f1 > "$SAIDA/tamanho-regiao.txt"
  fi
fi
docker rm -f adamar >/dev/null 2>&1 || true
kill "$HTTP_PID" >/dev/null 2>&1 || true
rm -rf "$TMP"

LOG="$SAIDA/servidor-latest.log"
[ -s "$LOG" ] || LOG="$SAIDA/servidor.log"
RUIDO='Error loading class'
geral="OK"
[ "$estado" = ok ] || geral="FALHA ($estado)"
if [ "$MUNDO" = 1 ] && [ "$estado" = ok ]; then
  [ "$pregeracao" = ok ] || geral="FALHA (pré-geração: $pregeracao)"
  [ "$mapa" = ok ] || [ "$geral" != OK ] || geral="FALHA (mapa: $mapa)"
fi
{
  if [ "$MUNDO" = 1 ]; then echo "# Teste de mundo"; else echo "# Servidor de teste"; fi
  echo
  echo "- Resultado: $geral"
  echo "- Pack $PACK, Minecraft $MC, NeoForge $NEO"
  echo "- Tempo até a carga: ${duracao}s"
  echo "- Linha de carga: $(grep -m1 -o -E 'Done \([0-9.,]+s\)!' "$LOG" || true)"
  echo "- Erros no log: $(grep -c -E '/ERROR\]' "$LOG" || true)"
  echo "- Avisos no log: $(grep -c -E '/WARN\]' "$LOG" || true)"
  if [ "$MUNDO" = 1 ]; then
    echo "- Seed $N: \"$SEED\""
    echo "- Pré-geração: $pregeracao, raio de $RAIO blocos a partir do ponto de nascimento, ${dur_p}s"
    echo "- Fim da tarefa: $(grep -o 'Task finished for.*' "$LOG" | tail -1 | cut -c1-200)"
    echo "- Último ritmo informado: $(grep -o 'Rate: [0-9.,]* cps' "$LOG" | tail -1)"
    echo "- Tamanho da pasta de regiões: $(cat "$SAIDA/tamanho-regiao.txt" 2>/dev/null || echo '?')"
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
  echo
  echo "## Primeiros erros"
  echo
  echo '```'
  grep -n -E '/ERROR\]|Exception|Mod loading has failed|Missing or unsupported mandatory dependencies' "$LOG" \
    | grep -v -E "$RUIDO" | head -25 | cut -c1-260
  echo '```'
  if [ "$geral" != OK ]; then
    echo
    echo "## Fim do log"
    echo
    echo '```'
    tail -30 "$LOG" | cut -c1-260
    echo '```'
    if [ -s "$SAIDA/mapa.log" ]; then
      echo
      echo "## Saída do desenho do mapa"
      echo
      echo '```'
      tail -20 "$SAIDA/mapa.log" | cut -c1-260
      echo '```'
    fi
  fi
  if [ -s "$PASTA_PACK/observar.txt" ]; then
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
    sed -e 's/^# /## Medidas: /' -e "s#](mapa.jpg)#]($TESTE/mapa.jpg)#" -e "s#](biomas.png)#]($TESTE/biomas.png)#" "$SAIDA/anexos/metricas.md"
  fi
} > "$REL"
cat "$REL"
[ "$geral" = OK ]
