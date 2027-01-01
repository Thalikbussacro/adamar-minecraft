#!/usr/bin/env bash
# Repete num Windows limpo o que o Prism Launcher faz ao abrir a instância:
# roda o packwiz-installer-bootstrap com o endereço público do pack e confere o que chegou.
# Roda duas vezes: a primeira baixa tudo, a segunda é a abertura seguinte do jogo.
set -uo pipefail
RAIZ="$(cd "$(dirname "$0")/../.." && pwd)"
SAIDA="$RAIZ/saida"
mkdir -p "$SAIDA"
REL="$SAIDA/instalacao.md"
PACKS="$(grep -E '^packs:' "$RAIZ/instalacao/pedido.txt" | head -1 | cut -d: -f2)"
[ -n "${PACKS// /}" ] || PACKS="a"
GERAL=OK
CORPO=""
BOOT="$RAIZ/packwiz-installer-bootstrap.jar"
curl -fsSL -o "$BOOT" https://github.com/packwiz/packwiz-installer-bootstrap/releases/latest/download/packwiz-installer-bootstrap.jar \
  || GERAL="FALHA (não baixou o packwiz-installer-bootstrap)"
for P in $PACKS; do
  DEST="$RAIZ/instalar-$P"
  mkdir -p "$DEST"
  cp "$BOOT" "$DEST/" 2>/dev/null
  cd "$DEST" || continue
  URL="https://raw.githubusercontent.com/${GITHUB_REPOSITORY:-Thalikbussacro/adamar-minecraft}/main/packs/$P/pack.toml"
  t0=$(date +%s)
  java -jar packwiz-installer-bootstrap.jar -g -s client "$URL" > "$SAIDA/instalacao-$P-1.log" 2>&1
  rc1=$?
  if grep -q "response code: 403" "$SAIDA/instalacao-$P-1.log"; then
    # Limite da API do GitHub por endereço, comum nos executores. No computador do dono não acontece.
    sleep 45
    java -jar packwiz-installer-bootstrap.jar -g -s client "$URL" > "$SAIDA/instalacao-$P-1.log" 2>&1
    rc1=$?
  fi
  t1=$(( $(date +%s) - t0 ))
  t0=$(date +%s)
  java -jar packwiz-installer-bootstrap.jar -g -s client "$URL" > "$SAIDA/instalacao-$P-2.log" 2>&1
  rc2=$?
  t2=$(( $(date +%s) - t0 ))
  esperados="$(grep -L -E '^side *= *"server"' "$RAIZ/packs/$P"/mods/*.pw.toml 2>/dev/null | wc -l | tr -d ' ')"
  chegaram="$(ls -1 mods 2>/dev/null | grep -c '\.jar$' || true)"
  tamanho="$(du -sm mods 2>/dev/null | cut -f1)"
  situacao=OK
  [ "$rc1" = 0 ] && [ "$rc2" = 0 ] || situacao="FALHA (o instalador saiu com $rc1 e $rc2)"
  [ "$situacao" = OK ] && [ "${chegaram:-0}" -lt "${esperados:-0}" ] && situacao="FALHA ($chegaram arquivos na pasta mods, $esperados esperados)"
  [ "$situacao" = OK ] || GERAL="FALHA"
  CORPO+="
## Pack $P

- Endereço: \`$URL\`
- Situação: $situacao
- Mods de cliente esperados: $esperados. Arquivos .jar na pasta mods: ${chegaram:-0}, com ${tamanho:-0} MB
- Primeira instalação: $t1 segundos. Segunda abertura: $t2 segundos
- Arquivos de configuração que chegaram: $(find config -type f 2>/dev/null | wc -l | tr -d ' ')
- Preset de terreno presente: $([ -f config/ultraterraforged/modpack-presets/adamar.json ] && echo sim || echo não)
- Teclas de fábrica presentes (config/yosbr/options.txt): $([ -f config/yosbr/options.txt ] && echo sim || echo não)
- Pacotes de recurso: $(ls -1 resourcepacks 2>/dev/null | tr '\n' ' ')
- Shaders: $(ls -1 shaderpacks 2>/dev/null | tr '\n' ' ')

Fim da primeira instalação:

\`\`\`
$(tail -12 "$SAIDA/instalacao-$P-1.log" | cut -c1-220)
\`\`\`

Segunda abertura:

\`\`\`
$(tail -6 "$SAIDA/instalacao-$P-2.log" | cut -c1-220)
\`\`\`
"
done
{
  echo "# Instalação em Windows pelo endereço público"
  echo
  echo "- Resultado: $GERAL"
  echo "- Sistema: $(cmd.exe //c ver 2>/dev/null | tr -d '\r' | grep -v '^$' | head -1)"
  echo "- Java: $(java -version 2>&1 | head -1)"
  echo "- O que o teste faz: roda o packwiz-installer-bootstrap com o endereço público do pack, como o Prism Launcher faz ao abrir a instância. Não abre o jogo."
  echo "$CORPO"
} > "$REL"
cat "$REL"
[ "$GERAL" = OK ]
