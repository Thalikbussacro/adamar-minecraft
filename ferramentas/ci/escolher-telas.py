#!/usr/bin/env python3
"""Escolhe as fotos de tela que vão para o relatório do teste de cliente.

Tira as repetidas (tela de carregamento parada) e fica com as últimas, que são as de dentro do mundo,
mais algumas do caminho até lá.

Uso: escolher-telas.py <pasta das fotos> <pasta de destino> [quantas] [intervalo em segundos]
"""
import hashlib
import pathlib
import shutil
import sys

orig, dest = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
quantas = int(sys.argv[3]) if len(sys.argv) > 3 else 10
passo = int(sys.argv[4]) if len(sys.argv) > 4 else 4
fotos = sorted(orig.glob("*.jpg"))
distintas, ultima = [], None
for f in fotos:
    if f.stat().st_size < 2500:  # tela vazia
        continue
    marca = hashlib.md5(f.read_bytes()).hexdigest()
    if marca != ultima:
        distintas.append(f)
        ultima = marca
fim = distintas[-(quantas - 3):]
antes = distintas[:-(quantas - 3)]
caminho = [antes[i * len(antes) // 3] for i in range(3)] if len(antes) >= 3 else antes
escolhidas = sorted(set(caminho + fim))
dest.mkdir(parents=True, exist_ok=True)
for i, f in enumerate(escolhidas, 1):
    shutil.copy(f, dest / f"tela-{i:02d}-aos-{int(f.stem) * passo}s.jpg")
print(f"{len(fotos)} fotos, {len(distintas)} diferentes, {len(escolhidas)} no relatório")
