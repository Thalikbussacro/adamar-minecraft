#!/usr/bin/env bash
# Monta o mod só de dados que prepara a cena das fotos de tela, e põe na pasta mods do teste.
# Uso: ferramentas/ci/montar-cena.sh <arquivo da cena .mcfunction> <pasta mods do teste>
set -euo pipefail
CENA="${1:?arquivo da cena}"
MODS="${2:?pasta mods}"
T="$(mktemp -d)"
mkdir -p "$T/META-INF" "$T/data/minecraft/tags/function" "$T/data/adamar_cena/function"
cat > "$T/META-INF/neoforge.mods.toml" <<'TOML'
modLoader="lowcodefml"
loaderVersion="[1,)"
license="MIT"
[[mods]]
modId="adamar_cena"
version="1.0.0"
displayName="Cena de teste do Adamar"
description="Só existe no teste automático. Prepara a cena das fotos de tela."
TOML
printf '{"pack":{"description":"Cena de teste do Adamar","pack_format":48}}\n' > "$T/pack.mcmeta"
printf '{"values":["adamar_cena:passo"]}\n' > "$T/data/minecraft/tags/function/tick.json"
# A cada tique, quem ainda não foi preparado é preparado. Na prática, uma vez, quando o jogador entra.
printf 'execute as @a[tag=!adamar_cena] at @s run function adamar_cena:montar\n' > "$T/data/adamar_cena/function/passo.mcfunction"
{
  echo "tag @s add adamar_cena"
  echo "gamerule sendCommandFeedback false"
  echo "gamerule doDaylightCycle false"
  echo "gamerule doWeatherCycle false"
  echo "gamerule doMobSpawning false"
  echo "effect give @s minecraft:resistance infinite 255 true"
  echo "function adamar_cena:cena"
} > "$T/data/adamar_cena/function/montar.mcfunction"
grep -v -E '^\s*(#|$)' "$CENA" > "$T/data/adamar_cena/function/cena.mcfunction"
mkdir -p "$MODS"
( cd "$T" && zip -q -r "$MODS/adamar-cena-de-teste.jar" . )
echo "cena montada: $(basename "$CENA"), $(wc -l < "$T/data/adamar_cena/function/cena.mcfunction") comandos"
