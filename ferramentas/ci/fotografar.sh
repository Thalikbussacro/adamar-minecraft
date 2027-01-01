#!/usr/bin/env bash
# Olhos do teste de cliente: fotografa a tela virtual (Xvfb) em que o jogo roda, a cada poucos segundos.
# Roda em segundo plano durante o teste. As fotos escolhidas vão para o relatório, em telas/.
# Uso: ferramentas/ci/fotografar.sh <pasta de destino> [intervalo em segundos]
DEST="${1:?pasta de destino}"
PASSO="${2:-4}"
mkdir -p "$DEST"
DIARIO="$DEST/diario.txt"
echo "$(date -u +%T) começo. import: $(command -v import || echo não achado)" >> "$DIARIO"
# O ImageMagick é instalado antes, no preparo do teste. Instalar aqui, em segundo plano,
# disputa a trava do apt com o passo que abre o jogo e derruba o teste.
command -v import >/dev/null 2>&1 || exit 0
n=0
visto=0
while [ "$n" -lt 450 ]; do
  linha="$(pgrep -a Xvfb 2>/dev/null | head -1 || true)"
  if [ -n "$linha" ]; then
    tela="$(grep -o -E ' :[0-9]+' <<<"$linha" | head -1 | tr -d ' ')"
    auth="$(grep -o -E -- '-auth [^ ]+' <<<"$linha" | cut -d' ' -f2)"
    if [ "$visto" = 0 ]; then
      echo "$(date -u +%T) tela virtual achada na volta $n: tela=$tela auth=$auth | $linha" >> "$DIARIO"
      visto=1
    fi
    arq="$DEST/$(printf '%04d' "$n").jpg"
    # Recorta a janela do jogo (o resto da tela virtual é preto) e limita a largura.
    # O import só captura. O recorte e a redução ficam com o convert.
    XAUTHORITY="$auth" DISPLAY="$tela" timeout 12 import -silent -window root png:- 2>>"$DEST/erros.txt" \
      | convert png:- -fuzz 3% -trim +repage -resize '1280x720>' -quality 76 "$arq" 2>>"$DEST/erros.txt" || true
  elif [ "$visto" = 1 ]; then
    echo "$(date -u +%T) tela virtual sumiu na volta $n" >> "$DIARIO"
    visto=2
  fi
  n=$((n + 1))
  sleep "$PASSO"
done
