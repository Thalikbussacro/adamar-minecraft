#!/bin/bash
# uso: chk.sh dono/repo [dono/repo ...]  (clona raso em ${EXT:-/tmp/ext} e mostra licenca e versoes)
for r in "$@"; do
  d="${EXT:-/tmp/ext}/$(echo "$r" | tr '/' '_')"
  if [ ! -d "$d/.git" ]; then timeout 240 git clone -q --depth 1 "https://github.com/$r" "$d" 2>&1 | tail -1 | cut -c1-160; fi
  if [ -d "$d/.git" ]; then
    echo "== $r | ultimo commit $(git -C "$d" log -1 --format=%ad --date=short) | ramo $(git -C "$d" rev-parse --abbrev-ref HEAD)"
    for f in LICENSE LICENSE.txt LICENSE.md LICENSE.MD LICENCE COPYING COPYING.LESSER license.txt License.txt; do
      [ -f "$d/$f" ] && { echo "   [$f] $(grep -v '^\s*$' "$d/$f" | head -2 | tr '\n' ' ' | tr -s ' ' | cut -c1-140)"; break; }
    done
    grep -h -i -E '^(minecraft_version|mc_version|minecraftVersion|neo_version|neoforge_version|neoForgeVersion|mod_version|modVersion|version|mod_license|license)\s*[=:]' "$d/gradle.properties" 2>/dev/null | head -6 | sed 's/^/   /' | cut -c1-140
  else
    echo "== $r | NAO CLONOU"
  fi
done
