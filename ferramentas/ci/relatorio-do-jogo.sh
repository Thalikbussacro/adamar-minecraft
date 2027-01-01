#!/usr/bin/env bash
# Gera a tabela de biomas do jogo original com o gerador de dados do próprio jogo.
# uso: relatorio-do-jogo.sh <versão do Minecraft> <pasta de saída>
# Deixa <pasta de saída>/overworld.json, no formato que a fonte de biomas do jogo aceita.
# Usa rede (servidores da Mojang). Roda só no GitHub Actions ou no computador do dono.
set -euo pipefail

MC="$1"
SAIDA="$2"
mkdir -p "$SAIDA"
ALVO="$SAIDA/overworld.json"
[ -s "$ALVO" ] && exit 0

TMP="$(mktemp -d)"
curl -fsSL --retry 3 "https://piston-meta.mojang.com/mc/game/version_manifest_v2.json" -o "$TMP/manifesto.json"
URL_VERSAO="$(python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print(next(v['url'] for v in d['versions'] if v['id']==sys.argv[2]))" "$TMP/manifesto.json" "$MC")"
curl -fsSL --retry 3 "$URL_VERSAO" -o "$TMP/versao.json"
URL_JAR="$(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['downloads']['server']['url'])" "$TMP/versao.json")"
SHA_JAR="$(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['downloads']['server']['sha1'])" "$TMP/versao.json")"
curl -fsSL --retry 3 "$URL_JAR" -o "$TMP/server.jar"
echo "$SHA_JAR  $TMP/server.jar" | sha1sum -c - >/dev/null

JAVA="java"
[ -n "${JAVA_HOME_21_X64:-}" ] && [ -x "$JAVA_HOME_21_X64/bin/java" ] && JAVA="$JAVA_HOME_21_X64/bin/java"
( cd "$TMP" && "$JAVA" -DbundlerMainClass=net.minecraft.data.Main -jar server.jar --reports --output "$TMP/gerado" ) > "$SAIDA/gerador-de-dados.log" 2>&1 || true

ACHADO="$(find "$TMP/gerado" -path '*biome_parameters*' -name 'overworld.json' 2>/dev/null | head -1)"
if [ -z "$ACHADO" ]; then
  echo "O gerador de dados do jogo não deixou a tabela de biomas. Fim do log:" >&2
  tail -20 "$SAIDA/gerador-de-dados.log" >&2 || true
  find "$TMP/gerado" -maxdepth 3 2>/dev/null | head -30 >&2 || true
  exit 1
fi
cp "$ACHADO" "$ALVO"
rm -rf "$TMP"
