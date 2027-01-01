#!/usr/bin/env python3
"""Aplica a cada pack de packs/ as camadas listadas no ordem.txt dele.

Para cada linha nova de uma camada, conferir o projeto na origem e chamar o packwiz.
Linhas ja aplicadas ficam em packs/<nome>/aplicadas.json e nao sao repetidas, para que a
versao de um mod so mude por decisao registrada (packwiz update), nunca por acaso.

Saidas:
  packs/<nome>/         arquivos .pw.toml e indice, prontos para commit
  docs/MODS.md          lista do que esta no pack
  saida/montagem.md     relatorio desta rodada (fora do git)
"""
import datetime
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tomllib
import urllib.error
import urllib.parse
import urllib.request

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PACKS = RAIZ / "packs"
PACK = PACKS / "base"  # trocado a cada volta do laco principal
CAMADAS = RAIZ / "camadas"
COMUM = RAIZ / "comum"
SAIDA = RAIZ / "saida"
UA = "Thalikbussacro/adamar-minecraft (montagem do pack em CI)"
SEM_REDE = os.environ.get("ADAMAR_SEM_REDE") == "1"
LOADER = "neoforge"


def ler_pack():
    with open(PACK / "pack.toml", "rb") as f:
        return tomllib.load(f)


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


def metadados():
    return {p.relative_to(PACK).as_posix() for p in PACK.rglob("*.pw.toml")}


def rodar(cmd):
    r = subprocess.run(cmd, cwd=PACK, text=True, capture_output=True)
    return r.returncode, (r.stdout + r.stderr).strip()


def ler_camada(nome):
    arq = CAMADAS / f"{nome}.txt"
    if not arq.exists():
        return None
    itens = []
    for bruto in arq.read_text(encoding="utf-8").splitlines():
        linha = bruto.split("#", 1)[0].strip()
        if not linha:
            continue
        partes = linha.split()
        origem, resto = partes[0], partes[1:]
        opcoes = {p.split("=", 1)[0]: p.split("=", 1)[1] for p in resto if "=" in p and not p.startswith("http")}
        args = [p for p in resto if not ("=" in p and not p.startswith("http"))]
        itens.append({"origem": origem, "args": args, "opcoes": opcoes, "linha": linha})
    return itens


def ajustar_lado(arquivos, lado, id_projeto=None):
    for rel in arquivos:
        p = PACK / rel
        txt = p.read_text(encoding="utf-8")
        if id_projeto and f'mod-id = "{id_projeto}"' not in txt:
            continue
        novo = re.sub(r'^side = ".*"$', f'side = "{lado}"', txt, count=1, flags=re.M)
        if novo != txt:
            p.write_text(novo, encoding="utf-8")


def aplicar_mr(item, mc):
    slug = item["args"][0]
    info = {"id": slug}
    id_projeto = None
    id_versao = item["opcoes"].get("versao")
    # Sem pedido em contrario, entra a versao estavel mais nova. canal=beta, canal=alpha ou canal=qualquer mudam isso.
    canal = item["opcoes"].get("canal", "release")
    if not SEM_REDE:
        st, proj = api(f"https://api.modrinth.com/v2/project/{urllib.parse.quote(slug)}")
        if st == 404:
            return False, "projeto não existe no Modrinth com esse slug", info
        if st != 200:
            return False, f"Modrinth respondeu {st}", info
        id_projeto = proj["id"]
        info.update(titulo=proj.get("title"), licenca=(proj.get("license") or {}).get("id"),
                    cliente=proj.get("client_side"), servidor=proj.get("server_side"), atualizado=proj.get("updated"))
        if "versao" not in item["opcoes"]:
            filtro = {"game_versions": json.dumps([mc])}
            if proj.get("project_type") == "mod":  # pacote de recursos e shader não têm carregador
                filtro["loaders"] = json.dumps([LOADER])
            q = urllib.parse.urlencode(filtro)
            st, vers = api(f"https://api.modrinth.com/v2/project/{id_projeto}/version?{q}")
            if st == 200 and not vers:
                tem = ", ".join(proj.get("loaders") or [])
                ult = ", ".join((proj.get("game_versions") or [])[-4:])
                return False, f"sem versão para {mc} {LOADER}. Loaders: {tem}. Últimas versões do jogo: {ult}", info
            if st == 200:
                escolhida = vers[0] if canal == "qualquer" else next(
                    (v for v in vers if v.get("version_type") == canal), None)
                if escolhida is None:
                    escolhida = vers[0]
                    info["aviso"] = f"sem versão no canal {canal}, ficou a mais nova"
                id_versao = escolhida.get("id")
                info.update(versao=escolhida.get("version_number"), publicado=escolhida.get("date_published"),
                            canal=escolhida.get("version_type"))
    if id_versao and id_projeto:
        cmd = ["packwiz", "modrinth", "add", "--project-id", id_projeto, "--version-id", id_versao, "-y"]
    elif id_versao:
        cmd = ["packwiz", "modrinth", "add", "--version-id", id_versao, "-y"]
    else:
        cmd = ["packwiz", "modrinth", "add", slug, "-y"]
    antes = metadados()
    rc, out = rodar(cmd)
    novos = sorted(metadados() - antes)
    info["arquivos"] = novos
    info["saida"] = out[-600:]
    if rc != 0:
        return False, "packwiz falhou", info
    if "lado" in item["opcoes"]:
        ajustar_lado(novos, item["opcoes"]["lado"], id_projeto)
    return True, "adicionado" if novos else "já estava no pack", info


