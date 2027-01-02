#!/usr/bin/env bash
# Mostra de forma curta os relatórios de uma rodada. Uso: ler.sh <commit> [ramo de relatórios]
R="$(cd "$(dirname "$0")/../.." && pwd)"; S="$1"
git -C $R fetch -q origin "+refs/heads/ci-relatorios:refs/remotes/origin/ci-relatorios" 2>/dev/null
for f in $(git -C $R ls-tree -r --name-only origin/ci-relatorios -- "$S" | sed "s#^$S/##"); do
  case "$f" in
    fim.md) echo "== fim: $(git -C $R show origin/ci-relatorios:$S/$f | grep -E '^- (montar|testes|ramo)' | tr '\n' ' ')";;
    montagem.md) echo "== montagem: $(git -C $R show origin/ci-relatorios:$S/$f | grep -c '^- OK') ok, $(git -C $R show origin/ci-relatorios:$S/$f | grep -c '^- FALHA') falhas"; git -C $R show origin/ci-relatorios:$S/$f | grep -E '^- (OK|FALHA)|^  - `|^  [A-Za-z]' | grep -v "já aplicado" | cut -c1-230 | head -40;;
    *.md) echo "== $f"; git -C $R show origin/ci-relatorios:$S/$f | awk '/^## Fim do log/{exit} {print}' | grep -v '^$' | cut -c1-230 | head -${LINHAS:-28};;
    *) echo "== arquivo: $f";;
  esac
done
