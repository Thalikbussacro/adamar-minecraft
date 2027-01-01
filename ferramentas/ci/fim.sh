#!/usr/bin/env bash
# Grava o resumo da rodada. É o sinal de que a rodada terminou.
set -euo pipefail
mkdir -p saida
{
  echo "# Fim da rodada"
  echo
  echo "- commit de origem: ${FONTE_SHA:-?}"
  echo "- ramo: ${GITHUB_REF_NAME:-?}"
  echo "- montar: ${R_MONTAR:-?}"
  echo "- testes: ${R_TESTE:-?}"
  echo "- execução: ${GITHUB_SERVER_URL:-}/${GITHUB_REPOSITORY:-}/actions/runs/${GITHUB_RUN_ID:-}"
  echo "- terminou em: $(date -u '+%d/%m/%Y %H:%M') UTC"
} > saida/fim.md
ferramentas/publicar-relatorio.sh fim saida/fim.md