def aplicar_cf(item, mc):
    slug = item["args"][0]
    info = {"id": slug}
    antes = metadados()
    rc, out = rodar(["packwiz", "curseforge", "add", f"https://www.curseforge.com/minecraft/mc-mods/{slug}", "-y"])
    novos = sorted(metadados() - antes)
    info["arquivos"] = novos
    info["saida"] = out[-600:]
    if rc != 0:
        return False, "packwiz falhou", info
    if "lado" in item["opcoes"]:
        ajustar_lado(novos, item["opcoes"]["lado"])
    return True, "adicionado" if novos else "já estava no pack", info


def aplicar_url(item, mc):
    if len(item["args"]) < 2:
        return False, "formato: url <nome> <endereço>", {}
    nome, url = item["args"][0], item["args"][1]
    info = {"id": nome}
    antes = metadados()
    rc, out = rodar(["packwiz", "url", "add", nome, url])
    novos = sorted(metadados() - antes)
    info["arquivos"] = novos
    info["saida"] = out[-600:]
    if rc != 0:
        return False, "packwiz falhou", info
    if "lado" in item["opcoes"]:
        ajustar_lado(novos, item["opcoes"]["lado"])
    return True, "adicionado", info


def buscar(item, mc):
    termos = " ".join(item["args"])
    facetas = json.dumps([["project_type:mod"], [f"categories:{LOADER}"], [f"versions:{mc}"]])
    q = urllib.parse.urlencode({"query": termos, "limit": 6, "facets": facetas})
    st, dados = api(f"https://api.modrinth.com/v2/search?{q}")
    if st != 200:
        return False, f"busca respondeu {st}", {"id": termos}
    achados = [{"slug": h.get("slug"), "titulo": h.get("title"), "autor": h.get("author"),
                "downloads": h.get("downloads"), "licenca": h.get("license"),
                "atualizado": (h.get("date_modified") or "")[:10]} for h in dados.get("hits", [])]
    return True, f"{len(achados)} candidatos", {"id": termos, "candidatos": achados}


def aplicar_gh(item, mc):
    """Release do GitHub por tag. Formato: gh <dono/repo> tag=<tag> padrao=<expressão> [nome=<nome>]."""
    repo = item["args"][0]
    tag = item["opcoes"].get("tag")
    padrao = item["opcoes"].get("padrao", "")
    nome = item["opcoes"].get("nome", repo.split("/")[-1])
    info = {"id": repo}
    if not tag:
        return False, "falta tag=<tag>", info
    st, rel = api(f"https://api.github.com/repos/{repo}/releases/tags/{urllib.parse.quote(tag)}",
                  os.environ.get("GITHUB_TOKEN"))
    if st != 200:
        return False, f"GitHub respondeu {st} para a tag {tag}", info
    jars = [a for a in rel.get("assets", []) if a["name"].endswith(".jar")
            and not re.search(r"(sources|dev|api|javadoc)\.jar$", a["name"])]
    certos = [a for a in jars if re.search(padrao, a["name"], re.I)]
    if len(certos) != 1:
        nomes = ", ".join(a["name"] for a in jars) or "nenhum .jar"
        return False, f"{len(certos)} arquivos batem com '{padrao}'. Arquivos da release: {nomes}", info
    arq = certos[0]
    info.update(versao=f"{tag} ({arq['name']})", publicado=rel.get("published_at"))
    antes = metadados()
    rc, out = rodar(["packwiz", "url", "add", nome, arq["browser_download_url"], "--force"])
    novos = sorted(metadados() - antes)
    info["arquivos"] = novos
    info["saida"] = out[-600:]
    if rc != 0:
        return False, "packwiz falhou", info
    if "lado" in item["opcoes"]:
        ajustar_lado(novos, item["opcoes"]["lado"])
    return True, "adicionado" if novos else "já estava no pack", info


APLICAR = {"mr": aplicar_mr, "cf": aplicar_cf, "url": aplicar_url, "gh": aplicar_gh}


