#!/usr/bin/env python3
"""Escreve o preset de terreno de cada variante a partir do preset de fábrica e de uma lista de mudanças.

Entradas:
  presets/fabrica-ultraterraforged.json  preset que o servidor grava na primeira carga, sem mudança
  presets/variantes.json                 por pack: nome, descrição e mudanças ("caminho.com.pontos": valor)
Saídas, dentro de cada pack listado:
  config/ultraterraforged/modpack-presets/adamar.json  o preset do pack
  config/ultraterraforged/modpack.json                 diz ao gerador para começar por ele
O servidor dedicado cria o server-preset.json dele a partir desse mesmo preset.
Um caminho que não existe no preset de fábrica interrompe o roteiro, para pegar erro de digitação.
"""
import copy
import json
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent


def aplicar(preset, caminho, valor):
    partes = caminho.split(".")
    no = preset
    for p in partes[:-1]:
        if p not in no:
            raise SystemExit(f"caminho desconhecido no preset: {caminho}")
        no = no[p]
    if partes[-1] not in no:
        raise SystemExit(f"caminho desconhecido no preset: {caminho}")
    antes = no[partes[-1]]
    no[partes[-1]] = valor
    return antes


def main():
    fabrica = json.loads((RAIZ / "presets" / "fabrica-ultraterraforged.json").read_text(encoding="utf-8"))
    variantes = json.loads((RAIZ / "presets" / "variantes.json").read_text(encoding="utf-8"))
    for pack, v in variantes.items():
        pasta = RAIZ / "packs" / pack
        if not (pasta / "pack.toml").exists():
            print(f"{pack}: pack não existe, pulado")
            continue
        preset = copy.deepcopy(fabrica)
        linhas = []
        for caminho, valor in v["mudancas"].items():
            antes = aplicar(preset, caminho, valor)
            linhas.append(f"  {caminho}: {antes} -> {valor}")
        preset["name"] = v["nome"]
        destino = pasta / "config" / "ultraterraforged"
        (destino / "modpack-presets").mkdir(parents=True, exist_ok=True)
        (destino / "modpack-presets" / "adamar.json").write_text(
            json.dumps(preset, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (destino / "modpack.json").write_text(json.dumps(
            {"defaultPreset": "adamar", "showBuiltinPresets": True, "useAsDefaultWorldType": True}, indent=2) + "\n",
            encoding="utf-8")
        print(f"{pack}: {v['nome']}")
        print("\n".join(linhas))
    return 0


if __name__ == "__main__":
    sys.exit(main())
