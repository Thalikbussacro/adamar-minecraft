#!/usr/bin/env python3
"""Desenha o mundo visto de cima a partir dos arquivos de região e mede o terreno.

Uso:
  mapa.py <pasta region> <pasta de saída> [--centro X Z] [--raio R] [--mar Y] [--titulo T]

Saídas na pasta indicada:
  mapa.jpg       cor do bloco do topo, com sombra de relevo e profundidade da água
  biomas.png     um tom por bioma
  metricas.json  números da régua de mundo
  metricas.md    os mesmos números, para leitura

Lê o formato Anvil do jogo (1.18 em diante) sem abrir o jogo. Só usa numpy, scipy e Pillow.
"""
import argparse
import colorsys
import hashlib
import json
import math
import pathlib
import struct
import zlib
import gzip

import numpy as np
from PIL import Image
from scipy import ndimage

# ---------------------------------------------------------------- NBT


class Leitor:
    __slots__ = ("b", "p")

    def __init__(self, b):
        self.b = b
        self.p = 0

    def nome(self):
        (n,) = struct.unpack_from(">H", self.b, self.p)
        self.p += 2
        s = self.b[self.p:self.p + n].decode("utf-8", "replace")
        self.p += n
        return s

    def valor(self, t):
        b = self.b
        if t == 1:
            v = b[self.p]
            self.p += 1
            return v - 256 if v > 127 else v
        if t == 2:
            (v,) = struct.unpack_from(">h", b, self.p)
            self.p += 2
            return v
        if t == 3:
            (v,) = struct.unpack_from(">i", b, self.p)
            self.p += 4
            return v
        if t == 4:
            (v,) = struct.unpack_from(">q", b, self.p)
            self.p += 8
            return v
        if t == 5:
            (v,) = struct.unpack_from(">f", b, self.p)
            self.p += 4
            return v
        if t == 6:
            (v,) = struct.unpack_from(">d", b, self.p)
            self.p += 8
            return v
        if t == 7:
            (n,) = struct.unpack_from(">i", b, self.p)
            self.p += 4
            v = b[self.p:self.p + n]
            self.p += n
            return v
        if t == 8:
            return self.nome()
        if t == 9:
            tt = b[self.p]
            (n,) = struct.unpack_from(">i", b, self.p + 1)
            self.p += 5
            return [self.valor(tt) for _ in range(n)]
        if t == 10:
            d = {}
            while True:
                tt = b[self.p]
                self.p += 1
                if tt == 0:
                    return d
                k = self.nome()
                d[k] = self.valor(tt)
        if t == 11:
            (n,) = struct.unpack_from(">i", b, self.p)
            self.p += 4
            v = np.frombuffer(b, dtype=">i4", count=n, offset=self.p)
            self.p += 4 * n
            return v
        if t == 12:
            (n,) = struct.unpack_from(">i", b, self.p)
            self.p += 4
            v = np.frombuffer(b, dtype=">u8", count=n, offset=self.p).astype(np.uint64)
            self.p += 8 * n
            return v
        raise ValueError(f"tag NBT desconhecida: {t}")


def ler_nbt(dados):
    r = Leitor(dados)
    t = dados[0]
    r.p = 1
    r.nome()
    return r.valor(t)


# ---------------------------------------------------------------- região


def chunks_da_regiao(caminho):
    """Gera (cx, cz, nbt) para cada chunk gravado no arquivo."""
    dados = caminho.read_bytes()
    if len(dados) < 8192:
        return
    tabela = np.frombuffer(dados, dtype=">u4", count=1024)
    for i in np.nonzero(tabela)[0]:
        ent = int(tabela[i])
        ini = (ent >> 8) * 4096
        if ini + 5 > len(dados):
            continue
        (tam,) = struct.unpack_from(">i", dados, ini)
        comp = dados[ini + 4]
        bruto = dados[ini + 5:ini + 4 + tam]
        try:
            if comp == 2:
                bruto = zlib.decompress(bruto)
            elif comp == 1:
                bruto = gzip.decompress(bruto)
            elif comp != 3:
                continue
            yield ler_nbt(bruto)
        except Exception:
            continue


