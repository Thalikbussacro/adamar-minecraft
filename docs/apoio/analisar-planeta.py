"""Lê o mapa e o mapa de biomas de um teste de mundo e confere a emenda e as faixas de clima.
uso: analisar.py <pasta com mapa.jpg e biomas.png> <pasta de saída> <rótulo>"""
import sys, json, pathlib, importlib.util
import numpy as np
from PIL import Image, ImageDraw

ent, sai, rot = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3]
sai.mkdir(parents=True, exist_ok=True)
RAIZ = pathlib.Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("mapa", str(RAIZ / "ferramentas" / "mapa.py"))
mapa = importlib.util.module_from_spec(spec); spec.loader.exec_module(mapa)

bio = Image.open(ent / "biomas.png").convert("RGB")
mp = Image.open(ent / "mapa.jpg").convert("RGB")
print("tamanhos", bio.size, mp.size)
B = np.asarray(bio).astype(np.int32)
h, w, _ = B.shape

FRIO = ("snowy", "frozen", "ice", "grove", "jagged", "cold")
QUENTE = ("desert", "savanna", "jungle", "badlands", "warm", "mangrove")
MAR = ("ocean",)
nomes = ["snowy_plains", "snowy_taiga", "snowy_slopes", "snowy_beach", "frozen_peaks", "jagged_peaks", "ice_spikes", "grove",
         "frozen_river", "frozen_ocean", "deep_frozen_ocean", "cold_ocean", "deep_cold_ocean",
         "taiga", "old_growth_pine_taiga", "old_growth_spruce_taiga", "windswept_hills", "windswept_forest",
         "windswept_gravelly_hills", "stony_peaks", "stony_shore", "meadow", "cherry_grove",
         "plains", "sunflower_plains", "forest", "flower_forest", "birch_forest", "old_growth_birch_forest", "dark_forest",
         "swamp", "mangrove_swamp", "river", "beach", "ocean", "deep_ocean", "lukewarm_ocean", "deep_lukewarm_ocean",
         "warm_ocean", "mushroom_fields",
         "desert", "savanna", "savanna_plateau", "windswept_savanna", "jungle", "sparse_jungle", "bamboo_jungle",
         "badlands", "wooded_badlands", "eroded_badlands"]
def classe(n):
    if any(k in n for k in MAR): return 3
    if any(k in n for k in FRIO): return 0
    if any(k in n for k in QUENTE): return 2
    return 1
def nota(n):
    """Nota de calor do bioma, de 0 (gelo) a 4 (deserto). Mar e rio ficam fora (-1)."""
    if "ocean" in n or n in ("river", "frozen_river", "beach", "stony_shore", "snowy_beach", "mushroom_fields"): return -1
    if any(k in n for k in ("snowy", "frozen", "ice", "jagged")): return 0
    if any(k in n for k in ("taiga", "grove", "windswept_hills", "windswept_forest", "windswept_gravelly", "stony_peaks")): return 1
    if any(k in n for k in ("desert", "badlands")): return 4
    if any(k in n for k in ("savanna", "jungle", "mangrove")): return 3
    return 2
notas = np.array([nota(n) for n in nomes])
cores = np.array([mapa.cor_do_bioma("minecraft:" + n) for n in nomes], np.int32)
cls = np.array([classe(n) for n in nomes])
# cada pixel recebe o bioma de cor mais próxima
flat = B.reshape(-1, 3)
idx = np.empty(len(flat), np.int32)
for a in range(0, len(flat), 400000):
    d = ((flat[a:a + 400000, None, :] - cores[None, :, :]) ** 2).sum(-1)
    idx[a:a + 400000] = d.argmin(1)
idx = idx.reshape(h, w)
C = cls[idx]

# faixas por latitude
faixas = 48
passo = h // faixas
linhas = []
for f in range(faixas):
    parte = C[f * passo:(f + 1) * passo]
    tot = parte.size
    linhas.append([float((parte == k).sum()) / tot for k in range(4)])
L = np.array(linhas)
terra = 1 - L[:, 3]
with np.errstate(divide="ignore", invalid="ignore"):
    frio_t = np.where(terra > 0.05, L[:, 0] / terra, np.nan)
    quente_t = np.where(terra > 0.05, L[:, 2] / terra, np.nan)
