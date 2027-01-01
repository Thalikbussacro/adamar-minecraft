#!/usr/bin/env python3
"""Sonda de mods: consulta as plataformas sem mexer no pack.

Serve para escolher mods antes de abrir uma rodada. O ambiente do agente não
alcança Modrinth nem CurseForge, então a consulta roda no GitHub Actions.

Uso: python3 ferramentas/sonda.py sondas/pedido.txt saida/sonda.md

Linhas do pedido:
  mr <slug>            ficha do projeto no Modrinth, versões para o jogo e dependências
  busca <termos>       candidatos no Modrinth para o jogo e o carregador do pack.
                       Opções: limite=N, ordem=downloads|follows|newest|updated, tipo=resourcepack|shader|datapack, lado=cliente
  texto <slug>         texto da página do projeto no Modrinth (opção letras=N)
  gh <dono/repo>       licença e lançamentos de um repositório do GitHub
  cf <slug>            ficha do projeto no CurseForge, pelo serviço cfwidget
"""
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = "Thalikbussacro/adamar-minecraft (sonda)"
MC = os.environ.get("MC", "1.21.1")
LOADER = os.environ.get("LOADER", "neoforge")
TOKEN = os.environ.get("GITHUB_TOKEN")


def api(url, token=None):
    """GET com JSON. Devolve (status, dados). Status 0 significa falha de rede."""
    cab = {"User-Agent": UA, "Accept": "application/json"}
    if token:
        cab["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=cab)
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:  # rede, JSON
        return 0, {"erro": str(e)}


def cortar(texto, n):
    texto = " ".join((texto or "").split()).replace("|", "/")
    return texto if len(texto) <= n else texto[: n - 1] + "…"


def sonda_mr(slug, pendentes):
    st, p = api(f"https://api.modrinth.com/v2/project/{urllib.parse.quote(slug)}")
    if st == 404:
        return [f"### `mr {slug}`", "", "- **Não existe** no Modrinth com esse identificador.", ""]
    if st != 200:
        return [f"### `mr {slug}`", "", f"- Modrinth respondeu {st}.", ""]
    lic = (p.get("license") or {}).get("id")
    out = [f"### `mr {slug}`: {p.get('title')}" + ("" if p.get("project_type") == "mod" else f" ({p.get('project_type')})"), "",
           f"- {cortar(p.get('description'), 200)}",
           f"- Licença: {lic}. Cliente: {p.get('client_side')}. Servidor: {p.get('server_side')}. "
           f"Downloads: {p.get('downloads')}. Atualizado: {(p.get('updated') or '')[:10]}.",
           f"- Código: {p.get('source_url') or 'não informado'}"]
    filtro = {"game_versions": json.dumps([MC])}
    if p.get("project_type") == "mod":  # pacote de recursos e shader não têm carregador
        filtro["loaders"] = json.dumps([LOADER])
    q = urllib.parse.urlencode(filtro)
    st, vers = api(f"https://api.modrinth.com/v2/project/{p['id']}/version?{q}")
    if st != 200:
        out += [f"- Versões: Modrinth respondeu {st}.", ""]
        return out
    if not vers:
        out += [f"- **Sem versão para {MC} {LOADER}.** Carregadores: {', '.join(p.get('loaders') or [])}. "
                f"Últimas versões do jogo: {', '.join((p.get('game_versions') or [])[-5:])}.", ""]
        return out
    estavel = next((v for v in vers if v.get("version_type") == "release"), None)
    out.append(f"- Versões para {MC} {LOADER}: {len(vers)}. Estável mais nova: "
               f"{estavel.get('version_number') if estavel else 'nenhuma'}.")
    for v in vers[:3]:
        deps = []
        for d in v.get("dependencies") or []:
            pid = d.get("project_id")
            if pid:
                pendentes.add(pid)
                deps.append(f"{d.get('dependency_type')} <<{pid}>>")
            elif d.get("file_name"):
                deps.append(f"{d.get('dependency_type')} {d.get('file_name')}")
        arq = (v.get("files") or [{}])[0]
        out.append(f"  - `{v.get('version_number')}` ({v.get('version_type')}, {(v.get('date_published') or '')[:10]}, "
                   f"{arq.get('filename')}, {round((arq.get('size') or 0) / 1048576, 1)} MB). "
                   f"Dependências: {', '.join(deps) if deps else 'nenhuma declarada'}.")
    out.append("")
    return out


def sonda_texto(resto):
    """texto <slug> [letras=N]: o texto da página do projeto no Modrinth, para ler funções e opções."""
    partes = resto.split()
    slug = partes[0]
    letras = next((int(x.split("=", 1)[1]) for x in partes[1:] if x.startswith("letras=")), 2600)
    st, p = api(f"https://api.modrinth.com/v2/project/{urllib.parse.quote(slug)}")
    if st != 200:
        return [f"### `texto {slug}`", "", f"- Modrinth respondeu {st}.", ""]
    corpo = p.get("body") or ""
    corpo = re.sub(r"<[^>]+>", " ", corpo)                    # marcas de HTML
    corpo = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", corpo)        # imagens
    corpo = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", corpo)    # links viram só o texto
    corpo = re.sub(r"[ \t]+", " ", corpo)
    corpo = re.sub(r"\n\s*\n+", "\n", corpo).strip()
    return [f"### `texto {slug}`: {p.get('title')}", "", "```", corpo[:letras], "```", ""]


def sonda_busca(resto):
    """busca <termos> [limite=N] [ordem=relevance|downloads|follows|newest|updated] [tipo=mod|resourcepack|shader|datapack] [lado=cliente]"""
    termos, op = [], {}
    for t in resto.split():
        chave, sep, valor = t.partition("=")
        if sep and chave in ("limite", "ordem", "tipo", "lado"):
            op[chave] = valor
        else:
            termos.append(t)
    termos = " ".join(termos)
    tipo = op.get("tipo", "mod")
    facetas = [[f"project_type:{tipo}"], [f"versions:{MC}"]]
    if tipo == "mod":
        facetas.append([f"categories:{LOADER}"])
    if op.get("lado") == "cliente":
        facetas += [["client_side:required", "client_side:optional"], ["server_side:unsupported", "server_side:optional"]]
    q = urllib.parse.urlencode({"query": termos, "limit": int(op.get("limite", 8)),
                                "index": op.get("ordem", "relevance"), "facets": json.dumps(facetas)})
    st, dados = api(f"https://api.modrinth.com/v2/search?{q}")
    out = [f"### `busca {resto}`", ""]
    if st != 200:
        return out + [f"- Modrinth respondeu {st}.", ""]
    hits = dados.get("hits", [])
    if not hits:
        return out + ["- Nenhum candidato.", ""]
    out += ["| Identificador | Título | Licença | Downloads | Seguidores | Atualizado | Lados | Descrição |",
            "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for h in hits:
        out.append(f"| `{h.get('slug')}` | {cortar(h.get('title'), 40)} | {h.get('license')} | {h.get('downloads')} | "
                   f"{h.get('follows')} | {(h.get('date_modified') or '')[:10]} | "
                   f"c:{h.get('client_side')} s:{h.get('server_side')} | {cortar(h.get('description'), 130)} |")
    out.append("")
    return out


def sonda_gh(repo):
    out = [f"### `gh {repo}`", ""]
    st, r = api(f"https://api.github.com/repos/{repo}", TOKEN)
    if st != 200:
        return out + [f"- GitHub respondeu {st}.", ""]
    lic = (r.get("license") or {}).get("spdx_id")
    out.append(f"- {cortar(r.get('description'), 160)}")
    out.append(f"- Licença detectada: {lic}. Último envio: {(r.get('pushed_at') or '')[:10]}. "
               f"Ramo principal: {r.get('default_branch')}. Arquivado: {r.get('archived')}.")
    st, rels = api(f"https://api.github.com/repos/{repo}/releases?per_page=8", TOKEN)
    if st != 200 or not rels:
        return out + [f"- Lançamentos: {'nenhum' if st == 200 else f'GitHub respondeu {st}'}.", ""]
    for rel in rels:
        nomes = ", ".join(f"{a.get('name')} ({round((a.get('size') or 0) / 1048576, 1)} MB)"
                          for a in rel.get("assets") or [])
        out.append(f"  - `{rel.get('tag_name')}` ({(rel.get('published_at') or '')[:10]}"
                   f"{', pré-lançamento' if rel.get('prerelease') else ''}): {nomes or 'sem arquivo'}")
    out.append("")
    return out


def sonda_cf(slug):
    out = [f"### `cf {slug}`", ""]
    url = f"https://api.cfwidget.com/minecraft/mc-mods/{urllib.parse.quote(slug)}"
    st, d = 0, None
    for _ in range(4):
        st, d = api(url)
        if st == 200:
            break
        time.sleep(4)  # o serviço responde 202 enquanto busca o projeto pela primeira vez
    if st != 200 or not d:
        return out + [f"- cfwidget respondeu {st}. Conferir à mão em <https://www.curseforge.com/minecraft/mc-mods/{slug}>.", ""]
    out.append(f"- {d.get('title')}: {cortar(d.get('summary'), 160)}")
    out.append(f"- Licença: {d.get('license')}. Downloads: {(d.get('downloads') or {}).get('total')}.")
    arquivos = [f for f in d.get("files") or []
                if MC in (f.get("versions") or []) and any(x.lower() == LOADER for x in f.get("versions") or [])]
    arquivos.sort(key=lambda f: f.get("uploaded_at") or "", reverse=True)
    if not arquivos:
        vistos = sorted({x for f in d.get("files") or [] for x in f.get("versions") or []})
        return out + [f"- **Sem arquivo para {MC} {LOADER}** na lista recente. Marcas vistas: {', '.join(vistos[-14:])}.", ""]
    for f in arquivos[:3]:
        out.append(f"  - `{f.get('name')}` ({f.get('type')}, {(f.get('uploaded_at') or '')[:10]}, id {f.get('id')})")
    out.append("")
    return out


def main():
    pedido = pathlib.Path(sys.argv[1])
    saida = pathlib.Path(sys.argv[2])
    saida.parent.mkdir(parents=True, exist_ok=True)
    linhas, pendentes = [], set()
    for bruta in pedido.read_text(encoding="utf-8").splitlines():
        ln = bruta.strip()
        if ln.startswith("## "):
            linhas += [ln, ""]
            continue
        if not ln or ln.startswith("#"):
            continue
        tipo, _, resto = ln.partition(" ")
        resto = resto.strip()
        try:
            if tipo == "mr":
                linhas += sonda_mr(resto, pendentes)
            elif tipo == "busca":
                linhas += sonda_busca(resto)
            elif tipo == "texto":
                linhas += sonda_texto(resto)
            elif tipo == "gh":
                linhas += sonda_gh(resto)
            elif tipo == "cf":
                linhas += sonda_cf(resto)
            else:
                linhas += [f"### `{ln}`", "", "- Linha não entendida.", ""]
        except Exception as e:  # uma consulta ruim não derruba as outras
            linhas += [f"### `{ln}`", "", f"- Falhou: {e}", ""]
        time.sleep(0.15)
    # Troca os códigos de projeto das dependências por nome e identificador.
    nomes = {}
    ids = sorted(pendentes)
    for i in range(0, len(ids), 60):
        q = urllib.parse.urlencode({"ids": json.dumps(ids[i:i + 60])})
        st, ps = api(f"https://api.modrinth.com/v2/projects?{q}")
        if st == 200:
            for p in ps:
                nomes[p["id"]] = f"`{p.get('slug')}`"
    texto = "\n".join(linhas)
    for pid in ids:
        texto = texto.replace(f"<<{pid}>>", nomes.get(pid, pid))
    cab = [f"# Sonda de mods ({MC}, {LOADER})", "",
           "Consulta às plataformas, sem mexer no pack. Pedido em `sondas/pedido.txt`.", ""]
    saida.write_text("\n".join(cab) + texto + "\n", encoding="utf-8")
    print(f"sonda escrita em {saida}")


if __name__ == "__main__":
    main()
