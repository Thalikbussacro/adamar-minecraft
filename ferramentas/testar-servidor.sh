#!/usr/bin/env bash
# Sobe um servidor dedicado com o pack e confere se ele chega até o fim da carga.
# Usa a imagem itzg/minecraft-server, que instala NeoForge e lê o pack pelo packwiz.
# Só roda se o dono tiver aceitado o EULA da Mojang (arquivo ferramentas/eula-aceito).
set -uo pipefail
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
SAIDA="$RAIZ/saida"
mkdir -p "$SAIDA"
PACK="${PACK:-base}"
TESTE="${TESTE:-$PACK.servidor}"
PASTA_PACK="$RAIZ/packs/$PACK"
REL="$SAIDA/$TESTE.md"
LIMITE_S="${LIMITE_S:-1200}"

if [ ! -f "$RAIZ/ferramentas/eula-aceito" ]; then
  printf '# Servidor de teste\n\n- Resultado: PULADO. O EULA da Mojang ainda não foi aceito pelo dono.\n' > "$REL"
  cat "$REL"
  exit 0
fi

MC="$(python3 -c "import tomllib,sys;print(tomllib.load(open('$PASTA_PACK/pack.toml','rb'))['versions']['minecraft'])")"
NEO="$(python3 -c "import tomllib,sys;print(tomllib.load(open('$PASTA_PACK/pack.toml','rb'))['versions']['neoforge'])")"

# O pack é servido por HTTP local, porque a imagem espera um endereço de pack.toml.
( cd "$PASTA_PACK" && exec python3 -m http.server 8099 --bind 127.0.0.1 ) >/dev/null 2>&1 &
HTTP_PID=$!
sleep 1

docker rm -f adamar >/dev/null 2>&1 || true
ENV_PACK=()
if [ -f "$PASTA_PACK/servidor.env" ]; then
  grep -v -E '^\s*(#|$)' "$PASTA_PACK/servidor.env" > "$SAIDA/servidor.env"
  ENV_PACK=(--env-file "$SAIDA/servidor.env")
fi
docker run -d --name adamar --network host "${ENV_PACK[@]}" \
  -e EULA=TRUE -e TYPE=NEOFORGE -e VERSION="$MC" -e NEOFORGE_VERSION="$NEO" \
  -e PACKWIZ_URL="http://127.0.0.1:8099/pack.toml" \
  -e MEMORY=6G -e MAX_TICK_TIME=-1 -e SERVER_PORT=25565 \
  -e SEED="${SEED:-}" -e VIEW_DISTANCE=8 \
  itzg/minecraft-server:java21 >/dev/null

inicio=$SECONDS
estado="tempo esgotado"
while [ $((SECONDS - inicio)) -lt "$LIMITE_S" ]; do
  docker logs adamar > "$SAIDA/servidor.log" 2>&1 || true
  if grep -qE 'Done \([0-9.,]+s\)!' "$SAIDA/servidor.log"; then estado="ok"; break; fi
  if [ -z "$(docker ps -q --filter name=adamar)" ]; then estado="caiu"; break; fi
  sleep 10
done
duracao=$((SECONDS - inicio))

if [ "$estado" = "ok" ]; then
  for c in "list" "neoforge tps" "neoforge mods"; do
    echo "> $c" >> "$SAIDA/servidor-comandos.txt"
    docker exec adamar rcon-cli "$c" >> "$SAIDA/servidor-comandos.txt" 2>&1 || true
  done
  docker exec adamar rcon-cli stop >/dev/null 2>&1 || true
  sleep 15
fi
docker logs adamar > "$SAIDA/servidor.log" 2>&1 || true
docker cp adamar:/data/logs/latest.log "$SAIDA/servidor-latest.log" >/dev/null 2>&1 || true
docker cp adamar:/data/crash-reports "$SAIDA/servidor-crash-reports" >/dev/null 2>&1 || true
if [ -f "$RAIZ/camadas/amostra-regiao" ] && [ "$estado" = ok ]; then
  # Amostra pequena do mundo gerado, para desenvolver o leitor de mapas.
  mkdir -p "$SAIDA/anexos" "$SAIDA/mundo-tmp"
  docker cp adamar:/data/world/region "$SAIDA/mundo-tmp/region" >/dev/null 2>&1 || true
  docker cp adamar:/data/world/level.dat "$SAIDA/anexos/level.dat" >/dev/null 2>&1 || true
  ls -S "$SAIDA/mundo-tmp/region"/*.mca 2>/dev/null | head -2 | while read -r f; do
    [ "$(stat -c %s "$f")" -le 6000000 ] && cp "$f" "$SAIDA/anexos/"
  done
  ls -la "$SAIDA/mundo-tmp/region" > "$SAIDA/anexos/lista-regioes.txt" 2>&1 || true
  rm -rf "$SAIDA/mundo-tmp"
fi
docker rm -f adamar >/dev/null 2>&1 || true
kill "$HTTP_PID" >/dev/null 2>&1 || true

LOG="$SAIDA/servidor-latest.log"
[ -s "$LOG" ] || LOG="$SAIDA/servidor.log"
{
  echo "# Servidor de teste"
  echo
  echo "- Resultado: $( [ "$estado" = ok ] && echo OK || echo "FALHA ($estado)" )"
  echo "- Pack $PACK, Minecraft $MC, NeoForge $NEO"
  echo "- Tempo até o fim: ${duracao}s"
  echo "- Linha de carga: $(grep -m1 -E 'Done \([0-9.,]+s\)!' "$LOG" | tail -c 120 || true)"
  echo "- Erros no log: $(grep -c -E '\[[^]]*ERROR\]|/ERROR\]' "$LOG" || true)"
  echo "- Avisos no log: $(grep -c -E '/WARN\]' "$LOG" || true)"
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
  grep -n -E '/ERROR\]|Exception|Mod loading has failed|Missing or unsupported mandatory dependencies' "$LOG" | head -25 | cut -c1-260
  echo '```'
  echo
  if [ "$estado" != ok ]; then
    echo "## Fim do log"
    echo
    echo '```'
    tail -30 "$LOG" | cut -c1-260
    echo '```'
  fi
  if [ -s "$SAIDA/servidor-comandos.txt" ]; then
    echo
    echo "## Comandos no servidor"
    echo
    echo '```'
    sed 's/\x1b\[[0-9;]*m//g' "$SAIDA/servidor-comandos.txt" | head -60 | cut -c1-200
    echo '```'
  fi
} > "$REL"
cat "$REL"
[ "$estado" = ok ]