def desempacotar(longs, bits, n):
    """Valores de um vetor compactado do jogo: nenhum valor atravessa dois longs."""
    por = 64 // bits
    idx = np.arange(n)
    mask = np.uint64((1 << bits) - 1)
    return ((longs[idx // por] >> ((idx % por) * bits).astype(np.uint64)) & mask).astype(np.int64)


def escolher(longs, bits, indices):
    por = 64 // bits
    mask = np.uint64((1 << bits) - 1)
    return ((longs[indices // por] >> ((indices % por) * bits).astype(np.uint64)) & mask).astype(np.int64)


# ---------------------------------------------------------------- cores

COR_BLOCO = {
    "grass_block": (112, 160, 62), "short_grass": (112, 160, 62), "tall_grass": (106, 154, 58),
    "fern": (96, 140, 60), "large_fern": (96, 140, 60), "dirt": (134, 96, 67), "coarse_dirt": (119, 85, 59),
    "rooted_dirt": (134, 96, 67), "podzol": (106, 76, 44), "mycelium": (111, 99, 105), "mud": (60, 57, 60),
    "dirt_path": (148, 121, 65), "farmland": (110, 72, 44), "sand": (219, 207, 163), "red_sand": (190, 102, 33),
    "sandstone": (216, 203, 155), "red_sandstone": (186, 99, 29), "gravel": (131, 127, 126),
    "stone": (125, 125, 125), "andesite": (136, 136, 136), "diorite": (188, 188, 188), "granite": (149, 103, 85),
    "deepslate": (80, 80, 82), "tuff": (108, 109, 102), "calcite": (223, 224, 220), "dripstone_block": (134, 107, 92),
    "cobblestone": (127, 127, 127), "mossy_cobblestone": (110, 118, 94), "moss_block": (89, 109, 45),
    "moss_carpet": (89, 109, 45), "clay": (160, 166, 179), "snow": (249, 254, 254), "snow_block": (249, 254, 254),
    "powder_snow": (248, 253, 253), "ice": (145, 183, 253), "packed_ice": (141, 180, 250), "blue_ice": (116, 167, 253),
    "water": (58, 98, 190), "bubble_column": (58, 98, 190), "lava": (207, 92, 15), "magma_block": (142, 63, 31),
    "obsidian": (15, 10, 24), "basalt": (73, 72, 77), "smooth_basalt": (72, 72, 78), "blackstone": (42, 36, 41),
    "terracotta": (152, 94, 67), "lily_pad": (32, 128, 48), "seagrass": (58, 98, 190), "kelp": (58, 98, 190),
    "sugar_cane": (148, 192, 101), "cactus": (85, 127, 43), "bamboo": (93, 144, 19), "dead_bush": (107, 78, 40),
    "pumpkin": (198, 118, 24), "melon": (111, 145, 30), "hay_block": (166, 139, 12), "mangrove_roots": (74, 59, 38),
    "muddy_mangrove_roots": (68, 58, 48), "vine": (68, 120, 38), "bedrock": (85, 85, 85), "air": (0, 0, 0),
    "pointed_dripstone": (134, 107, 92), "amethyst_block": (133, 97, 191), "sculk": (12, 29, 36),
}
COR_FOLHA = {"oak": (58, 110, 32), "birch": (92, 130, 62), "spruce": (46, 84, 52), "jungle": (48, 126, 24),
             "acacia": (92, 124, 36), "dark_oak": (38, 84, 22), "mangrove": (54, 112, 30), "cherry": (229, 173, 194),
             "azalea": (84, 120, 44), "flowering_azalea": (110, 118, 80), "pale_oak": (116, 128, 112)}
AGUA = {"water", "bubble_column", "seagrass", "tall_seagrass", "kelp", "kelp_plant", "ice", "frosted_ice", "lily_pad"}
CAMPO = ("plains", "meadow", "savanna", "steppe", "prairie", "grassland", "field", "shrubland", "pasture", "downs")


def cor_do_bloco(nome):
    n = nome.split(":", 1)[-1]
    if n in COR_BLOCO:
        return COR_BLOCO[n]
    if n.endswith("_leaves"):
        return COR_FOLHA.get(n[:-7], (60, 110, 40))
    if n.endswith(("_log", "_wood", "_stem", "_hyphae")):
        return (104, 83, 50)
    if n.endswith("_planks") or n.endswith(("_stairs", "_slab", "_fence")):
        return (162, 130, 78)
    if n.endswith("terracotta"):
        return (160, 100, 70)
    if n.endswith("concrete") or n.endswith("concrete_powder"):
        return (140, 140, 140)
    if n.endswith("_ore"):
        return (125, 125, 125)
    if "coral" in n:
        return (58, 98, 190)
    if n.endswith(("_sapling", "_bush", "grass", "_roots")) or n in (
            "dandelion", "poppy", "blue_orchid", "allium", "azure_bluet", "oxeye_daisy", "cornflower",
            "lily_of_the_valley", "sunflower", "lilac", "rose_bush", "peony", "torchflower", "pink_petals",
            "red_tulip", "orange_tulip", "white_tulip", "pink_tulip", "sweet_berry_bush", "wheat", "carrots",
            "potatoes", "beetroots", "leaf_litter", "wildflowers", "bush", "firefly_bush", "cocoa"):
        return (112, 160, 62)
    if n.endswith("mushroom") or n.endswith("mushroom_block") or n.endswith("fungus"):
        return (150, 110, 90)
    if "sand" in n:
        return (219, 207, 163)
    if "stone" in n or "slate" in n or "brick" in n:
        return (120, 120, 120)
    if "snow" in n:
        return (249, 254, 254)
    if "dirt" in n or "mud" in n or "soil" in n:
        return (134, 96, 67)
    if "grass" in n or "moss" in n:
        return (112, 160, 62)
    return None


COR_BIOMA = {
    "ocean": (40, 70, 160), "deep_ocean": (28, 50, 130), "cold_ocean": (60, 90, 170), "deep_cold_ocean": (40, 64, 140),
    "frozen_ocean": (150, 170, 220), "deep_frozen_ocean": (120, 140, 200), "lukewarm_ocean": (50, 100, 180),
    "deep_lukewarm_ocean": (36, 78, 150), "warm_ocean": (60, 130, 200), "river": (90, 150, 230),
    "frozen_river": (170, 200, 240), "beach": (236, 224, 170), "snowy_beach": (240, 236, 214),
    "stony_shore": (140, 140, 140), "plains": (150, 200, 90), "sunflower_plains": (176, 210, 90),
    "meadow": (130, 200, 130), "forest": (60, 130, 50), "flower_forest": (90, 150, 80), "birch_forest": (110, 160, 90),
    "old_growth_birch_forest": (120, 170, 100), "dark_forest": (40, 84, 36), "taiga": (50, 100, 80),
    "old_growth_pine_taiga": (60, 96, 70), "old_growth_spruce_taiga": (54, 90, 76), "snowy_taiga": (150, 180, 170),
    "snowy_plains": (240, 246, 246), "ice_spikes": (200, 220, 250), "swamp": (80, 100, 60),
    "mangrove_swamp": (70, 110, 70), "jungle": (60, 160, 30), "sparse_jungle": (100, 170, 50),
    "bamboo_jungle": (110, 180, 40), "savanna": (180, 170, 80), "savanna_plateau": (170, 160, 90),
    "windswept_savanna": (190, 170, 100), "desert": (230, 210, 140), "badlands": (200, 110, 50),
    "eroded_badlands": (210, 120, 60), "wooded_badlands": (180, 130, 70), "windswept_hills": (130, 140, 130),
    "windswept_gravelly_hills": (140, 140, 140), "windswept_forest": (90, 130, 100), "grove": (190, 210, 200),
    "snowy_slopes": (225, 235, 240), "frozen_peaks": (200, 215, 240), "jagged_peaks": (215, 220, 230),
    "stony_peaks": (160, 160, 160), "cherry_grove": (240, 180, 200), "mushroom_fields": (160, 110, 150),
    "pale_garden": (150, 160, 150),
}


def cor_do_bioma(nome):
    n = nome.split(":", 1)[-1]
    if n in COR_BIOMA and nome.startswith("minecraft:"):
        return COR_BIOMA[n]
    h = int(hashlib.md5(nome.encode()).hexdigest()[:8], 16)
    r, g, b = colorsys.hsv_to_rgb((h % 360) / 360.0, 0.45 + ((h >> 9) % 40) / 100.0, 0.55 + ((h >> 17) % 35) / 100.0)
    return (int(r * 255), int(g * 255), int(b * 255))


# ---------------------------------------------------------------- leitura do mundo


class Mundo:
    def __init__(self, x0, z0, x1, z1):
        self.x0, self.z0 = x0, z0
        self.w, self.h = x1 - x0, z1 - z0
        self.sup = np.full((self.h, self.w), -9999, np.int32)   # y do bloco do topo
        self.chao = np.full((self.h, self.w), -9999, np.int32)  # y do chão firme
        self.solo = np.full((self.h, self.w), -9999, np.int32)  # chão sem copa de árvore
        self.bloco = np.zeros((self.h, self.w), np.int32)
        self.bioma = np.zeros((self.h, self.w), np.int32)
        self.blocos = ["?"]
        self.biomas = ["?"]
        self.ib = {"?": 0}
        self.ibi = {"?": 0}
        self.chunks = 0
        self.min_y = None
        self.altura = None

    def _id(self, tabela, lista, nome):
        i = tabela.get(nome)
        if i is None:
            i = len(lista)
            tabela[nome] = i
            lista.append(nome)
        return i

    def somar(self, c):
        if c.get("Status") not in ("minecraft:full", "full"):
            return
        cx, cz = c.get("xPos"), c.get("zPos")
        bx, bz = cx * 16 - self.x0, cz * 16 - self.z0
        if bx + 16 <= 0 or bz + 16 <= 0 or bx >= self.w or bz >= self.h:
            return
        secoes = {s["Y"]: s for s in c.get("sections", []) if "block_states" in s}
        if not secoes:
            return
        min_sec = min(secoes)
        altura = 16 * len(secoes)
        min_y = min_sec * 16
        if self.min_y is None:
            self.min_y, self.altura = min_y, altura
        bits_h = max(1, math.ceil(math.log2(altura + 1)))
        hm = c.get("Heightmaps", {})
        ws = hm.get("WORLD_SURFACE")
        if ws is None:
            return
        topo = desempacotar(ws, bits_h, 256) + min_y - 1          # y do bloco mais alto
        of = hm.get("OCEAN_FLOOR")
        chao = desempacotar(of, bits_h, 256) + min_y - 1 if of is not None else topo
        nl = hm.get("MOTION_BLOCKING_NO_LEAVES")
        solo = desempacotar(nl, bits_h, 256) + min_y - 1 if nl is not None else chao
        col = np.arange(256)
        ids = np.zeros(256, np.int32)
        bio = np.zeros(256, np.int32)
        sec_de = (topo >> 4)
        for sy in np.unique(sec_de):
            s = secoes.get(int(sy))
            sel = sec_de == sy
            if s is None:
                continue
            bs = s["block_states"]
            pal = [self._id(self.ib, self.blocos, p.get("Name", "?")) for p in bs.get("palette", [])]
            if len(pal) == 1 or "data" not in bs:
                ids[sel] = pal[0] if pal else 0
            else:
                bits = max(4, math.ceil(math.log2(len(pal))))
                i = ((topo[sel] & 15) << 8) | col[sel]
                ids[sel] = np.asarray(pal, np.int32)[np.minimum(escolher(bs["data"], bits, i), len(pal) - 1)]
            bm = s.get("biomes")
            if bm:
                palb = [self._id(self.ibi, self.biomas, p) for p in bm.get("palette", [])]
                if len(palb) == 1 or "data" not in bm:
                    bio[sel] = palb[0] if palb else 0
                else:
                    bits = max(1, math.ceil(math.log2(len(palb))))
                    cs = col[sel]
                    i = (((topo[sel] & 15) >> 2) << 4) | (((cs >> 4) >> 2) << 2) | ((cs & 15) >> 2)
                    bio[sel] = np.asarray(palb, np.int32)[np.minimum(escolher(bm["data"], bits, i), len(palb) - 1)]
        # recorte para a área pedida
        xa, za = max(bx, 0), max(bz, 0)
        xb, zb = min(bx + 16, self.w), min(bz + 16, self.h)
        fx, fz = xa - bx, za - bz
        def rec(v):
            return v.reshape(16, 16)[fz:fz + (zb - za), fx:fx + (xb - xa)]
        self.sup[za:zb, xa:xb] = rec(topo)
        self.chao[za:zb, xa:xb] = rec(chao)
        self.solo[za:zb, xa:xb] = rec(solo)
        self.bloco[za:zb, xa:xb] = rec(ids)
        self.bioma[za:zb, xa:xb] = rec(bio)
        self.chunks += 1


def carregar(pasta, x0, z0, x1, z1):
    m = Mundo(x0, z0, x1, z1)
    for rx in range(x0 >> 9, ((x1 - 1) >> 9) + 1):
        for rz in range(z0 >> 9, ((z1 - 1) >> 9) + 1):
            arq = pasta / f"r.{rx}.{rz}.mca"
            if arq.exists():
                for c in chunks_da_regiao(arq):
                    m.somar(c)
    return m


def limites_gerados(pasta):
    """Caixa que envolve todos os arquivos de região da pasta, em blocos."""
    xs, zs = [], []
    for a in pasta.glob("r.*.*.mca"):
        p = a.name.split(".")
        xs.append(int(p[1]))
        zs.append(int(p[2]))
    if not xs:
        return None
    return min(xs) * 512, min(zs) * 512, (max(xs) + 1) * 512, (max(zs) + 1) * 512


# ---------------------------------------------------------------- desenho e medidas


def maior_extensao(mascara, minimo=1):
    """Rotula a máscara e devolve (maior extensão em blocos, quantos componentes passam do mínimo, área do maior)."""
    rot, n = ndimage.label(mascara, structure=np.ones((3, 3)))
    if n == 0:
        return 0, 0, 0
    fatias = ndimage.find_objects(rot)
    maior, conta, area_maior = 0, 0, 0
    for i, f in enumerate(fatias, 1):
        ext = int(math.hypot(f[0].stop - f[0].start, f[1].stop - f[1].start))
        if ext >= minimo:
            conta += 1
        if ext > maior:
            maior = ext
            area_maior = int((rot[f] == i).sum())
    return maior, conta, area_maior


def analisar(m, mar, saida, titulo):
    saida.mkdir(parents=True, exist_ok=True)
    feito = m.sup > -9999
    area = int(feito.sum())
    if area == 0:
        (saida / "metricas.md").write_text("# Mapa\n\n- Nenhum chunk completo na área pedida.\n", encoding="utf-8")
        (saida / "metricas.json").write_text(json.dumps({"area": 0}), encoding="utf-8")
        return {"area": 0}
    nomes = [b.split(":", 1)[-1] for b in m.blocos]
    eh_agua = np.array([n in AGUA for n in nomes])[m.bloco] & feito
    terra = feito & ~eh_agua
    prof = np.where(eh_agua, np.maximum(m.sup - m.chao, 0), 0)

    # cores
    paleta = np.zeros((len(m.blocos), 3), np.float32)
    desconhecidos = {}
    for i, nome in enumerate(m.blocos):
        c = cor_do_bloco(nome)
        if c is None:
            c = (200, 60, 200)
            quantos = int((m.bloco == i).sum()) if nome != "?" else 0
            if quantos:
                desconhecidos[nome] = quantos
        paleta[i] = c
    img = paleta[m.bloco]
    f = np.clip(prof / 24.0, 0, 1)[..., None]
    agua_cor = np.array([70, 116, 206], np.float32) * (1 - f) + np.array([22, 40, 110], np.float32) * f
    img = np.where(eh_agua[..., None], agua_cor, img)
    # Sombra pelo chão sem copa nem planta, alisado para tirar os troncos. Água fica lisa.
    alt = ndimage.median_filter(np.where(feito, np.where(eh_agua, m.sup, m.solo), 0).astype(np.float32), size=3)
    dz = np.zeros_like(alt)
    dz[1:, 1:] = (alt[1:, 1:] - alt[:-1, 1:]) + (alt[1:, 1:] - alt[1:, :-1])
    sombra = np.clip(1.0 + dz * 0.07, 0.72, 1.22)
    sombra = np.where(eh_agua, 1.0, sombra)
    tom = np.clip(0.9 + (alt - mar) / 600.0, 0.85, 1.15)
    tom = np.where(eh_agua, 1.0, tom)
    img = np.clip(img * sombra[..., None] * tom[..., None], 0, 255)
    img[~feito] = (24, 24, 28)
    figura = Image.fromarray(img.astype(np.uint8))
    lado = max(figura.size)
    if lado > 2048:
        k = 2048 / lado
        figura = figura.resize((max(1, int(figura.width * k)), max(1, int(figura.height * k))), Image.LANCZOS)
    figura.save(saida / "mapa.jpg", quality=86)

    pal_b = np.array([cor_do_bioma(b) for b in m.biomas], np.uint8)
    img_b = pal_b[m.bioma]
    img_b[~feito] = (24, 24, 28)
    fig_b = Image.fromarray(img_b)
    if max(fig_b.size) > 1024:
        k = 1024 / max(fig_b.size)
        fig_b = fig_b.resize((max(1, int(fig_b.width * k)), max(1, int(fig_b.height * k))), Image.NEAREST)
    fig_b.quantize(colors=128).save(saida / "biomas.png", optimize=True)

    # água estreita: o que some quando se abre a máscara de água com um disco de 14 blocos
    raio = 14
    miolo = ndimage.distance_transform_edt(eh_agua) > raio
    largo = ndimage.distance_transform_edt(~miolo) <= raio if miolo.any() else np.zeros_like(eh_agua)
    estreita = eh_agua & ~largo
    rio_ext, rios_500, rio_area = maior_extensao(estreita, 500)
    elevada = eh_agua & (m.sup > mar)
    bio_nomes = m.biomas
    eh_rio_bioma = np.array(["river" in b for b in bio_nomes])[m.bioma] & feito
    rio_b_ext, rios_b_500, _ = maior_extensao(eh_rio_bioma, 500)

    # relevo do chão sem copa: plano quando a diferença numa janela de 9 blocos é de até 3
    solo = np.where(terra, m.solo, 0).astype(np.float32)
    solo = ndimage.median_filter(solo, size=3)
    relevo = ndimage.maximum_filter(solo, size=9) - ndimage.minimum_filter(solo, size=9)
    plano = terra & (relevo <= 3)
    eh_campo = np.array([any(k in b.split(":", 1)[-1] for k in CAMPO) for b in bio_nomes])[m.bioma] & terra
    campo_plano = ndimage.binary_opening(eh_campo & plano, iterations=2)
    campo_ext, campos_1500, campo_area = maior_extensao(campo_plano, 1500)
    plano_ext, _, plano_area = maior_extensao(ndimage.binary_opening(plano, iterations=2), 1500)

    n_terra = max(int(terra.sum()), 1)
    cont = np.bincount(m.bioma[feito], minlength=len(bio_nomes))
    top = sorted(((int(c), bio_nomes[i]) for i, c in enumerate(cont) if c), reverse=True)[:12]
    alt_terra = m.sup[terra] if terra.any() else np.array([mar])
    r = {
        "titulo": titulo, "area_blocos": area, "chunks": m.chunks, "lado_x": m.w, "lado_z": m.h,
        "centro": [m.x0 + m.w // 2, m.z0 + m.h // 2], "min_y": m.min_y, "altura_do_mundo": m.altura, "nivel_do_mar": mar,
        "agua_pct": round(100 * eh_agua.sum() / area, 1),
        "agua_estreita_pct": round(100 * estreita.sum() / area, 2),
        "agua_acima_do_mar_pct": round(100 * elevada.sum() / area, 2),
        "maior_agua_estreita_blocos": rio_ext, "aguas_estreitas_acima_de_500": rios_500,
        "bioma_de_rio_pct": round(100 * eh_rio_bioma.sum() / area, 2),
        "maior_bioma_de_rio_blocos": rio_b_ext, "biomas_de_rio_acima_de_500": rios_b_500,
        "terra_plana_pct": round(100 * plano.sum() / n_terra, 1),
        "maior_area_plana_blocos": plano_ext, "maior_area_plana_m2": plano_area,
        "campo_pct_da_terra": round(100 * eh_campo.sum() / n_terra, 1),
        "maior_campo_plano_blocos": campo_ext, "maior_campo_plano_m2": campo_area, "campos_acima_de_1500": campos_1500,
        "altura_min": int(alt_terra.min()), "altura_media": round(float(alt_terra.mean()), 1),
        "altura_max": int(alt_terra.max()),
        "altura_p95": int(np.percentile(alt_terra, 95)),
        "biomas": [{"bioma": b, "pct": round(100 * c / area, 1), "cor": "#%02x%02x%02x" % cor_do_bioma(b)} for c, b in top],
        "blocos_sem_cor": dict(sorted(desconhecidos.items(), key=lambda kv: -kv[1])[:15]),
    }
    (saida / "metricas.json").write_text(json.dumps(r, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    l = [f"# {titulo}", "",
         f"- Área lida: {m.w} por {m.h} blocos, {m.chunks} chunks completos, centro em {r['centro'][0]}, {r['centro'][1]}",
         f"- Altura do mundo: de {m.min_y} a {m.min_y + m.altura - 1}. Nível do mar usado: {mar}", "",
         "| Medida | Valor |", "| --- | --- |",
         f"| Água | {r['agua_pct']}% da área |",
         f"| Água estreita (rio, canal, lago pequeno) | {r['agua_estreita_pct']}% |",
         f"| Maior trecho contínuo de água estreita | {rio_ext} blocos |",
         f"| Trechos de água estreita com mais de 500 blocos | {rios_500} |",
         f"| Água acima do nível do mar | {r['agua_acima_do_mar_pct']}% |",
         f"| Bioma de rio | {r['bioma_de_rio_pct']}%, maior trecho {rio_b_ext} blocos |",
         f"| Terra plana | {r['terra_plana_pct']}% da terra |",
         f"| Maior área plana contínua | {plano_ext} blocos de ponta a ponta |",
         f"| Bioma de campo | {r['campo_pct_da_terra']}% da terra |",
         f"| Maior campo plano contínuo | {campo_ext} blocos de ponta a ponta |",
         f"| Altura da terra | mínima {r['altura_min']}, média {r['altura_media']}, 95% abaixo de {r['altura_p95']}, máxima {r['altura_max']} |",
         "", "## Biomas mais comuns", "", "| Bioma | Parte da área | Cor no mapa de biomas |", "| --- | --- | --- |"]
    l += [f"| `{b['bioma']}` | {b['pct']}% | `{b['cor']}` |" for b in r["biomas"]]
    if desconhecidos:
        l += ["", "## Blocos sem cor definida", "", ", ".join(f"`{k}` ({v})" for k, v in r["blocos_sem_cor"].items())]
    l += ["", "![mapa](mapa.jpg)", "", "![biomas](biomas.png)"]
    (saida / "metricas.md").write_text("\n".join(l) + "\n", encoding="utf-8")
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("region")
    ap.add_argument("saida")
    ap.add_argument("--centro", nargs=2, type=int)
    ap.add_argument("--raio", type=int)
    ap.add_argument("--mar", type=int, default=62)
    ap.add_argument("--titulo", default="Mapa")
    a = ap.parse_args()
    pasta = pathlib.Path(a.region)
    if a.centro and a.raio:
        x0, z0 = a.centro[0] - a.raio, a.centro[1] - a.raio
        x1, z1 = a.centro[0] + a.raio, a.centro[1] + a.raio
    else:
        lim = limites_gerados(pasta)
        if lim is None:
            raise SystemExit("nenhum arquivo de região")
        x0, z0, x1, z1 = lim
    m = carregar(pasta, x0, z0, x1, z1)
    r = analisar(m, a.mar, pathlib.Path(a.saida), a.titulo)
    print(json.dumps({k: v for k, v in r.items() if k not in ("biomas", "blocos_sem_cor")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
