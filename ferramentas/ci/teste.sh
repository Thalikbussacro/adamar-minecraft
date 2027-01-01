#!/usr/bin/env bash
# Roda uma fase de um teste da rodada. O nome do teste vem na variável TESTE.
# Uso: ferramentas/ci/teste.sh <preparar|concluir>
set -uo pipefail
FASE="${1:?fase}"
TESTE="${TESTE:?nome do teste}"
RAIZ="$(cd "$(dirname "$0")/../.." && pwd)"
case "$TESTE:$FASE" in
  servidor*:preparar)
    "$RAIZ/ferramentas/testar-servidor.sh"
    ;;
  servidor*:concluir)
    grep -q "Resultado: OK\|Resultado: PULADO" "$RAIZ/saida/$TESTE.md" 2>/dev/null
    ;;
  cliente*:preparar)
    "$RAIZ/ferramentas/instalar-pack.sh" "$RAIZ/run" client
    # Sobreposição do teste: desliga o que prende o jogo numa tela.
    mkdir -p "$RAIZ/run/config"
    cp -r "$RAIZ/ferramentas/ci/config-teste/." "$RAIZ/run/config/"
    rm -f "$RAIZ/run/config/LEIAME.md"
    ;;
  cliente*:concluir)
    RESULTADO="${RESULTADO_JOGO:-}" "$RAIZ/ferramentas/resumo-cliente.sh"
    [ "${RESULTADO_JOGO:-}" = "success" ]
    ;;
  *)
    echo "teste desconhecido: $TESTE ($FASE)" >&2
    exit 2
    ;;
esac
