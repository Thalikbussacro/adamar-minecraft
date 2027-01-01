#!/usr/bin/env python3
"""Monta o datapack de tipo de mundo com a lista de corte de biomas.

O tipo de mundo do UltraTerraForged usa a tabela de biomas pronta do jogo (`"preset": "minecraft:overworld"`).
O formato do jogo aceita, no mesmo lugar, a tabela escrita por extenso (`"biomes": [...]`).
Esta ferramenta pega a tabela que o próprio jogo emite no relatório de dados, troca cada bioma cortado pelo
substituto indicado e grava o tipo de mundo com a tabela por extenso.

Uso:
  biomas.py montar <relatório overworld.json> <corte.txt> <tipo de mundo base.json> <pasta do datapack>
  biomas.py listar <relatório overworld.json>

Formato do corte, uma troca por linha:
  minecraft:cherry_grove -> minecraft:meadow

O tipo de mundo base é o arquivo `ultraterraforged.json` a alterar. Pode ser o de fábrica ou um que já declare
a forma do mundo (pack m). Só a fonte de biomas do mundo principal é trocada.

Não usa rede. O relatório vem de `ferramentas/ci/relatorio-do-jogo.sh`.
"""
import json
import pathlib
import sys


def ler_corte(caminho):
    trocas = {}
    for n, linha in enumerate(pathlib.Path(caminho).read_text(encoding="utf-8").splitlines(), 1):
        linha = linha.split("#", 1)[0].strip()
        if not linha:
            continue
        if "->" not in linha:
            raise SystemExit(f"{caminho}, linha {n}: esperava 'bioma -> substituto'")
        de, para = (p.strip() for p in linha.split("->", 1))
        for nome in (de, para):
            if ":" not in nome or " " in nome:
                raise SystemExit(f"{caminho}, linha {n}: '{nome}' não é um identificador de bioma")
        if de == para:
            raise SystemExit(f"{caminho}, linha {n}: '{de}' trocado por ele mesmo")
        trocas[de] = para
    for de, para in trocas.items():
        if para in trocas:
            raise SystemExit(f"{caminho}: '{de}' é trocado por '{para}', que também está na lista de corte")
    return trocas


def ler_relatorio(caminho):
    d = json.loads(pathlib.Path(caminho).read_text(encoding="utf-8"))
    lista = d.get("biomes")
    if not isinstance(lista, list) or not lista or "biome" not in lista[0] or "parameters" not in lista[0]:
        raise SystemExit(f"{caminho}: não tem o formato do relatório de biomas do jogo")
    return lista


def contar(lista):
    cont = {}
    for e in lista:
        cont[e["biome"]] = cont.get(e["biome"], 0) + 1
    return cont


def montar(relatorio, corte, base, destino):
    lista = ler_relatorio(relatorio)
    trocas = ler_corte(corte)
    antes = contar(lista)
    faltam = sorted(b for b in trocas if b not in antes)
    desconhecidos = sorted({p for p in trocas.values() if p not in antes})
    nova = [{"biome": trocas.get(e["biome"], e["biome"]), "parameters": e["parameters"]} for e in lista]
    depois = contar(nova)

    tipo = json.loads(pathlib.Path(base).read_text(encoding="utf-8"))
    fonte = tipo["dimensions"]["minecraft:overworld"]["generator"]["biome_source"]
    if fonte.get("type") != "minecraft:multi_noise":
        raise SystemExit(f"{base}: a fonte de biomas do mundo principal não é multi_noise")
    fonte.pop("preset", None)
    fonte["biomes"] = nova

    destino = pathlib.Path(destino)
    alvo = destino / "data" / "ultraterraforged" / "worldgen" / "world_preset"
    alvo.mkdir(parents=True, exist_ok=True)
    (alvo / "ultraterraforged.json").write_text(json.dumps(tipo, separators=(",", ":")) + "\n", encoding="utf-8")
    (destino / "pack.mcmeta").write_text(json.dumps(
        {"pack": {"description": "Adamar: tipo de mundo com a lista de corte de biomas", "pack_format": 48}},
        indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    resumo = {
        "entradas": len(lista),
        "biomas_antes": len(antes),
        "biomas_depois": len(depois),
        "trocas": [{"de": de, "para": para, "entradas": antes.get(de, 0)} for de, para in trocas.items()],
        "cortados_que_nao_estavam_na_tabela": faltam,
        "substitutos_que_nao_estavam_na_tabela": desconhecidos,
    }
    (destino / "corte-aplicado.json").write_text(json.dumps(resumo, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(resumo, ensure_ascii=False))
    return resumo


def main():
    a = sys.argv[1:]
    if len(a) == 5 and a[0] == "montar":
        montar(a[1], a[2], a[3], a[4])
    elif len(a) == 2 and a[0] == "listar":
        for nome, n in sorted(contar(ler_relatorio(a[1])).items(), key=lambda kv: -kv[1]):
            print(f"{n}\t{nome}")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
