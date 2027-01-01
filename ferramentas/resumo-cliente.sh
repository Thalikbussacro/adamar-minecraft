#!/usr/bin/env bash
# Resume o resultado do cliente de teste (pasta run/) em saida/cliente.md.
# A variável RESULTADO vem do passo que abriu o jogo: success, failure ou outro.
set -uo pipefail
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
SAIDA="$RAIZ/saida"
TESTE="${TESTE:-${PACK:-base}.cliente}"
mkdir -p "$SAIDA"
LOG="$RAIZ/run/logs/latest.log"
# Erros esperados num executor sem conta, sem som e sem Realms.
RUIDO='Failed to fetch user properties|InvalidCredentialsException|MinecraftClientHttpException|OpenAL|SoundSystem|[Rr]ealms|Invalid session|Error loading class'
OBSERVAR="$RAIZ/packs/${PACK:-base}/observar.txt"
# Mods que o pack manda instalar no cliente, e quantos chegaram à pasta.
ESPERADOS="$(grep -L -E '^side *= *"server"' "$RAIZ/packs/${PACK:-base}"/mods/*.pw.toml 2>/dev/null | wc -l)"
INSTALADOS="$(ls -1 "$RAIZ/run/mods" 2>/dev/null | grep -v '^adamar-cena-de-teste' | grep -c '\.jar$' || true)"
RETIRADOS="$(grep -c . "$SAIDA/retirados.txt" 2>/dev/null || true)"
ESPERADOS=$((ESPERADOS - ${RETIRADOS:-0}))
GERAL="OK"
[ "${RESULTADO:-}" = success ] || GERAL="FALHA (${RESULTADO:-sem resultado})"
if [ "$GERAL" = OK ] && [ "$INSTALADOS" -lt "$ESPERADOS" ]; then
  GERAL="FALHA (o pack não foi instalado: $INSTALADOS arquivos na pasta mods, $ESPERADOS esperados)"
fi
cp "$LOG" "$SAIDA/cliente-latest.log" 2>/dev/null || true
# Arquivos que o pack pede de volta do cliente, para leitura (configuração gravada pelos mods, teclas).
if [ -f "$RAIZ/packs/${PACK:-base}/copiar-do-cliente.txt" ]; then
  mkdir -p "$SAIDA/anexos/cliente"
  grep -v -E '^\s*(#|$)' "$RAIZ/packs/${PACK:-base}/copiar-do-cliente.txt" | while read -r caminho; do
    cp -r "$RAIZ/run/$caminho" "$SAIDA/anexos/cliente/" 2>/dev/null || echo "não achei $caminho" >> "$SAIDA/anexos/cliente/faltou.txt"
  done
fi
cp -r "$RAIZ/run/crash-reports" "$SAIDA/cliente-crash-reports" 2>/dev/null || true
# Fotos de tela tiradas durante o teste e configuração gravada pelos mods.
pkill -f ferramentas/ci/fotografar.sh 2>/dev/null || true
TELAS="$(python3 "$RAIZ/ferramentas/ci/escolher-telas.py" "$SAIDA/telas" "$SAIDA/anexos/telas" 10 2 2>/dev/null || echo "sem fotos")"
mkdir -p "$SAIDA/anexos"
# Diagnóstico das fotos: o que o fotógrafo viu, para o caso de não sair foto nenhuma.
{
  echo "== diário"; cat "$SAIDA/telas/diario.txt" 2>/dev/null
  echo "== erros do import (fim)"; tail -8 "$SAIDA/telas/erros.txt" 2>/dev/null
  echo "== saída do fotógrafo"; tail -5 "$SAIDA/fotografar.log" 2>/dev/null
  echo "== instalação do ImageMagick (fim)"; tail -6 "$SAIDA/apt-imagemagick.log" 2>/dev/null
  echo "== arquivos na pasta de fotos"; ls -la "$SAIDA/telas" 2>/dev/null | head -12
} > "$SAIDA/anexos/telas-diagnostico.txt" 2>&1
rm -rf "$SAIDA/telas"
"$RAIZ/ferramentas/ci/guardar-config.sh" "$RAIZ/run/config" "$SAIDA/anexos/config"
cp "$RAIZ/run/options.txt" "$SAIDA/anexos/options.txt" 2>/dev/null || true
{
  echo "# Cliente de teste"
  echo
  echo "- Pack ${PACK:-base}"
  echo "- Resultado: $GERAL"
  echo "- Arquivos .jar na pasta mods: $INSTALADOS. Mods de cliente esperados no teste: $ESPERADOS"
  if [ "${RETIRADOS:-0}" -gt 0 ]; then
    echo "- Fora deste teste, por prenderem o jogo numa tela: $(tr '\n' ' ' < "$SAIDA/retirados.txt")"
  fi
  echo "- Fotos de tela: $TELAS. Ficam em telas/, ao lado deste relatório"
  if [ -s "$LOG" ]; then
    echo "- Erros no log, fora o ruído conhecido: $(grep -E '/ERROR\]' "$LOG" | grep -v -c -E "$RUIDO" || true)"
    echo "- Avisos no log: $(grep -c -E '/WARN\]' "$LOG" || true)"
    echo
    echo "## Primeiros erros"
    echo
    echo '```'
    grep -n -E '/ERROR\]|Exception|Mod loading has failed|Missing or unsupported mandatory dependencies|Mixin apply failed' "$LOG" | grep -v -E "$RUIDO" | head -25 | cut -c1-260
    echo '```'
    echo
    primeiro="$(grep -n -E '/ERROR\]' "$LOG" | grep -v -E "$RUIDO" | head -1 | cut -d: -f1)"
    if [ -n "$primeiro" ]; then
      echo "## Contexto do primeiro erro"
      echo
      echo '```'
      sed -n "${primeiro},$((primeiro + 16))p" "$LOG" | cut -c1-240
      echo '```'
      echo
    fi
    if [ "${RESULTADO:-}" != success ]; then
      echo "## Fim do log"
      echo
      echo '```'
      tail -30 "$LOG" | cut -c1-260
      echo '```'
    fi
  else
    echo "- Sem latest.log. O jogo não chegou a abrir."
  fi
  if [ "$GERAL" != OK ] && [ -s "$SAIDA/instalacao.log" ]; then
    echo
    echo "## Fim da instalação do pack"
    echo
    echo '```'
    tail -30 "$SAIDA/instalacao.log" | cut -c1-240
    echo '```'
  fi
  if [ -s "$OBSERVAR" ] && [ -s "$LOG" ]; then
    echo
    echo "## Linhas observadas"
    echo
    echo "Total: $(grep -c -i -E -f "$OBSERVAR" "$LOG" || true)"
    echo
    echo '```'
    grep -i -E -f "$OBSERVAR" "$LOG" | head -8 | cut -c1-240
    echo '```'
  fi
  if ls "$RAIZ"/run/crash-reports/* >/dev/null 2>&1; then
    echo
    echo "## Relatório de falha"
    echo
    echo '```'
    head -60 "$(ls -t "$RAIZ"/run/crash-reports/* | head -1)"
    echo '```'
  fi
} > "$SAIDA/$TESTE.md"
cat "$SAIDA/$TESTE.md"
