#!/usr/bin/env bash
# Instala o pack numa pasta de jogo, com o instalador do packwiz.
# Uso: PACK=<nome do pack> ferramentas/instalar-pack.sh <pasta de destino> <client|server>
set -euo pipefail
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
DEST="${1:?pasta de destino}"
LADO="${2:-client}"
mkdir -p "$DEST"
BOOT="$DEST/packwiz-installer-bootstrap.jar"
if [ ! -s "$BOOT" ]; then
  # O gh vem instalado nos executores do GitHub e acha o arquivo pelo padrão do nome.
  if command -v gh >/dev/null 2>&1 && [ -n "${GH_TOKEN:-${GITHUB_TOKEN:-}}" ]; then
    GH_TOKEN="${GH_TOKEN:-$GITHUB_TOKEN}" gh release download --repo packwiz/packwiz-installer-bootstrap \
      --pattern '*.jar' --dir "$DEST/.boot" --clobber || true
    primeiro="$(ls "$DEST/.boot"/*.jar 2>/dev/null | head -1 || true)"
    [ -n "$primeiro" ] && mv "$primeiro" "$BOOT"
    rm -rf "$DEST/.boot"
  fi
  if [ ! -s "$BOOT" ]; then
    curl -fsSL -o "$BOOT" \
      https://github.com/packwiz/packwiz-installer-bootstrap/releases/latest/download/packwiz-installer-bootstrap.jar
  fi
fi
cd "$DEST"
java -jar packwiz-installer-bootstrap.jar -g -s "$LADO" "$RAIZ/packs/${PACK:-base}/pack.toml"
echo "Mods instalados em $DEST/mods:"
ls -1 mods 2>/dev/null | sed 's/^/  /' || echo "  (nenhum)"
