#!/usr/bin/env python3
"""Informa ao fluxo quais testes rodar nesta rodada e a versão do jogo.

Os testes ficam em camadas/testes.txt, no formato "<pack> <teste>".
A matriz sai como "<pack>.<teste>", por exemplo "base.servidor".
Sem o arquivo, cada pack ganha um teste de servidor e um de cliente.
"""
import json
import pathlib
import tomllib

RAIZ = pathlib.Path(__file__).resolve().parent.parent.parent
packs = sorted(p.name for p in (RAIZ / "packs").iterdir() if (p / "pack.toml").exists())
arq = RAIZ / "camadas" / "testes.txt"
testes = []
if arq.exists():
    for bruto in arq.read_text(encoding="utf-8").splitlines():
        partes = bruto.split("#", 1)[0].split()
        if len(partes) == 2 and partes[0] in packs:
            testes.append(f"{partes[0]}.{partes[1]}")
else:
    testes = [f"{p}.{t}" for p in packs for t in ("servidor", "cliente")]
with open(RAIZ / "packs" / "base" / "pack.toml", "rb") as f:
    mc = tomllib.load(f)["versions"]["minecraft"]
print(f"matriz={json.dumps(testes)}")
print(f"mc={mc}")
