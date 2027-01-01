#!/usr/bin/env python3
"""Aplica ao pack as camadas listadas em camadas/ordem.txt.

Para cada linha nova de uma camada, conferir o projeto na origem e chamar o packwiz.
Linhas ja aplicadas ficam em camadas/aplicadas.json e nao sao repetidas, para que a
versao de um mod so mude por decisao registrada (packwiz update), nunca por acaso.

Saidas:
  pack/                 arquivos .pw.toml e indice, prontos para commit
  docs/MODS.md          lista do que esta no pack
  saida/montagem.md     relatorio desta rodada (fora do git)
"""
import datetime
import json
import os
import pathlib
import re
import subprocess
import sys
import tomllib
import urllib.error
import urllib.parse
import urllib.request

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PACK = RAIZ / "pack"
CAMADAS = RAIZ / "camadas"
ESTADO = CAMADAS / "aplicadas.json"
SAIDA = RAIZ / "saida"
UA = "Thalikbussacro/adamar-minecraft (montagem do pack em CI)"
SEM_REDE = os.environ.get("ADAMAR_SEM_REDE") == "1"
LOADER = "neoforge"


def ler_pack():
    with open(PACK / "pack.toml", "rb") as f:
        return tomllib.load(f)


def api(url):
    """GET com JSON. Devolve (status, dados). Status 0 significa falha de rede."""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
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
            q = urllib.parse.urlencode({"loaders": json.dumps([LOADER]), "game_versions": json.dumps([mc])})
            st, vers = api(f"https://api.modrinth.com/v2/project/{id_projeto}/version?{q}")
            if st == 200 and not vers:
                tem = ", ".join(proj.get("loaders") or [])
                ult = ", ".join((proj.get("game_versions") or [])[-4:])
                return False, f"sem versão para {mc} {LOADER}. Loaders: {tem}. Últimas versões do jogo: {ult}", info
            if st == 200:
                info.update(versao=vers[0].get("version_number"), publicado=vers[0].get("date_published"),
                            canal=vers[0].get("version_type"))
    if "versao" in item["opcoes"]:
        cmd = ["packwiz", "modrinth", "add", "--version-id", item["opcoes"]["versao"], "-y"]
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


APLICAR = {"mr": aplicar_mr, "cf": aplicar_cf, "url": aplicar_url}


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


def gerar_mods_md():
    linhas = ["# Mods do pack", "",
              "Gerado por `ferramentas/montar.py` a partir de `pack/`. Não editar à mão.", "",
              "| Nome | Arquivo | Lado | Origem | Pasta |", "| --- | --- | --- | --- | --- |"]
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
        linhas.append(f"| {nome} | `{d.get('filename', '')}` | {d.get('side', 'both')} | {origem} | `{pathlib.Path(rel).parent.as_posix()}` |")
        total += 1
    linhas += ["", f"Total: {total} arquivos."]
    (RAIZ / "docs").mkdir(exist_ok=True)
    (RAIZ / "docs" / "MODS.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return total


def main():
    SAIDA.mkdir(exist_ok=True)
    pack = ler_pack()
    mc = pack["versions"]["minecraft"]
    neo = pack["versions"].get(LOADER, "?")
    estado = json.loads(ESTADO.read_text(encoding="utf-8")) if ESTADO.exists() else {}
    ordem = [l.split("#", 1)[0].strip() for l in (CAMADAS / "ordem.txt").read_text(encoding="utf-8").splitlines()]
    ordem = [l for l in ordem if l]
    rel = [f"# Montagem do pack", "", f"- Minecraft {mc}, NeoForge {neo}",
           f"- Camadas ativas: {', '.join(ordem)}",
           f"- Quando: {datetime.datetime.now(datetime.timezone.utc).strftime('%d/%m/%Y %H:%M')} UTC", ""]
    falhas = 0
    for camada in ordem:
        itens = ler_camada(camada)
        rel.append(f"## {camada}")
        rel.append("")
        if itens is None:
            rel.append("Arquivo da camada não encontrado.")
            rel.append("")
            falhas += 1
            continue
        for item in itens:
            chave = item["linha"]
            if item["origem"] == "busca":
                ok, msg, info = (True, "busca pulada (sem rede)", {"id": " ".join(item["args"])}) if SEM_REDE else buscar(item, mc)
                rel.append(f"- BUSCA `{info.get('id')}`: {msg}")
                for c in info.get("candidatos", []):
                    rel.append(f"  - `{c['slug']}` | {c['titulo']} | {c['autor']} | {c['downloads']} downloads | {c['licenca']} | {c['atualizado']}")
                continue
            if chave in estado:
                rel.append(f"- já aplicado: `{chave}`")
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
                for k in ("titulo", "versao", "canal", "licenca", "cliente", "servidor"):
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
        rel.append("")
    rel += aplicar_ajustes()
    rc, out = rodar(["packwiz", "refresh"])
    rel.append("## Índice")
    rel.append("")
    rel.append(f"- `packwiz refresh`: {'ok' if rc == 0 else 'FALHOU'}")
    if rc != 0:
        rel += ["```", out[-800:], "```"]
    total = gerar_mods_md()
    rel.append(f"- Arquivos de metadados no pack: {total}")
    rel.append(f"- Falhas nesta rodada: {falhas}")
    ESTADO.write_text(json.dumps(estado, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    (SAIDA / "montagem.md").write_text("\n".join(rel) + "\n", encoding="utf-8")
    print("\n".join(rel))
    return 1 if rc != 0 else 0


if __name__ == "__main__":
    sys.exit(main())
