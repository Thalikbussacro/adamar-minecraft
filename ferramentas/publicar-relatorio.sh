#!/usr/bin/env bash
# Publica um relatório no ramo ci-relatorios, em <commit de origem>/<nome>.md.
# O ramo serve só para leitura do resultado das rodadas. Não entra no pack.
# Uso: ferramentas/publicar-relatorio.sh <nome> <arquivo.md> [pasta de anexos]
# Os anexos (imagens, amostras) vão para <commit>/<nome>/.
set -euo pipefail
NOME="${1:?nome do relatório}"
ARQ="${2:?arquivo do relatório}"
SHA="${FONTE_SHA:-$(git rev-parse HEAD)}"
if [ ! -s "$ARQ" ]; then
  mkdir -p "$(dirname "$ARQ")"
  printf '# %s\n\n- Resultado: SEM RELATÓRIO. A etapa parou antes de escrever.\n' "$NOME" > "$ARQ"
fi
ARQ_ABS="$(realpath "$ARQ")"
ANEXOS="${3:-}"
[ -n "$ANEXOS" ] && [ -d "$ANEXOS" ] && ANEXOS="$(realpath "$ANEXOS")" || ANEXOS=""
URL="https://x-access-token:${GITHUB_TOKEN:?}@github.com/${GITHUB_REPOSITORY:?}.git"
TMP="$(mktemp -d)"
if ! git clone --quiet --depth 1 --branch ci-relatorios "$URL" "$TMP" 2>/dev/null; then
  git init --quiet "$TMP"
  git -C "$TMP" remote add origin "$URL"
  git -C "$TMP" checkout --quiet --orphan ci-relatorios
fi
cd "$TMP"
git config user.name "adamar-ci"
git config user.email "adamar-ci@users.noreply.github.com"
for tentativa in $(seq 1 "${TENTATIVAS:-20}"); do
  mkdir -p "$SHA"
  cp "$ARQ_ABS" "$SHA/$NOME.md"
  if [ -n "$ANEXOS" ]; then mkdir -p "$SHA/$NOME"; cp -r "$ANEXOS/." "$SHA/$NOME/"; fi
  if [ "$NOME" = "fim" ]; then cp "$SHA/fim.md" ULTIMO.md; fi
  # A régua também fica na raiz do ramo, com os endereços apontando para a pasta da rodada.
  if [ "$NOME" = "regua" ]; then
    sed -E "s#\]\(([^)h#][^)]*)\)#](${SHA}/\1)#g" "$SHA/regua.md" > REGUA.md
  fi
  git add -A
  git commit --quiet -m "relatório $NOME de ${SHA:0:7}" || true
  if git push --quiet origin ci-relatorios 2>/dev/null; then
    echo "relatório $NOME publicado em ci-relatorios/$SHA"
    exit 0
  fi
  # Outra etapa publicou antes: alinhar com o ramo e tentar de novo.
  git fetch --quiet origin ci-relatorios
  git reset --quiet --hard origin/ci-relatorios
  sleep $(( (tentativa > 6 ? 6 : tentativa) * 2 + RANDOM % 9 ))
done
echo "não foi possível publicar o relatório $NOME" >&2
exit 1
