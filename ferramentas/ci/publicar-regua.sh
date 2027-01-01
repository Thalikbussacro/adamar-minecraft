#!/usr/bin/env bash
# Publica de uma vez, no ramo ci-relatorios, todos os relatórios de uma régua:
# os de cada mundo, baixados dos artefatos dos trabalhos, e o resumo com o mosaico.
# Um envio só evita a disputa de trinta trabalhos empurrando no mesmo ramo.
# Uso: ferramentas/ci/publicar-regua.sh <pasta com os artefatos juntos> <python com Pillow>
set -euo pipefail
ARTEFATOS="$(realpath "${1:?pasta dos artefatos}")"
PY="${2:-python3}"
RAIZ="$(cd "$(dirname "$0")/../.." && pwd)"
SHA="${FONTE_SHA:-$(git rev-parse HEAD)}"
URL="https://x-access-token:${GITHUB_TOKEN:?}@github.com/${GITHUB_REPOSITORY:?}.git"
TMP="$(mktemp -d)"
git clone --quiet --depth 1 --branch ci-relatorios "$URL" "$TMP"
git -C "$TMP" config user.name "adamar-ci"
git -C "$TMP" config user.email "adamar-ci@users.noreply.github.com"
for tentativa in 1 2 3 4 5 6 7 8; do
  mkdir -p "$TMP/$SHA"
  cp -r "$ARTEFATOS/." "$TMP/$SHA/" 2>/dev/null || true
  rm -rf "$RAIZ/saida/regua" "$RAIZ/saida/regua.md"
  "$PY" "$RAIZ/ferramentas/ci/regua-resumo.py" "$TMP/$SHA" "$RAIZ/saida"
  cp "$RAIZ/saida/regua.md" "$TMP/$SHA/regua.md"
  mkdir -p "$TMP/$SHA/regua"
  cp -r "$RAIZ/saida/regua/." "$TMP/$SHA/regua/"
  # A régua também fica na raiz do ramo, com os endereços apontando para a pasta da rodada.
  sed -E "s#\]\(([^)h#][^)]*)\)#](${SHA}/\1)#g" "$TMP/$SHA/regua.md" > "$TMP/REGUA.md"
  git -C "$TMP" add -A
  git -C "$TMP" commit --quiet -m "régua de ${SHA:0:7}" || true
  if git -C "$TMP" push --quiet origin ci-relatorios 2>/dev/null; then
    echo "régua publicada em ci-relatorios/$SHA"
    exit 0
  fi
  git -C "$TMP" fetch --quiet origin ci-relatorios
  git -C "$TMP" reset --quiet --hard origin/ci-relatorios
  sleep $((tentativa * 2 + RANDOM % 5))
done
echo "não foi possível publicar a régua" >&2
exit 1
