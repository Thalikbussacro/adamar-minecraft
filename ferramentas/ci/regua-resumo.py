#!/usr/bin/env python3
"""Junta as medidas de todos os mundos de uma régua num relatório só.

Uso: regua-resumo.py <pasta da rodada no ramo ci-relatorios> <pasta de saída>

Lê <pasta>/<pack>.mundo-<n>/metricas.json e execucao.json. Grava regua.md, regua/mosaico.jpg e regua/regua.json.
Os endereços do relatório são relativos à pasta da rodada.
"""
import datetime
import json
import os
import pathlib
import re
import statistics
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent.parent
PESOS = {"rio_longo": 25, "campo_longo": 20, "travessia": 15}


def ler(arq):
    try:
        return json.loads(arq.read_text(encoding="utf-8"))
    except Exception:
        return None


def pedido():
    r = {"packs": [], "seeds": [], "raio": None, "nota": ""}
    arq = RAIZ / "regua" / "pedido.txt"
    if arq.exists():
        for bruto in arq.read_text(encoding="utf-8").splitlines():
            linha = bruto.split("#", 1)[0].strip()
            if ":" in linha:
                chave, valor = (p.strip() for p in linha.split(":", 1))
                if chave in ("packs", "seeds"):
                    r[chave] = valor.split()
                elif chave == "raio":
                    r["raio"] = int(valor)
                elif chave == "nota":
                    r["nota"] = valor
    return r


def sem_acento(texto):
    """A fonte padrão do Pillow não traz letra acentuada: os rótulos das imagens saem sem acento."""
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn")


def descricao(pack):
    arq = RAIZ / "packs" / pack / "descricao.txt"
    return arq.read_text(encoding="utf-8").strip() if arq.exists() else pack


def mediana(valores, casas=0):
    v = [x for x in valores if x is not None]
    if not v:
        return "sem dado"
    m = statistics.median(v)
    return f"{m:.{casas}f}".replace(".", ",") if casas else str(int(round(m)))


def br(v):
    if v is None:
        return "sem dado"
    if isinstance(v, float):
        return f"{v:.1f}".replace(".", ",")
    return str(v)


