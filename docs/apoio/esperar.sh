#!/usr/bin/env bash
# Espera o fim de uma rodada do fluxo, olhando o ramo ci-relatorios.
# Uso: esperar.sh <commit de origem> [segundos] [arquivo que encerra a espera]
R="$(cd "$(dirname "$0")/../.." && pwd)"; SHA="$1"; LIM="${2:-540}"; ALVO="${3:-fim.md}"; ini=$SECONDS; arquivos=""
while [ $((SECONDS-ini)) -lt "$LIM" ]; do
  if git -C $R fetch -q origin "+refs/heads/ci-relatorios:refs/remotes/origin/ci-relatorios" 2>/dev/null; then
    arquivos="$(git -C $R ls-tree -r --name-only origin/ci-relatorios -- "$SHA" 2>/dev/null | sed "s#^$SHA/##" | tr '\n' ' ')"
    if echo " $arquivos" | grep -q " $ALVO "; then echo "PRONTO em $((SECONDS-ini))s: $arquivos"; exit 0; fi
  fi
  sleep 30
done
echo "AINDA RODANDO depois de ${LIM}s. Publicados até agora: ${arquivos:-nada}"; exit 1
