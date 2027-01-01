#!/usr/bin/env bash
# Copia para o relatório os arquivos de texto pequenos de uma pasta config.
# Serve para ler a configuração que cada mod grava de fábrica, sem abrir o jogo.
# Uso: ferramentas/ci/guardar-config.sh <pasta config> <pasta de destino>
ORIG="${1:?pasta config}"
DEST="${2:?pasta de destino}"
[ -d "$ORIG" ] || exit 0
mkdir -p "$DEST"
( cd "$ORIG" && find . -type f -printf '%s\t%p\n' | sort -k2 ) > "$DEST/lista.txt"
( cd "$ORIG" && find . -type f -size -48k \( -name '*.json' -o -name '*.json5' -o -name '*.toml' \
    -o -name '*.properties' -o -name '*.cfg' -o -name '*.txt' -o -name '*.yml' -o -name '*.yaml' \
    -o -name '*.ini' -o -name '*.conf' \) -print0 | head -z -n 500 | xargs -0 -r cp --parents -t "$DEST" ) || true