def aplicar_ajustes():
    """Aplica camadas/ajustes.txt. Formato: lado <arquivo sem extensão> <client|server|both>."""
    arq = CAMADAS / "ajustes.txt"
    if not arq.exists():
        return []
    rel = ["## Ajustes", ""]
    for bruto in arq.read_text(encoding="utf-8").splitlines():
        linha = bruto.split("#", 1)[0].strip()
        if not linha:
            continue
        partes = linha.split()
        if len(partes) != 3 or partes[0] != "lado" or partes[2] not in ("client", "server", "both"):
            rel.append(f"- FALHA `{linha}`: formato desconhecido")
            continue
        alvos = [m for m in metadados() if pathlib.Path(m).name == f"{partes[1]}.pw.toml"]
        if not alvos:
            rel.append(f"- `{linha}`: arquivo ainda não está no pack")
            continue
        ajustar_lado(alvos, partes[2])
        rel.append(f"- OK `{linha}`")
    rel.append("")
    return rel


def linhas_mods():
    linhas = ["| Nome | Arquivo | Lado | Origem |", "| --- | --- | --- | --- |"]
    total = 0
    for rel in sorted(metadados()):
        with open(PACK / rel, "rb") as f:
            d = tomllib.load(f)
        up = d.get("update", {})
        if "modrinth" in up:
            origem = f"Modrinth `{up['modrinth'].get('mod-id')}`, versão `{up['modrinth'].get('version')}`"
        elif "curseforge" in up:
            origem = f"CurseForge projeto `{up['curseforge'].get('project-id')}`, arquivo `{up['curseforge'].get('file-id')}`"
        elif "github" in up:
            origem = f"GitHub `{up['github'].get('slug')}`, tag `{up['github'].get('tag')}`"
        else:
            origem = "endereço direto"
        nome = str(d.get("name", "")).replace("|", "/")
        linhas.append(f"| {nome} | `{d.get('filename', '')}` | {d.get('side', 'both')} | {origem} |")
        total += 1
    return linhas, total


def ler_ordem(pack, vistos=()):
    """Camadas de um pack. Uma linha @nome traz antes as camadas de outro pack."""
    arq = pack / "ordem.txt"
    camadas = []
    if not arq.exists() or pack.name in vistos:
        return camadas
    for bruto in arq.read_text(encoding="utf-8").splitlines():
        linha = bruto.split("#", 1)[0].strip()
        if not linha:
            continue
        if linha.startswith("@"):
            for c in ler_ordem(PACKS / linha[1:], vistos + (pack.name,)):
                if c not in camadas:
                    camadas.append(c)
        elif linha not in camadas:
            camadas.append(linha)
    return camadas


def copiar_comum(pack):
    """Copia a pasta comum/ para dentro do pack. E a configuracao que vale para todos os packs."""
    copiados = []
    if not COMUM.is_dir():
        return copiados
    for arq in sorted(COMUM.rglob("*")):
        if not arq.is_file() or arq.name == "LEIAME.md":
            continue
        destino = pack / arq.relative_to(COMUM)
        destino.parent.mkdir(parents=True, exist_ok=True)
        if not destino.exists() or destino.read_bytes() != arq.read_bytes():
            shutil.copyfile(arq, destino)
            copiados.append(str(arq.relative_to(COMUM)))
    return copiados


