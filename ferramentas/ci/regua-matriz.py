#!/usr/bin/env python3
"""Lê regua/pedido.txt e informa ao fluxo quais mundos gerar.

Cada mundo sai como um teste "<pack>.mundo-<número da seed>", o mesmo nome usado na rodada comum.
"""
import json
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent.parent


def pedido():
    r = {"packs": [], "seeds": [], "raio": 1536, "nota": ""}
    for bruto in (RAIZ / "regua" / "pedido.txt").read_text(encoding="utf-8").splitlines():
        linha = bruto.split("#", 1)[0].strip()
        if ":" not in linha:
            continue
        chave, valor = (p.strip() for p in linha.split(":", 1))
        if chave in ("packs", "seeds"):
            r[chave] = valor.split()
        elif chave == "raio":
            r["raio"] = int(valor)
        elif chave == "nota":
            r["nota"] = valor
    return r


def main():
    p = pedido()
    conhecidas = set()
    for arq in sorted((RAIZ / "camadas").glob("seeds*.txt")):
        for bruto in arq.read_text(encoding="utf-8").splitlines():
            partes = bruto.split("#", 1)[0].split()
            if len(partes) == 2:
                conhecidas.add(partes[0])
    packs = [k for k in p["packs"] if (RAIZ / "packs" / k / "pack.toml").exists()]
    seeds = [s for s in p["seeds"] if s in conhecidas]
    matriz = [{"teste": f"{k}.mundo-{s}", "pack": k, "n": s} for s in seeds for k in packs]
    chunks = (2 * p["raio"] // 16 + 1) ** 2
    limite = min(5 * 3600, chunks // 7 + 900)     # folga para um ritmo de 7 chunks por segundo
    print(f"matriz={json.dumps(matriz)}")
    print(f"raio={p['raio']}")
    print(f"limite={limite}")
    print(f"minutos={limite // 60 + 45}")


if __name__ == "__main__":
    main()
