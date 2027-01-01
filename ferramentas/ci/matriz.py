#!/usr/bin/env python3
"""Informa ao fluxo quais testes rodar nesta rodada e a versão do jogo.

Os testes ficam em camadas/testes.txt, um por linha. Nomes que começam com
"servidor" sobem o servidor dedicado. Nomes que começam com "cliente" abrem o jogo.
"""
import json
import pathlib
import tomllib

RAIZ = pathlib.Path(__file__).resolve().parent.parent.parent
arq = RAIZ / "camadas" / "testes.txt"
testes = ["servidor", "cliente"]
if arq.exists():
    lidos = [l.split("#", 1)[0].strip() for l in arq.read_text(encoding="utf-8").splitlines()]
    testes = [l for l in lidos if l]
with open(RAIZ / "pack" / "pack.toml", "rb") as f:
    mc = tomllib.load(f)["versions"]["minecraft"]
print(f"matriz={json.dumps(testes)}")
print(f"mc={mc}")