def montar_pack(pack, rel, mods_md):
    global PACK
    PACK = pack
    dados = ler_pack()
    mc = dados["versions"]["minecraft"]
    neo = dados["versions"].get(LOADER, "?")
    arq_estado = pack / "aplicadas.json"
    estado = json.loads(arq_estado.read_text(encoding="utf-8")) if arq_estado.exists() else {}
    ordem = ler_ordem(pack)
    rel += [f"# Pack {pack.name}", "", f"- Minecraft {mc}, NeoForge {neo}", f"- Camadas: {', '.join(ordem)}", ""]
    falhas = 0
    # Linha que saiu das camadas leva o mod embora. Vem antes de aplicar, porque a linha nova
    # pode gravar um arquivo de mesmo nome (troca de origem ou de opção do mesmo mod).
    atuais = {item["linha"] for camada in ordem for item in (ler_camada(camada) or [])}
    saem = [k for k in estado if k not in atuais]
    if saem:
        ficam = {a for k, v in estado.items() if k in atuais for a in v.get("arquivos", [])}
        # Mesma origem e mesmo mod numa linha que já está aplicada: só mudou a opção. O arquivo passa para ela.
        mesmo_mod = {tuple(k.split()[:2]): k for k in atuais if k in estado}
        rel += [f"## {pack.name}: linhas que saíram das camadas", ""]
        for chave in saem:
            herdeira = mesmo_mod.get(tuple(chave.split()[:2]))
            if herdeira:
                juntos = sorted(set(estado[herdeira].get("arquivos", [])) | set(estado[chave].get("arquivos", [])))
                estado[herdeira]["arquivos"] = juntos
                rel.append(f"- `{chave}` virou `{herdeira}`. Nenhum arquivo apagado")
                del estado[chave]
                continue
            apagados = []
            for arq in estado[chave].get("arquivos", []):
                if arq not in ficam and (pack / arq).exists():
                    (pack / arq).unlink()
                    apagados.append(arq)
            rel.append(f"- SAIU `{chave}`. Arquivos apagados: {', '.join(apagados) or 'nenhum'}")
            del estado[chave]
        rel.append("")
    for camada in ordem:
        itens = ler_camada(camada)
        rel.append(f"## {pack.name}: {camada}")
        rel.append("")
        if itens is None:
            rel.append("- FALHA: arquivo da camada não encontrado.")
            rel.append("")
            falhas += 1
            continue
        repetidos = 0
        for item in itens:
            chave = item["linha"]
            if item["origem"] == "busca":
                ok, msg, info = (True, "busca pulada (sem rede)", {"id": " ".join(item["args"])}) if SEM_REDE else buscar(item, mc)
                rel.append(f"- BUSCA `{info.get('id')}`: {msg}")
                for c in info.get("candidatos", []):
                    rel.append(f"  - `{c['slug']}` | {c['titulo']} | {c['autor']} | {c['downloads']} downloads | {c['licenca']} | {c['atualizado']}")
                continue
            if chave in estado:
                repetidos += 1
                continue
            if item["origem"] not in APLICAR or not item["args"]:
                rel.append(f"- FALHA `{chave}`: origem desconhecida ou linha incompleta")
                falhas += 1
                continue
            ok, msg, info = APLICAR[item["origem"]](item, mc)
            if ok:
                estado[chave] = {"arquivos": info.get("arquivos", []), "versao": info.get("versao"),
                                 "quando": datetime.date.today().isoformat()}
                extra = []
                for k in ("titulo", "versao", "canal", "aviso", "licenca", "cliente", "servidor"):
                    if info.get(k):
                        extra.append(f"{k} {info[k]}")
                rel.append(f"- OK `{chave}`: {msg}. {'. '.join(extra)}")
                for a in info.get("arquivos", []):
                    rel.append(f"  - `{a}`")
            else:
                falhas += 1
                rel.append(f"- FALHA `{chave}`: {msg}")
                if info.get("saida"):
                    rel.append("  ```")
                    rel += ["  " + l for l in info["saida"].splitlines()[-8:]]
                    rel.append("  ```")
        if repetidos:
            rel.append(f"- {repetidos} linhas já aplicadas em rodada anterior")
        rel.append("")
    rel += aplicar_ajustes()
    copiados = copiar_comum(pack)
    if copiados:
        rel += [f"## {pack.name}: configuração comum", ""] + [f"- copiado `{c}`" for c in copiados] + [""]
    rc, out = rodar(["packwiz", "refresh"])
    linhas, total = linhas_mods()
    rel.append(f"## {pack.name}: índice")
    rel.append("")
    rel.append(f"- `packwiz refresh`: {'ok' if rc == 0 else 'FALHOU'}")
    if rc != 0:
        rel += ["```", out[-800:], "```"]
    rel.append(f"- Arquivos de metadados: {total}")
    rel.append(f"- Falhas nesta rodada: {falhas}")
    rel.append("")
    arq_estado.write_text(json.dumps(estado, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    mods_md += [f"## Pack {pack.name}", "", f"Camadas: {', '.join(ordem)}.", ""] + linhas + ["", f"Total: {total} arquivos.", ""]
    return rc


def main():
    SAIDA.mkdir(exist_ok=True)
    rel = [f"Montagem de {datetime.datetime.now(datetime.timezone.utc).strftime('%d/%m/%Y %H:%M')} UTC", ""]
    mods_md = ["# Mods dos packs", "", "Gerado por `ferramentas/montar.py` a partir de `packs/`. Não editar à mão.", ""]
    pior = 0
    for pack in sorted(p for p in PACKS.iterdir() if (p / "pack.toml").exists()):
        pior = max(pior, montar_pack(pack, rel, mods_md))
    (RAIZ / "docs").mkdir(exist_ok=True)
    (RAIZ / "docs" / "MODS.md").write_text("\n".join(mods_md).rstrip("\n") + "\n", encoding="utf-8")
    (SAIDA / "montagem.md").write_text("\n".join(rel) + "\n", encoding="utf-8")
    print("\n".join(rel))
    return 1 if pior != 0 else 0


if __name__ == "__main__":
    sys.exit(main())