def main():
    rodada = pathlib.Path(sys.argv[1])
    saida = pathlib.Path(sys.argv[2])
    (saida / "regua").mkdir(parents=True, exist_ok=True)
    ped = pedido()
    dados = {}
    for pasta in sorted(rodada.glob("*.mundo-*")):
        m = re.fullmatch(r"(.+)\.mundo-(\d+)", pasta.name)
        if not m or not pasta.is_dir():
            continue
        dados[(m.group(1), m.group(2))] = {"m": ler(pasta / "metricas.json"), "e": ler(pasta / "execucao.json")}
    packs = [p for p in ped["packs"] if any(k[0] == p for k in dados)] or sorted({k[0] for k in dados})
    seeds = sorted({k[1] for k in dados}, key=int)
    esperados = [(p, s) for s in (ped["seeds"] or seeds) for p in (ped["packs"] or packs)]

    def met(p, s):
        d = dados.get((p, s)) or {}
        m = d.get("m")
        return m if m and m.get("area_blocos") else None

    def exe(p, s):
        return (dados.get((p, s)) or {}).get("e")

    def cab(extra=()):
        nomes = list(extra) + packs
        return ["| " + " | ".join(nomes) + " |", "|" + " --- |" * len(nomes)]

    sha = os.environ.get("FONTE_SHA", rodada.name)
    agora = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3)))
    algum = next((met(p, s) for p, s in dados if met(p, s)), None)
    l = ["# Régua de mundo", "",
         f"- Rodada `{sha[:7]}`, fechada em {agora:%d/%m/%Y, %H:%M}, horário de Brasília",
         f"- Mundos medidos: {sum(1 for k in dados if met(*k))} de {len(esperados) or len(dados)}"]
    if algum:
        l.append(f"- Área medida em cada mundo: {algum['lado_x']} por {algum['lado_z']} blocos em volta do ponto de nascimento")
    if ped["nota"]:
        l.append(f"- Nota do pedido: {ped['nota']}")
    l += ["", "## Packs comparados", ""]
    l += [f"- **{p}**: {descricao(p)}" for p in packs]

    # ---- resumo por critério
    def quantos(p, meta):
        ms = [met(p, s) for s in seeds if met(p, s)]
        return sum(1 for m in ms if m["metas"].get(meta)), len(ms)

    linhas = [("1. Rio longo", "rio_longo", "curso de água doce com 3.000 blocos em que a água nunca sobe"),
              ("2. Campo longo", "campo_longo", "reta de 1.500 blocos com 80% em campo plano"),
              ("4. Travessia", "travessia", "3 em cada 4 caminhadas de 2.000 blocos sem paredão a cada minuto nem água larga")]
    l += ["", "## Resumo", "", "Cada célula diz em quantas seeds a meta foi atingida.", ""]
    l += cab(("Critério", "Peso", "Meta"))
    pontos = {p: 0.0 for p in packs}
    for nome, chave, meta in linhas:
        cel = []
        for p in packs:
            a, n = quantos(p, chave)
            cel.append(f"{a} de {n}" if n else "sem dado")
            if n:
                pontos[p] += PESOS[chave] * a / n
        l.append(f"| {nome} | {PESOS[chave]} | {meta} | " + " | ".join(cel) + " |")
    l.append("| **Pontos das metas automáticas** | 60 | | " + " | ".join(f"**{pontos[p]:.0f}**" for p in packs) + " |")
    cps = {p: [(exe(p, s) or {}).get("chunks_por_segundo") for s in seeds] for p in packs}
    l.append("| 6. Desempenho | 15 | piso a definir pelo dono. Mediana de chunks por segundo na pré-geração | "
             + " | ".join(mediana(cps[p], 1) for p in packs) + " |")
    l.append("| 3. Relevo | 15 | nota do dono, olhando os mapas | " + " | ".join("a avaliar" for _ in packs) + " |")
    l.append("| 5. Prévia e horizonte fiéis | 10 | conferência dentro do jogo | " + " | ".join("a avaliar" for _ in packs) + " |")
    l += ["", "A medição automática cobre 60 dos 100 pontos. O desempenho é medido, mas só vira ponto quando houver piso. "
          "Relevo e fidelidade da prévia dependem de olhar o jogo.",
          "", "O executor do GitHub é mais lento que um computador de jogo. O ritmo de pré-geração serve para comparar os packs entre si."]

    # ---- retrato de cada gerador
    def col(p, funcao):
        return [funcao(met(p, s)) for s in seeds if met(p, s)]

    def rio_de(m, chave):
        return (m.get("rio") or {}).get(chave)
    retrato = [
        ("Maior rio: comprimento pelo leito", lambda m: rio_de(m, "comprimento") or 0, 0),
        ("Maior rio: largura", lambda m: rio_de(m, "largura_mediana"), 0),
        ("Maior rio: quanto desce da nascente à foz", lambda m: rio_de(m, "desnivel"), 0),
        ("Rios com mais de 1.000 blocos, por mundo", lambda m: m.get("cursos_acima_de_1000"), 0),
        ("Mar, em % da área", lambda m: m.get("mar_pct"), 1),
        ("Água doce, em % da área", lambda m: m.get("agua_doce_pct"), 1),
        ("Bioma de campo, em % da terra", lambda m: m.get("campo_pct_da_terra"), 1),
        ("Terra plana, em % da terra", lambda m: m.get("terra_plana_pct"), 1),
        ("Ponto mais alto", lambda m: m.get("altura_max"), 0),
        ("Paredões a cada 1.000 blocos de caminhada", lambda m: (m.get("travessia") or {}).get("paredoes_mediana_por_1000"), 1),
        ("Caminhadas que dão em água larga, em %", lambda m: (m.get("travessia") or {}).get("com_agua_larga_pct"), 0),
        ("Vilas por mundo", lambda m: (m.get("estruturas") or {}).get("vilas"), 0),
    ]
    l += ["", "## Retrato de cada gerador", "", "Mediana entre as seeds medidas.", ""]
    l += cab(("Medida",))
    for nome, funcao, casas in retrato:
        l.append(f"| {nome} | " + " | ".join(mediana(col(p, funcao), casas) for p in packs) + " |")
    l.append("| Mundos com mais da metade da área em mar | " + " | ".join(
        f"{sum(1 for v in col(p, lambda m: m.get('mar_pct')) if v is not None and v > 50)} de {len(col(p, lambda m: 1))}"
        for p in packs) + " |")

    # ---- conferências que reprovam
    def estr(p, chave):
        return [((met(p, s) or {}).get("estruturas") or {}).get(chave) for s in seeds if met(p, s)]
    l += ["", "## Conferências que reprovam", ""]
    l += cab(("Conferência",))
    l.append("| Mundos que o servidor criou e pré-gerou | " + " | ".join(
        f"{sum(1 for s in seeds if (exe(p, s) or {}).get('pregeracao') == 'ok')} de {sum(1 for e in esperados if e[0] == p) or len(seeds)}"
        for p in packs) + " |")
    l.append("| Erros no log do servidor, soma | " + " | ".join(
        str(sum((exe(p, s) or {}).get("erros_no_log") or 0 for s in seeds)) for p in packs) + " |")
    l.append("| Vilas por mundo, mediana | " + " | ".join(mediana(estr(p, "vilas")) for p in packs) + " |")
    l.append("| Construções de vila conferidas, soma | " + " | ".join(
        str(sum(v or 0 for v in estr(p, "casas"))) for p in packs) + " |")

    def pct_casas(p, chave):
        tot = sum(v or 0 for v in estr(p, "casas"))
        if not tot:
            return "sem vila"
        soma = sum((e.get(chave) or 0) * (e.get("casas") or 0) for e in
                   (((met(p, s) or {}).get("estruturas") or {}) for s in seeds))
        return f"{soma / tot:.0f}%"
    l.append("| Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta) | "
             + " | ".join(pct_casas(p, "casas_fora_do_chao_pct") for p in packs) + " |")
    l.append("| Construções sobre água | " + " | ".join(pct_casas(p, "casas_sobre_agua_pct") for p in packs) + " |")
    l += ["", "O pack base é o controle: mostra quanto disso já acontece no jogo original."]

    # ---- medidas por seed
    def tabela(titulo, funcao, nota=None):
        l.extend(["", f"### {titulo}", ""])
        if nota:
            l.extend([nota, ""])
        l.extend(cab(("Seed",)))
        for s in seeds:
            l.append(f"| {s} | " + " | ".join(funcao(p, s) for p in packs) + " |")

    def f_rio(p, s):
        m = met(p, s)
        if not m:
            return "sem dado"
        r = m.get("rio")
        if not r:
            return "nenhum"
        t = f"{r['comprimento']}"
        if r.get("continua_fora_da_area"):
            t += " ou mais"
        t += f", largura {r['largura_mediana']}, desce {r['desnivel']}"
        return ("**" + t + "**") if m["metas"].get("rio_longo") else t

    def f_campo(p, s):
        m = met(p, s)
        if not m:
            return "sem dado"
        t = f"{m['linha_de_campo']['pct']}%, campo em {br(m['campo_pct_da_terra'])}% da terra"
        return ("**" + t + "**") if m["metas"].get("campo_longo") else t

    def f_trav(p, s):
        m = met(p, s)
        if not m or not m["travessia"].get("quantas"):
            return "sem dado"
        v = m["travessia"]
        t = f"{v['ok_pct']}% passam, {br(v['paredoes_mediana_por_1000'])} paredões a cada 1.000, água larga em {v['com_agua_larga_pct']}%"
        return ("**" + t + "**") if m["metas"].get("travessia") else t

    def f_agua(p, s):
        m = met(p, s)
        if not m:
            return "sem dado"
        return (f"mar {br(m['mar_pct'])}%, água doce {br(m['agua_doce_pct'])}%, plano {br(m['terra_plana_pct'])}%, "
                f"altura até {m['altura_max']}")

    def f_estr(p, s):
        m = met(p, s)
        if not m:
            return "sem dado"
        c = m["estruturas"]["contagem"]
        return ", ".join(f"{n}: {q}" for n, q in list(c.items())[:6]) or "nenhuma"

    def f_des(p, s):
        e = exe(p, s)
        if not e or not e.get("chunks_novos"):
            return "sem dado"
        return f"{br(e['chunks_por_segundo'])} chunks por segundo, {e['tarefa_s'] // 60} min, {e['regiao_mb']} MB"

    l += ["", "## Medidas por seed", "", "Em negrito, a meta atingida."]
    tabela("Maior curso de água doce", f_rio,
           "Comprimento seguindo o leito, da nascente à foz, em blocos. \"Ou mais\" quando o rio sai da área medida. "
           "\"Desce\" é a diferença de altura entre as pontas: zero quer dizer rio parado no nível do mar.")
    tabela("Melhor reta de campo", f_campo, "Parte das amostras em campo plano, na melhor reta de 1.500 blocos.")
    tabela("Travessia a pé", f_trav)
    tabela("Água e relevo", f_agua)
    tabela("Estruturas na área", f_estr)
    tabela("Pré-geração", f_des)

    # ---- mapas
    l += ["", "## Mapas", "", "Cada linha é uma seed. As colunas seguem a ordem: " + ", ".join(packs) + ".", "",
          "![mosaico](regua/mosaico.jpg)", "", "Mapa inteiro, imagem da análise e relatório de cada mundo:", ""]
    l += cab(("Seed",))
    for s in seeds:
        cel = []
        for p in packs:
            t = f"{p}.mundo-{s}"
            cel.append(f"[mapa]({t}/mapa.jpg), [análise]({t}/analise.jpg), [biomas]({t}/biomas.png), [relatório]({t}.md)"
                       if met(p, s) else "sem dado")
        l.append(f"| {s} | " + " | ".join(cel) + " |")
    (saida / "regua.md").write_text("\n".join(l) + "\n", encoding="utf-8")

    resumo = {"rodada": sha, "packs": packs, "seeds": seeds, "pontos": pontos,
              "metas": {p: {c: quantos(p, c) for c in PESOS} for p in packs},
              "chunks_por_segundo": {p: [v for v in cps[p] if v is not None] for p in packs},
              "mundos": {f"{p}.mundo-{s}": {"metricas": {k: v for k, v in (met(p, s) or {}).items() if k != "cursos"},
                                            "execucao": exe(p, s)} for p, s in dados}}
    (saida / "regua" / "regua.json").write_text(json.dumps(resumo, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    # ---- mosaico
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        return
    lado, margem, topo = 340, 8, 34
    try:
        fonte = ImageFont.load_default(size=20)
    except TypeError:
        fonte = ImageFont.load_default()
    larg = 60 + len(packs) * (lado + margem)
    alt = topo + len(seeds) * (lado + margem)
    fig = Image.new("RGB", (larg, alt), (24, 24, 28))
    d = ImageDraw.Draw(fig)
    for j, p in enumerate(packs):
        d.text((60 + j * (lado + margem) + 6, 6), sem_acento(f"{p}: {descricao(p)}")[:34], fill=(255, 255, 255), font=fonte)
    for i, s in enumerate(seeds):
        y = topo + i * (lado + margem)
        d.text((8, y + lado // 2 - 12), f"S{s}", fill=(255, 255, 255), font=fonte)
        for j, p in enumerate(packs):
            arq = rodada / f"{p}.mundo-{s}" / "mapa.jpg"
            if not arq.exists():
                continue
            try:
                mini = Image.open(arq).convert("RGB")
            except Exception:
                continue
            mini.thumbnail((lado, lado))
            fig.paste(mini, (60 + j * (lado + margem), y))
    fig.save(saida / "regua" / "mosaico.jpg", quality=84)


if __name__ == "__main__":
    main()
