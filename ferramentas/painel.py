#!/usr/bin/env python3
"""Mantém os documentos de progresso.

  painel.py                        reescreve docs/ESTADO.md a partir de docs/painel.json
  painel.py diario "Título" < txt  acrescenta uma entrada no topo de docs/DIARIO.md
  painel.py medida "a | b | c"     acrescenta uma linha em docs/MEDIDAS.md

O horário é o de Brasília.
"""
import datetime
import json
import pathlib
import sys
import zoneinfo

RAIZ = pathlib.Path(__file__).resolve().parent.parent
DOCS = RAIZ / "docs"


def agora():
    return datetime.datetime.now(zoneinfo.ZoneInfo("America/Sao_Paulo")).strftime("%d/%m/%Y %H:%M")


def estado():
    d = json.loads((DOCS / "painel.json").read_text(encoding="utf-8"))
    l = ["# Painel do projeto", "",
         f"Atualizado em {agora()}, horário de Brasília. Gerado por `ferramentas/painel.py` a partir de `docs/painel.json`.", "",
         "## Onde estamos", "", d["onde"], "",
         "## Situação das camadas", "",
         "| Camada | Conteúdo | Ramo | Situação |", "| --- | --- | --- | --- |"]
    for c in d["camadas"]:
        l.append("| " + " | ".join(c) + " |")
    l += ["", "Situações possíveis: A fazer, Na rodada N, OK (abriu em servidor e em cliente de teste), FALHA, "
          "Aceito em jogo (o dono jogou e aprovou).", "",
          "## Última rodada", "", d["ultima"], "", "## Próximos passos", ""]
    l += [f"{i}. {p}" for i, p in enumerate(d["proximos"], 1)]
    l += ["", "## Depende do dono", ""]
    l += [f"- {p}" for p in d["dono"]]
    l += ["", "## Como acompanhar", "",
          "| O quê | Onde |", "| --- | --- |",
          "| Situação em uma tela | este arquivo |",
          "| O que aconteceu em cada rodada | `docs/DIARIO.md` |",
          "| Caminho inteiro, etapa por etapa | `docs/ROTEIRO.md` |",
          "| Problemas abertos e resolvidos | `docs/PROBLEMAS.md` |",
          "| Decisões e motivos | `docs/DECISOES.md` |",
          "| Mods que estão no pack | `docs/MODS.md` |",
          "| Medidas por rodada | `docs/MEDIDAS.md` |",
          "| Relatório bruto de cada rodada | ramo `ci-relatorios` |",
          "| Execuções do teste automático | aba Actions do repositório |"]
    (DOCS / "ESTADO.md").write_text("\n".join(l) + "\n", encoding="utf-8")


def diario(titulo):
    corpo = sys.stdin.read().strip()
    p = DOCS / "DIARIO.md"
    txt = p.read_text(encoding="utf-8")
    marca = "\n## "
    i = txt.index(marca)
    novo = f"\n## {titulo}. {agora()}\n\n{corpo}\n"
    p.write_text(txt[:i] + novo + txt[i:], encoding="utf-8")


def medida(linha):
    p = DOCS / "MEDIDAS.md"
    p.write_text(p.read_text(encoding="utf-8").rstrip("\n") + f"\n| {linha} |\n", encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "diario":
        diario(sys.argv[2])
    elif len(sys.argv) >= 3 and sys.argv[1] == "medida":
        medida(sys.argv[2])
    estado()
