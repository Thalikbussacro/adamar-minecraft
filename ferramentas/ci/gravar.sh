#!/usr/bin/env bash
# Grava no ramo os metadados que a montagem gerou e informa o commit aos passos seguintes.
set -euo pipefail
git config user.name "adamar-ci"
git config user.email "adamar-ci@users.noreply.github.com"
git add -A packs camadas docs
if ! git diff --cached --quiet; then
  git commit -m "chore: atualiza metadados do pack pela montagem automática"
  git pull --rebase origin "$GITHUB_REF_NAME"
  git push origin "HEAD:$GITHUB_REF_NAME"
fi
echo "sha=$(git rev-parse HEAD)" >> "$GITHUB_OUTPUT"
