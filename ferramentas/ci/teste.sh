#!/usr/bin/env bash
# Roda uma fase de um teste da rodada.
# A variável TESTE vem como "<pack>.<teste>", por exemplo "base.servidor".
# Uso: ferramentas/ci/teste.sh <preparar|concluir>
set -uo pipefail
FASE="${1:?fase}"
TESTE="${TESTE:?nome do teste}"
RAIZ="$(cd "$(dirname "$0")/../.." && pwd)"
export PACK="${TESTE%%.*}"
NOME="${TESTE#*.}"
if [ ! -f "$RAIZ/packs/$PACK/pack.toml" ]; then
  echo "pack desconhecido: $PACK" >&2
  exit 2
fi
case "$NOME:$FASE" in
  servidor*:preparar|mundo*:preparar)
    "$RAIZ/ferramentas/testar-servidor.sh"
    ;;
  servidor*:concluir|mundo*:concluir)
    grep -q "Resultado: OK\|Resultado: PULADO" "$RAIZ/saida/$TESTE.md" 2>/dev/null
    ;;
  cliente*:preparar)
    mkdir -p "$RAIZ/saida"
    if ! "$RAIZ/ferramentas/instalar-pack.sh" "$RAIZ/run" client > "$RAIZ/saida/instalacao.log" 2>&1; then
      tail -40 "$RAIZ/saida/instalacao.log"
      echo "a instalação do pack falhou" >&2
      exit 1
    fi
    tail -25 "$RAIZ/saida/instalacao.log"
    # Mods que prendem o teste numa tela: saem só daqui, e o relatório diz quais.
    : > "$RAIZ/saida/retirados.txt"
    grep -v -E '^\s*(#|$)' "$RAIZ/ferramentas/ci/fora-do-teste-de-cliente.txt" 2>/dev/null | while read -r padrao; do
      for arq in "$RAIZ"/run/mods/$padrao; do
        [ -f "$arq" ] && { basename "$arq" >> "$RAIZ/saida/retirados.txt"; rm -f "$arq"; }
      done
    done
    # Sobreposição do teste: desliga o que prende o jogo numa tela.
    mkdir -p "$RAIZ/run/config"
    cp -r "$RAIZ/ferramentas/ci/config-teste/." "$RAIZ/run/config/"
    rm -f "$RAIZ/run/config/LEIAME.md"
    # Opções de fábrica do pack (teclas, pacote de recursos). Numa instância nova quem copia é o YOSBR.
    # Aqui a ação de teste cria o options.txt antes do jogo, então a cópia é feita à mão.
    cp "$RAIZ/run/config/yosbr/options.txt" "$RAIZ/run/options.txt" 2>/dev/null || true
    # Cena das fotos: o teste "cliente-<cena>" usa ferramentas/ci/cenas/<cena>.mcfunction.
    CENA="${NOME#cliente}"
    CENA="${CENA#-}"
    if [ -n "$CENA" ]; then
      # Janela maior e chat escondido, para a foto mostrar a cena e não os avisos.
      printf 'chatVisibility:2\noverrideWidth:1280\noverrideHeight:720\n' >> "$RAIZ/run/options.txt"
      if [ -f "$RAIZ/ferramentas/ci/cenas/$CENA.mcfunction" ]; then
        "$RAIZ/ferramentas/ci/montar-cena.sh" "$RAIZ/ferramentas/ci/cenas/$CENA.mcfunction" "$RAIZ/run/mods" || echo "a cena $CENA não foi montada" >&2
      else
        echo "cena desconhecida: $CENA" >&2
      fi
    fi
    # Olhos do teste: fotografa a tela do jogo em segundo plano, enquanto ele roda.
    mkdir -p "$RAIZ/saida/telas"
    if ! command -v import >/dev/null 2>&1; then
      { sudo apt-get update -qq; sudo apt-get install -y -qq imagemagick; } > "$RAIZ/saida/apt-imagemagick.log" 2>&1 || true
    fi
    nohup "$RAIZ/ferramentas/ci/fotografar.sh" "$RAIZ/saida/telas" 2 > "$RAIZ/saida/fotografar.log" 2>&1 &
    disown 2>/dev/null || true
    ;;
  cliente*:concluir)
    RESULTADO="${RESULTADO_JOGO:-}" "$RAIZ/ferramentas/resumo-cliente.sh"
    grep -q "^- Resultado: OK" "$RAIZ/saida/$TESTE.md" 2>/dev/null
    ;;
  *)
    echo "teste desconhecido: $TESTE ($FASE)" >&2
    exit 2
    ;;
esac