N = notas[idx]
calor = []
for f in range(faixas):
    parte = N[f * passo:(f + 1) * passo]
    v = parte[parte >= 0]
    calor.append(None if v.size < 0.05 * parte.size else round(float(v.mean()), 2))
calor_lo = []
passo_x = w // faixas
for f in range(faixas):
    parte = N[:, f * passo_x:(f + 1) * passo_x]
    v = parte[parte >= 0]
    calor_lo.append(None if v.size < 0.05 * parte.size else round(float(v.mean()), 2))
res = {"rotulo": rot, "faixas": faixas, "calor_norte_a_sul": calor, "calor_oeste_a_leste": calor_lo,
       "frio_por_faixa_pct": [None if np.isnan(v) else round(100 * v) for v in frio_t],
       "quente_por_faixa_pct": [None if np.isnan(v) else round(100 * v) for v in quente_t],
       "mar_por_faixa_pct": [round(100 * v) for v in L[:, 3]]}

# emenda: quanto o bioma muda entre a última e a primeira linha, contra a mudança entre linhas vizinhas do meio
def troca(a, b): return float((a != b).mean())
meio_ns = np.mean([troca(idx[r], idx[r + 1]) for r in range(h // 4, 3 * h // 4, 7)])
meio_lo = np.mean([troca(idx[:, c], idx[:, c + 1]) for c in range(w // 4, 3 * w // 4, 7)])
res["emenda_norte_sul_troca_pct"] = round(100 * troca(idx[0], idx[-1]), 1)
res["vizinhas_norte_sul_troca_pct"] = round(100 * float(meio_ns), 1)
res["emenda_leste_oeste_troca_pct"] = round(100 * troca(idx[:, 0], idx[:, -1]), 1)
res["vizinhas_leste_oeste_troca_pct"] = round(100 * float(meio_lo), 1)
# o mesmo com a cor do mapa (relevo e água)
M = np.asarray(mp).astype(np.int32)
def dif(a, b): return float(np.abs(a - b).mean())
mh, mw, _ = M.shape
res["mapa_emenda_ns"] = round(dif(M[0], M[-1]), 1)
res["mapa_vizinhas_ns"] = round(float(np.mean([dif(M[r], M[r + 1]) for r in range(mh // 4, 3 * mh // 4, 7)])), 1)
res["mapa_emenda_lo"] = round(dif(M[:, 0], M[:, -1]), 1)
res["mapa_vizinhas_lo"] = round(float(np.mean([dif(M[:, c], M[:, c + 1]) for c in range(mw // 4, 3 * mw // 4, 7)])), 1)
json.dump(res, open(sai / "analise.json", "w"), indent=1)
print(json.dumps(res))

# imagens: mapa 2x2 com a emenda marcada, e biomas com a faixa de clima ao lado
def duplo(img, nome, lado=1100):
    a = img.resize((lado, lado), Image.LANCZOS)
    t = Image.new("RGB", (2 * lado, 2 * lado))
    for i in (0, 1):
        for j in (0, 1):
            t.paste(a, (i * lado, j * lado))
    d = ImageDraw.Draw(t)
    for k in range(0, 2 * lado, 16):
        d.line([(lado, k), (lado, k + 6)], fill=(255, 255, 255), width=1)
        d.line([(k, lado), (k + 6, lado)], fill=(255, 255, 255), width=1)
    t.save(sai / nome, quality=88)
duplo(mp, f"{rot}-planeta-2x2.jpg")
duplo(bio, f"{rot}-biomas-2x2.jpg", 700)

# faixa de calor ao lado do mapa de biomas
lado = 900
a = bio.resize((lado, lado), Image.NEAREST)
t = Image.new("RGB", (lado + 150, lado), (250, 250, 250))
t.paste(a, (0, 0))
d = ImageDraw.Draw(t)
pal = [(235, 245, 255), (60, 110, 90), (110, 180, 80), (215, 170, 60), (215, 110, 50)]
for f, v in enumerate(calor):
    y0, y1 = f * lado // faixas, (f + 1) * lado // faixas
    if v is None:
        d.rectangle([lado + 10, y0, lado + 140, y1], fill=(90, 130, 200))
        continue
    k = min(4, max(0, int(round(v))))
    d.rectangle([lado + 10, y0, lado + 10 + int(130 * v / 4), y1 - 1], fill=pal[k])
t.save(sai / f"{rot}-biomas-e-calor.jpg", quality=88)
