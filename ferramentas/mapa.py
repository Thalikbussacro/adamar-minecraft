#!/usr/bin/env python3
"""Lê o mundo dos arquivos de região, desenha-o visto de cima e mede o terreno pela régua de mundo.

Uso:
  mapa.py ler <pasta region> <mundo.npz> [--centro X Z --raio R]
  mapa.py analisar <mundo.npz> <pasta de saída> [--mar Y] [--titulo T]
  mapa.py <pasta region> <pasta de saída> [--centro X Z --raio R] [--mar Y] [--titulo T]

A etapa "ler" grava um resumo compacto do mundo (alturas, bloco do topo, bioma e estruturas).
A etapa "analisar" trabalha só sobre esse resumo, então pode ser repetida sem gerar o mundo de novo.

Saídas da análise, na pasta indicada:
  mapa.jpg       o mundo visto de cima: cor do bloco do topo, sombra de relevo e profundidade da água
  analise.jpg    o mesmo mapa apagado, com o que foi medido por cima: maior rio, melhor linha de campo, vilas
  biomas.png     um tom por bioma
  metricas.json  números da régua de mundo
  metricas.md    os mesmos números, para leitura

Lê o formato Anvil do jogo (1.18 em diante) sem abrir o jogo. Só usa numpy, scipy e Pillow.
"""
import argparse
import colorsys
import gzip
import hashlib
import json
import math
import pathlib
import struct
import zlib

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

VAZIO = -9999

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
    "powder_snow": (248, 253, 253), "ice": (160, 194, 252), "packed_ice": (141, 180, 250), "blue_ice": (116, 167, 253),
    "frosted_ice": (160, 194, 252),
    "water": (58, 98, 190), "bubble_column": (58, 98, 190), "lava": (207, 92, 15), "magma_block": (142, 63, 31),
    "obsidian": (15, 10, 24), "basalt": (73, 72, 77), "smooth_basalt": (72, 72, 78), "blackstone": (42, 36, 41),
    "terracotta": (152, 94, 67), "lily_pad": (32, 128, 48), "seagrass": (58, 98, 190), "kelp": (58, 98, 190),
    "tall_seagrass": (58, 98, 190), "kelp_plant": (58, 98, 190),
    "sugar_cane": (148, 192, 101), "cactus": (85, 127, 43), "bamboo": (93, 144, 19), "dead_bush": (107, 78, 40),
    "pumpkin": (198, 118, 24), "melon": (111, 145, 30), "hay_block": (166, 139, 12), "mangrove_roots": (74, 59, 38),
    "muddy_mangrove_roots": (68, 58, 48), "vine": (68, 120, 38), "bedrock": (85, 85, 85), "air": (0, 0, 0),
    "pointed_dripstone": (134, 107, 92), "amethyst_block": (133, 97, 191), "sculk": (12, 29, 36),
    "small_dripleaf": (96, 140, 60), "big_dripleaf": (96, 140, 60), "netherrack": (97, 38, 38),
    "torch": (255, 216, 0), "wall_torch": (255, 216, 0), "chest": (162, 130, 78), "bell": (253, 235, 110),
    "glow_lichen": (112, 130, 121), "cobweb": (228, 233, 234), "campfire": (110, 88, 54), "lantern": (106, 91, 83),
    "composter": (112, 70, 31), "barrel": (134, 100, 58), "crafting_table": (119, 73, 42),
}
COR_FOLHA = {"oak": (58, 110, 32), "birch": (92, 130, 62), "spruce": (46, 84, 52), "jungle": (48, 126, 24),
             "acacia": (92, 124, 36), "dark_oak": (38, 84, 22), "mangrove": (54, 112, 30), "cherry": (229, 173, 194),
             "azalea": (84, 120, 44), "flowering_azalea": (110, 118, 80), "pale_oak": (116, 128, 112)}
# bloco mais alto sem contar folhas: estes nomes significam coluna de água
AGUA = {"water", "bubble_column", "seagrass", "tall_seagrass", "kelp", "kelp_plant", "ice", "frosted_ice"}
GELO = {"ice", "frosted_ice"}
CAMPO = ("plains", "meadow", "savanna", "steppe", "prairie", "grassland", "field", "shrubland", "pasture", "downs")
MAR = ("ocean", "deep_sea", "open_sea")
# blocos pintados com o tom de grama do bioma
GRAMA = {"grass_block", "short_grass", "tall_grass", "fern", "large_fern"}

# tom de grama por bioma do jogo original, já escurecido pela textura
GRAMA_BIOMA = {
    "plains": "91bd59", "sunflower_plains": "91bd59", "beach": "91bd59", "river": "8eb971", "forest": "79c05a",
    "flower_forest": "79c05a", "birch_forest": "88bb67", "old_growth_birch_forest": "88bb67", "dark_forest": "507a32",
    "taiga": "86b783", "old_growth_pine_taiga": "86b87f", "old_growth_spruce_taiga": "86b87f",
    "snowy_taiga": "80b497", "snowy_plains": "80b497", "ice_spikes": "80b497", "frozen_river": "80b497",
    "snowy_beach": "83b593", "grove": "80b497", "snowy_slopes": "80b497", "frozen_peaks": "80b497",
    "jagged_peaks": "80b497", "stony_peaks": "9abe4b", "savanna": "bfb755", "savanna_plateau": "bfb755",
    "windswept_savanna": "bfb755", "desert": "bfb755", "badlands": "90814d", "eroded_badlands": "90814d",
    "wooded_badlands": "90814d", "jungle": "59c93c", "sparse_jungle": "64c73f", "bamboo_jungle": "59c93c",
    "swamp": "6a7039", "mangrove_swamp": "6a7039", "meadow": "83bb6d", "cherry_grove": "b6db61",
    "windswept_hills": "8ab689", "windswept_gravelly_hills": "8ab689", "windswept_forest": "8ab689",
    "stony_shore": "8ab689", "mushroom_fields": "55c93f", "pale_garden": "778272",
}
GRAMA_PALAVRA = (("savanna", "bfb755"), ("steppe", "b5b35c"), ("prairie", "a9b95a"), ("desert", "bfb755"),
                 ("badlands", "90814d"), ("mesa", "90814d"), ("snow", "80b497"), ("frozen", "80b497"),
                 ("ice", "80b497"), ("tundra", "86a98a"), ("taiga", "86b783"), ("jungle", "59c93c"),
                 ("swamp", "6a7039"), ("marsh", "6a7039"), ("dark", "507a32"), ("birch", "88bb67"),
                 ("forest", "79c05a"), ("meadow", "83bb6d"), ("hills", "8ab689"), ("mountain", "8ab689"))


def _hex(h, k=0.78):
    return tuple(int(int(h[i:i + 2], 16) * k) for i in (0, 2, 4))


def grama_do_bioma(nome):
    n = nome.split(":", 1)[-1]
    if n in GRAMA_BIOMA:
        return _hex(GRAMA_BIOMA[n])
    for palavra, cor in GRAMA_PALAVRA:
        if palavra in n:
            return _hex(cor)
    return _hex("91bd59")


def cor_do_bloco(nome):
    n = nome.split(":", 1)[-1]
    if n in COR_BLOCO:
        return COR_BLOCO[n]
    if n.endswith("_leaves"):
        return COR_FOLHA.get(n[:-7], (60, 110, 40))
    if n.endswith(("_log", "_wood", "_stem", "_hyphae")):
        return (104, 83, 50)
    if n.endswith("_planks") or n.endswith(("_stairs", "_slab", "_fence", "_fence_gate", "_door", "_trapdoor",
                                            "_button", "_pressure_plate", "_sign")):
        return (162, 130, 78)
    if n.endswith("terracotta"):
        return (160, 100, 70)
    if n.endswith("concrete") or n.endswith("concrete_powder"):
        return (140, 140, 140)
    if n.endswith(("_wool", "_carpet", "_banner", "_bed")):
        return (200, 200, 200)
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
    if "water" in n:
        return (58, 98, 190)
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


# nomes das estruturas do jogo original, para a legenda. O que não estiver aqui sai com o identificador.
ESTRUTURA = (
    ("village", "vila", True), ("pillager_outpost", "posto de saqueadores", True),
    ("desert_pyramid", "pirâmide do deserto", True), ("jungle_pyramid", "templo da selva", True),
    ("swamp_hut", "cabana do pântano", True), ("igloo", "iglu", True), ("mansion", "mansão da floresta", True),
    ("ruined_portal", "portal em ruínas", True), ("shipwreck", "naufrágio", True),
    ("ocean_ruin", "ruína submersa", True), ("monument", "monumento oceânico", True),
    ("trail_ruins", "ruínas de trilha", True), ("mineshaft", "mina abandonada", False),
    ("trial_chambers", "câmaras de desafio", False), ("stronghold", "fortaleza subterrânea", False),
    ("ancient_city", "cidade ancestral", False), ("buried_treasure", "tesouro enterrado", False),
)


def nome_da_estrutura(ident):
    n = ident.split(":", 1)[-1]
    if ident.startswith("minecraft:"):
        for chave, nome, na_superficie in ESTRUTURA:
            if n.startswith(chave):
                return nome, na_superficie
    return ident, True


# ---------------------------------------------------------------- leitura do mundo


class Mundo:
    """Camadas do mundo visto de cima, uma célula por bloco."""

    def __init__(self, x0, z0, x1, z1):
        self.x0, self.z0 = x0, z0
        self.w, self.h = x1 - x0, z1 - z0
        self.sup = np.full((self.h, self.w), VAZIO, np.int16)    # y do bloco do topo, com folha e planta
        self.chao = np.full((self.h, self.w), VAZIO, np.int16)   # y do topo sólido, sem água
        self.solo = np.full((self.h, self.w), VAZIO, np.int16)   # y do topo sem folha, com água
        self.bloco = np.zeros((self.h, self.w), np.uint16)       # bloco do topo
        self.base = np.zeros((self.h, self.w), np.uint16)        # bloco do topo sem folha
        self.bioma = np.zeros((self.h, self.w), np.uint16)
        self.blocos = ["?"]
        self.biomas = ["?"]
        self.ib = {"?": 0}
        self.ibi = {"?": 0}
        self.chunks = 0
        self.min_y = None
        self.altura = None
        self.estruturas = {}

    def _id(self, tabela, lista, nome):
        i = tabela.get(nome)
        if i is None:
            i = len(lista)
            tabela[nome] = i
            lista.append(nome)
        return i

    def _blocos_em(self, secoes, ys, col):
        """Identificador do bloco em cada coluna do chunk, na altura dada."""
        ids = np.zeros(256, np.int32)
        sec_de = ys >> 4
        for sy in np.unique(sec_de):
            s = secoes.get(int(sy))
            if s is None:
                continue
            sel = sec_de == sy
            bs = s["block_states"]
            pal = [self._id(self.ib, self.blocos, p.get("Name", "?")) for p in bs.get("palette", [])]
            if len(pal) == 1 or "data" not in bs:
                ids[sel] = pal[0] if pal else 0
            else:
                bits = max(4, math.ceil(math.log2(len(pal))))
                i = ((ys[sel] & 15) << 8) | col[sel]
                ids[sel] = np.asarray(pal, np.int32)[np.minimum(escolher(bs["data"], bits, i), len(pal) - 1)]
        return ids

    def _biomas_em(self, secoes, ys, col):
        bio = np.zeros(256, np.int32)
        sec_de = ys >> 4
        for sy in np.unique(sec_de):
            s = secoes.get(int(sy))
            if s is None:
                continue
            bm = s.get("biomes")
            if not bm:
                continue
            sel = sec_de == sy
            palb = [self._id(self.ibi, self.biomas, p) for p in bm.get("palette", [])]
            if len(palb) == 1 or "data" not in bm:
                bio[sel] = palb[0] if palb else 0
            else:
                bits = max(1, math.ceil(math.log2(len(palb))))
                cs = col[sel]
                i = (((ys[sel] & 15) >> 2) << 4) | (((cs >> 4) >> 2) << 2) | ((cs & 15) >> 2)
                bio[sel] = np.asarray(palb, np.int32)[np.minimum(escolher(bm["data"], bits, i), len(palb) - 1)]
        return bio

    def _estruturas(self, c):
        inicios = (c.get("structures") or {}).get("starts") or {}
        for s in inicios.values():
            ident = s.get("id")
            if not ident or ident == "INVALID":
                continue
            chave = (ident, s.get("ChunkX"), s.get("ChunkZ"))
            if chave in self.estruturas:
                continue
            eh_vila = "village" in ident
            caixa = None
            pecas = []
            filhos = s.get("Children") or []
            for p in filhos:
                bb = p.get("BB")
                if bb is None or len(bb) != 6:
                    continue
                bb = [int(v) for v in bb]
                if caixa is None:
                    caixa = list(bb)
                else:
                    caixa = [min(caixa[0], bb[0]), min(caixa[1], bb[1]), min(caixa[2], bb[2]),
                             max(caixa[3], bb[3]), max(caixa[4], bb[4]), max(caixa[5], bb[5])]
                if eh_vila:
                    pe = p.get("pool_element") or {}
                    loc = pe.get("location")
                    if not isinstance(loc, str):
                        loc = ""
                    pecas.append(bb + [int(p.get("ground_level_delta", 0)), loc[-70:], str(pe.get("projection", ""))])
            if caixa is None:
                continue
            self.estruturas[chave] = {"id": ident, "caixa": caixa, "pecas_n": len(filhos), "pecas": pecas}

    def somar(self, c):
        self._estruturas(c)
        if c.get("Status") not in ("minecraft:full", "full"):
            return
        cx, cz = c.get("xPos"), c.get("zPos")
        bx, bz = cx * 16 - self.x0, cz * 16 - self.z0
        if bx + 16 <= 0 or bz + 16 <= 0 or bx >= self.w or bz >= self.h:
            return
        secoes = {s["Y"]: s for s in c.get("sections", []) if "block_states" in s}
        if not secoes:
            return
        altura = 16 * len(secoes)
        min_y = min(secoes) * 16
        if self.min_y is None:
            self.min_y, self.altura = min_y, altura
        bits_h = max(1, math.ceil(math.log2(altura + 1)))
        hm = c.get("Heightmaps", {})
        ws = hm.get("WORLD_SURFACE")
        if ws is None:
            return
        topo = desempacotar(ws, bits_h, 256) + min_y - 1
        of = hm.get("OCEAN_FLOOR")
        chao = desempacotar(of, bits_h, 256) + min_y - 1 if of is not None else topo
        nl = hm.get("MOTION_BLOCKING_NO_LEAVES")
        solo = desempacotar(nl, bits_h, 256) + min_y - 1 if nl is not None else chao
        col = np.arange(256)
        ids = self._blocos_em(secoes, topo, col)
        ids_base = self._blocos_em(secoes, solo, col)
        bio = self._biomas_em(secoes, topo, col)
        xa, za = max(bx, 0), max(bz, 0)
        xb, zb = min(bx + 16, self.w), min(bz + 16, self.h)
        fx, fz = xa - bx, za - bz

        def rec(v):
            return v.reshape(16, 16)[fz:fz + (zb - za), fx:fx + (xb - xa)]
        self.sup[za:zb, xa:xb] = rec(topo)
        self.chao[za:zb, xa:xb] = rec(chao)
        self.solo[za:zb, xa:xb] = rec(solo)
        self.bloco[za:zb, xa:xb] = rec(ids)
        self.base[za:zb, xa:xb] = rec(ids_base)
        self.bioma[za:zb, xa:xb] = rec(bio)
        self.chunks += 1

    def gravar(self, caminho):
        meta = {"x0": self.x0, "z0": self.z0, "min_y": self.min_y, "altura": self.altura, "chunks": self.chunks,
                "blocos": self.blocos, "biomas": self.biomas, "estruturas": list(self.estruturas.values())}
        np.savez_compressed(caminho, sup=self.sup, chao=self.chao, solo=self.solo, bloco=self.bloco, base=self.base,
                            bioma=self.bioma, meta=np.frombuffer(json.dumps(meta).encode("utf-8"), np.uint8))

    @classmethod
    def abrir(cls, caminho):
        d = np.load(caminho)
        meta = json.loads(bytes(d["meta"]).decode("utf-8"))
        h, w = d["sup"].shape
        m = cls(meta["x0"], meta["z0"], meta["x0"] + w, meta["z0"] + h)
        m.sup, m.chao, m.solo = d["sup"], d["chao"], d["solo"]
        m.bloco, m.base, m.bioma = d["bloco"], d["base"], d["bioma"]
        m.blocos, m.biomas = meta["blocos"], meta["biomas"]
        m.min_y, m.altura, m.chunks = meta["min_y"], meta["altura"], meta["chunks"]
        m.estruturas = {i: e for i, e in enumerate(meta["estruturas"])}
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


def carregar(pasta, centro=None, raio=None):
    if centro and raio:
        x0, z0, x1, z1 = centro[0] - raio, centro[1] - raio, centro[0] + raio, centro[1] + raio
    else:
        lim = limites_gerados(pasta)
        if lim is None:
            raise SystemExit("nenhum arquivo de região")
        x0, z0, x1, z1 = lim
    m = Mundo(x0, z0, x1, z1)
    # Um anel de regiões em volta entra só pelas estruturas que começam fora e alcançam a área.
    for rx in range((x0 >> 9) - 1, ((x1 - 1) >> 9) + 2):
        for rz in range((z0 >> 9) - 1, ((z1 - 1) >> 9) + 2):
            arq = pasta / f"r.{rx}.{rz}.mca"
            if arq.exists():
                for c in chunks_da_regiao(arq):
                    m.somar(c)
    if not (centro and raio):
        # sem área pedida: aparar para a caixa do que foi gerado
        feito = m.sup > VAZIO
        if feito.any():
            zs, xs = np.where(feito.any(axis=1))[0], np.where(feito.any(axis=0))[0]
            za, zb, xa, xb = zs[0], zs[-1] + 1, xs[0], xs[-1] + 1
            for nome in ("sup", "chao", "solo", "bloco", "base", "bioma"):
                setattr(m, nome, getattr(m, nome)[za:zb, xa:xb].copy())
            m.x0, m.z0, m.w, m.h = m.x0 + int(xa), m.z0 + int(za), int(xb - xa), int(zb - za)
    return m


# ---------------------------------------------------------------- medidas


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


def curso_que_desce(mascara, nivel):
    """Maior curso contínuo em que a água nunca sobe.

    mascara é uma mancha de água. nivel é a altura da lâmina de água em cada célula.
    Só se passa de uma célula para a vizinha quando a vizinha não é mais alta. Em água parada, vale ir
    para qualquer lado. A busca faz quatro varreduras de menor caminho: da célula mais alta para baixo,
    do fim dela para cima, da célula mais baixa para cima, e do começo achado para baixo. Fica o maior.
    Devolve (comprimento em blocos, linhas, colunas), da nascente para a foz.
    """
    n = int(mascara.sum())
    vazio = np.zeros(0, int)
    if n < 2:
        return 0.0, vazio, vazio
    idx = np.full(mascara.shape, -1, np.int32)
    idx[mascara] = np.arange(n, dtype=np.int32)
    h = nivel[mascara].astype(np.float32)
    ii, jj, ww = [], [], []

    def liga(a, b, peso):
        ok = (a >= 0) & (b >= 0)
        a, b = a[ok], b[ok]
        desce, sobe = h[b] <= h[a], h[a] <= h[b]
        for de, para in ((a[desce], b[desce]), (b[sobe], a[sobe])):
            ii.append(de)
            jj.append(para)
            ww.append(np.full(len(de), peso, np.float32))
    liga(idx[:, :-1], idx[:, 1:], 1.0)
    liga(idx[:-1, :], idx[1:, :], 1.0)
    liga(idx[:-1, :-1], idx[1:, 1:], 1.41421356)
    liga(idx[:-1, 1:], idx[1:, :-1], 1.41421356)
    descida = coo_matrix((np.concatenate(ww), (np.concatenate(ii), np.concatenate(jj))), shape=(n, n)).tocsr()
    subida = descida.T.tocsr()

    def varrer(grafo, origem):
        d, pred = dijkstra(grafo, directed=True, indices=origem, return_predecessors=True)
        d[~np.isfinite(d)] = -1
        return d, pred, int(np.argmax(d))

    def trilha(pred, de, ate):
        cam = [de]
        while cam[-1] != ate:
            q = int(pred[cam[-1]])
            if q < 0:
                break
            cam.append(q)
        return cam
    candidatos = []
    _, _, foz = varrer(descida, int(np.argmax(h)))
    d, pred, nascente = varrer(subida, foz)
    candidatos.append((float(d[nascente]), trilha(pred, nascente, foz)))
    baixo = int(np.argmin(h))
    d, pred, nascente2 = varrer(subida, baixo)
    candidatos.append((float(d[nascente2]), trilha(pred, nascente2, baixo)))
    melhor_nascente = candidatos[0][1][0] if candidatos[0][0] >= candidatos[1][0] else candidatos[1][1][0]
    d, pred, foz2 = varrer(descida, melhor_nascente)
    candidatos.append((float(d[foz2]), trilha(pred, foz2, melhor_nascente)[::-1]))
    comp, cam = max(candidatos, key=lambda c: c[0])
    ys, xs = np.nonzero(mascara)
    cam = np.asarray(cam)
    return comp, ys[cam], xs[cam]


def nota_de_calor(nome):
    """Nota de calor de um bioma do jogo, de 0 (gelo) a 4 (deserto). Mar, rio e praia ficam fora (-1)."""
    n = nome.split(":", 1)[-1]
    if "ocean" in n or "river" in n or "beach" in n or "shore" in n or n == "mushroom_fields":
        return -1
    if any(k in n for k in ("snowy", "frozen", "ice_", "jagged")):
        return 0
    if any(k in n for k in ("taiga", "grove", "windswept_hills", "windswept_forest", "windswept_gravelly", "stony_peaks")):
        return 1
    if any(k in n for k in ("desert", "badlands")):
        return 4
    if any(k in n for k in ("savanna", "jungle", "mangrove")):
        return 3
    return 2


def calor_por_faixa(m, feito, eixo, faixas=24):
    """Média da nota de calor dos biomas de terra em faixas ao longo de um eixo (0: norte a sul, 1: oeste a leste)."""
    notas = np.array([nota_de_calor(b) for b in m.biomas], np.int8)[m.bioma]
    vale = feito & (notas >= 0)
    n = m.h if eixo == 0 else m.w
    saida = []
    for f in range(faixas):
        a, b = f * n // faixas, (f + 1) * n // faixas
        v = vale[a:b] if eixo == 0 else vale[:, a:b]
        x = notas[a:b] if eixo == 0 else notas[:, a:b]
        saida.append(round(float(x[v].mean()), 2) if v.sum() >= 0.05 * v.size else None)
    return saida


def medir_emenda(nivel, bioma, feito):
    """Compara as bordas opostas da área com linhas vizinhas do meio.
    Num mundo que dá a volta, e medido inteiro, a borda norte continua na borda sul e a leste na oeste:
    a diferença na emenda fica parecida com a diferença entre linhas vizinhas. Num mundo aberto fica muito maior."""
    h, w = nivel.shape

    def par(a, b, fa, fb, ba, bb):
        v = fa & fb
        if v.sum() < 16:
            return None, None
        return (round(float(np.abs(a[v] - b[v]).mean()), 2), round(100 * float((ba[v] != bb[v]).mean()), 1))

    def meio(eixo):
        n = h if eixo == 0 else w
        alt, bio = [], []
        for r in range(n // 4, 3 * n // 4, max(1, n // 64)):
            if eixo == 0:
                q = par(nivel[r], nivel[r + 1], feito[r], feito[r + 1], bioma[r], bioma[r + 1])
            else:
                q = par(nivel[:, r], nivel[:, r + 1], feito[:, r], feito[:, r + 1], bioma[:, r], bioma[:, r + 1])
            if q[0] is not None:
                alt.append(q[0]); bio.append(q[1])
        return (round(float(np.mean(alt)), 2), round(float(np.mean(bio)), 1)) if alt else (None, None)

    ns = par(nivel[0], nivel[-1], feito[0], feito[-1], bioma[0], bioma[-1])
    lo = par(nivel[:, 0], nivel[:, -1], feito[:, 0], feito[:, -1], bioma[:, 0], bioma[:, -1])
    mns, mlo = meio(0), meio(1)
    return {"norte_sul": {"altura": ns[0], "bioma_troca_pct": ns[1], "vizinhas_altura": mns[0], "vizinhas_bioma_troca_pct": mns[1]},
            "leste_oeste": {"altura": lo[0], "bioma_troca_pct": lo[1], "vizinhas_altura": mlo[0], "vizinhas_bioma_troca_pct": mlo[1]}}


def medir_massas(nao_mar, feito, fechado, passo=4):
    """Massas de terra: manchas ligadas do que não é mar, contadas numa grade de `passo` blocos.
    Num mundo que dá a volta e foi medido inteiro, as bordas opostas contam como vizinhas.
    Massa grande é a que ocupa 1% da área ou mais. Abaixo disso é ilha."""
    g = (nao_mar & feito)[::passo, ::passo]
    rot, n = ndimage.label(g, structure=np.ones((3, 3), int))
    vazio = {"quantas": 0, "areas_pct": [], "ilhas": 0, "terra_pct": 0.0, "maior_sobre_menor": None, "fechado": bool(fechado)}
    if n == 0:
        return vazio
    pai = list(range(n + 1))

    def achar(a):
        while pai[a] != a:
            pai[a] = pai[pai[a]]
            a = pai[a]
        return a

    def unir(a, b):
        a, b = achar(a), achar(b)
        if a != b:
            pai[max(a, b)] = min(a, b)

    if fechado:
        for borda_a, borda_b in ((rot[0, :], rot[-1, :]), (rot[:, 0], rot[:, -1])):
            a, b = borda_a.tolist(), borda_b.tolist()
            k = len(a)
            for i in range(k):
                if not a[i]:
                    continue
                for j in (i - 1, i, i + 1):          # vizinho em frente e os dois na diagonal, dando a volta
                    v = b[j % k]
                    if v:
                        unir(a[i], v)
    areas = np.bincount(rot.ravel(), minlength=n + 1)
    soma = {}
    for r in range(1, n + 1):
        raiz = achar(r)
        soma[raiz] = soma.get(raiz, 0) + int(areas[r])
    total = g.size
    pct = sorted((100.0 * v / total for v in soma.values()), reverse=True)
    grandes = [round(v, 1) for v in pct if v >= 1.0]
    return {"quantas": len(grandes), "areas_pct": grandes,
            "ilhas": sum(1 for v in pct if 0.02 <= v < 1.0),
            "terra_pct": round(sum(pct), 1),
            "maior_sobre_menor": round(grandes[0] / grandes[-1], 1) if len(grandes) > 1 else None,
            "fechado": bool(fechado)}


def achar_mar(agua, solo, eh_mar_bioma, mar_y):
    """Mar: água em bioma de oceano, mais a água larga no nível do mar (acima de 96 blocos de largura)."""
    baixa = agua & (solo <= mar_y)
    miolo = ndimage.distance_transform_edt(baixa) > 48
    if not miolo.any():
        return agua & eh_mar_bioma
    larga = (ndimage.distance_transform_edt(~miolo) <= 48) & baixa
    return (agua & eh_mar_bioma) | larga


def medir_rios(m, agua, feito, eh_mar_bioma, eh_rio_bioma, mar_y, quantos=8):
    """Cursos de água doce: água fora do mar e longe dele. Devolve (água doce, mar, cursos do maior ao menor)."""
    mar = achar_mar(agua, m.solo, eh_mar_bioma, mar_y)
    perto = ndimage.distance_transform_edt(~mar) <= 24 if mar.any() else np.zeros_like(agua)
    doce = agua & ~perto
    # falha de até 2 blocos não interrompe o curso: ponte, arco de pedra, água que se toca pela quina
    emendada = ndimage.binary_closing(doce, structure=np.ones((3, 3), bool)) & ~perto & ~mar
    rot, n = ndimage.label(emendada, structure=np.ones((3, 3), bool))
    if n == 0:
        return doce, mar, []
    # altura da lâmina: a da própria água, e nas emendas a da água mais baixa ao lado
    lamina = np.where(agua, m.solo, 30000).astype(np.int16)
    lamina = np.where(agua, lamina, ndimage.minimum_filter(lamina, size=5))
    fatias = ndimage.find_objects(rot)
    ext = np.array([math.hypot(f[0].stop - f[0].start, f[1].stop - f[1].start) for f in fatias])
    largura = ndimage.distance_transform_edt(agua)
    h, w = agua.shape
    cursos = []
    for i in np.argsort(-ext)[:quantos]:
        if ext[i] < 64:
            break
        f = fatias[i]
        comp, ys, xs = curso_que_desce(rot[f] == i + 1, lamina[f])
        if comp < 64:
            continue
        ys, xs = ys + f[0].start, xs + f[1].start
        larg = []
        for k in range(0, len(ys), 8):
            y, x = int(ys[k]), int(xs[k])
            larg.append(float(largura[max(y - 24, 0):y + 25, max(x - 24, 0):x + 25].max()) * 2 - 1)

        def na_borda(y, x):
            if min(y, x, h - 1 - y, w - 1 - x) < 24:
                return True
            return not feito[max(y - 24, 0):y + 25, max(x - 24, 0):x + 25].all()
        cursos.append({
            "comprimento": int(round(comp)),
            "reta": int(round(math.hypot(float(ys[0] - ys[-1]), float(xs[0] - xs[-1])))),
            "desnivel": int(lamina[ys[0], xs[0]]) - int(lamina[ys[-1], xs[-1]]),
            "largura_mediana": int(round(float(np.median(larg)))) if larg else 0,
            "no_bioma_de_rio_pct": int(round(100 * float(eh_rio_bioma[ys, xs].mean()))),
            "continua_fora_da_area": bool(na_borda(int(ys[0]), int(xs[0])) or na_borda(int(ys[-1]), int(xs[-1]))),
            "de": [int(xs[0]) + m.x0, int(ys[0]) + m.z0], "ate": [int(xs[-1]) + m.x0, int(ys[-1]) + m.z0],
            "_ys": ys, "_xs": xs,
        })
    cursos.sort(key=lambda c: -c["comprimento"])
    return doce, mar, cursos


def melhor_linha(ok, comprimento=1500, passo=50, direcoes=16, grade=16):
    """Procura a reta com mais amostras dentro da máscara. Devolve (fração, (x0, z0, x1, z1)) em células."""
    h, w = ok.shape
    n = comprimento // passo + 1
    t = np.arange(n) * passo
    suave = ndimage.uniform_filter(ok.astype(np.float32), size=5) >= 0.6
    melhor = (0.0, None)
    for k in range(direcoes):
        ang = math.pi * k / direcoes
        ox = np.rint(t * math.cos(ang)).astype(int)
        oz = np.rint(t * math.sin(ang)).astype(int)
        xa, xb = -min(int(ox.min()), 0), w - 1 - max(int(ox.max()), 0)
        za, zb = -min(int(oz.min()), 0), h - 1 - max(int(oz.max()), 0)
        if xb < xa or zb < za:
            continue
        xs = np.arange(xa, xb + 1, grade)
        zs = np.arange(za, zb + 1, grade)
        soma = np.zeros((len(zs), len(xs)), np.int16)
        for i in range(n):
            soma += suave[np.ix_(zs + oz[i], xs + ox[i])]
        j = np.unravel_index(int(np.argmax(soma)), soma.shape)
        frac = float(soma[j]) / n
        if frac > melhor[0]:
            x0, z0 = int(xs[j[1]]), int(zs[j[0]])
            melhor = (frac, (x0, z0, x0 + int(ox[-1]), z0 + int(oz[-1])))
    return melhor


PAREDAO = (8, 4)      # desnível de 8 blocos ou mais em 4 blocos de caminhada
AGUA_LARGA = 128      # blocos seguidos de água: perto de um minuto nadando


def travessias(terreno, agua, feito, quantas=96, comprimento=2000, semente=7):
    """Caminhadas retas sorteadas. Conta paredões e travessias de água larga no caminho."""
    h, w = feito.shape
    comprimento = int(min(comprimento, (min(h, w) * 2) // 3))
    rng = np.random.default_rng(semente)
    t = np.arange(comprimento + 1)
    limite = max(1, round(comprimento / 260))      # um paredão por minuto de caminhada
    res = []
    tentativas = 0
    while len(res) < quantas and tentativas < quantas * 400:
        tentativas += 1
        x0, z0 = int(rng.integers(0, w)), int(rng.integers(0, h))
        ang = float(rng.uniform(0, 2 * math.pi))
        x1, z1 = x0 + comprimento * math.cos(ang), z0 + comprimento * math.sin(ang)
        if not (0 <= x1 <= w - 1 and 0 <= z1 <= h - 1) or agua[z0, x0]:
            continue
        xs = np.rint(x0 + t * math.cos(ang)).astype(int)
        zs = np.rint(z0 + t * math.sin(ang)).astype(int)
        if not feito[zs, xs].all():
            continue
        alt, ag = terreno[zs, xs], agua[zs, xs]
        passo = PAREDAO[1]
        degrau = (np.abs(alt[passo:] - alt[:-passo]) >= PAREDAO[0]) & ~ag[passo:] & ~ag[:-passo]
        pos = np.nonzero(degrau)[0]
        paredoes = 0 if len(pos) == 0 else 1 + int((np.diff(pos) > 12).sum())
        maior_agua, corrida = 0, 0
        for v in ag:
            corrida = corrida + 1 if v else 0
            if corrida > maior_agua:
                maior_agua = corrida
        res.append((paredoes, maior_agua, paredoes <= limite and maior_agua < AGUA_LARGA))
    if not res:
        return {"quantas": 0, "comprimento": comprimento}
    par = np.array([r[0] for r in res], float)
    return {
        "quantas": len(res), "comprimento": comprimento,
        "ok_pct": int(round(100 * np.mean([r[2] for r in res]))),
        "paredoes_mediana_por_1000": round(float(np.median(par)) * 1000 / comprimento, 1),
        "com_muito_paredao_pct": int(round(100 * np.mean(par > limite))),
        "com_agua_larga_pct": int(round(100 * np.mean([r[1] >= AGUA_LARGA for r in res]))),
    }


FORA_DA_CONTA = ("/villagers/", "/animals/", "/decor/", "/trees/", "iron_golem", "/terminators/", "/streets/")


def medir_estruturas(m, nivel, agua, feito):
    """Conta as estruturas da área e confere o encaixe das casas de vila no terreno."""
    contagem, marcas = {}, []
    casas, fora, molhadas, desvios, vilas = 0, 0, 0, [], 0
    for e in m.estruturas.values():
        x1, y1, z1, x2, y2, z2 = e["caixa"]
        cx, cz = (x1 + x2) // 2 - m.x0, (z1 + z2) // 2 - m.z0
        if not (0 <= cx < m.w and 0 <= cz < m.h) or not feito[cz, cx]:
            continue
        nome, na_superficie = nome_da_estrutura(e["id"])
        contagem[nome] = contagem.get(nome, 0) + 1
        if na_superficie:
            marcas.append((nome, cx, cz))
        if not e["pecas"]:
            continue
        vilas += 1
        for px1, py1, pz1, px2, py2, pz2, delta, local, proj in e["pecas"]:
            if not proj.endswith("rigid") or (px2 - px1 + 1) * (pz2 - pz1 + 1) < 25:
                continue
            if any(k in local for k in FORA_DA_CONTA):
                continue
            ax, az, bx, bz = px1 - m.x0, pz1 - m.z0, px2 - m.x0 + 1, pz2 - m.z0 + 1
            if ax < 4 or az < 4 or bx > m.w - 4 or bz > m.h - 4:
                continue
            anel = np.ones((bz - az + 6, bx - ax + 6), bool)
            anel[3:-3, 3:-3] = False
            janela = (slice(az - 3, bz + 3), slice(ax - 3, bx + 3))
            if not feito[janela].all():
                continue
            desvio = (py1 + delta) - float(np.median(nivel[janela][anel]))
            casas += 1
            desvios.append(desvio)
            if abs(desvio - 1) > 3:
                fora += 1
            if float(agua[az:bz, ax:bx].mean()) > 0.25:
                molhadas += 1
    r = {"contagem": dict(sorted(contagem.items(), key=lambda kv: (-kv[1], kv[0]))), "vilas": vilas, "casas": casas}
    if casas:
        r.update(casas_fora_do_chao_pct=int(round(100 * fora / casas)),
                 casas_sobre_agua_pct=int(round(100 * molhadas / casas)),
                 desvio_mediano=round(float(np.median(desvios)), 1),
                 desvio_p90=round(float(np.percentile(np.abs(np.array(desvios) - 1), 90)), 1))
    return r, marcas


# ---------------------------------------------------------------- desenho


def fonte(tamanho):
    try:
        return ImageFont.load_default(size=tamanho)
    except TypeError:
        return ImageFont.load_default()


def escala(figura, k, m):
    """Barra de escala e norte no canto inferior esquerdo. k é pixels por bloco."""
    d = ImageDraw.Draw(figura)
    blocos = 500 if m.w >= 2000 else 250 if m.w >= 1000 else 100
    px = int(blocos * k)
    x, y = 16, figura.height - 22
    d.rectangle([x - 6, y - 24, x + px + 6, y + 12], fill=(20, 20, 24))
    d.rectangle([x, y, x + px, y + 5], fill=(255, 255, 255))
    d.text((x, y - 20), f"{blocos} blocos. Norte para cima", fill=(255, 255, 255), font=fonte(14))


def analisar(m, mar, saida, titulo, fechado=False):
    saida.mkdir(parents=True, exist_ok=True)
    feito = m.sup > VAZIO
    area = int(feito.sum())
    if area == 0:
        (saida / "metricas.md").write_text("# Mapa\n\n- Nenhum chunk completo na área pedida.\n", encoding="utf-8")
        (saida / "metricas.json").write_text(json.dumps({"area_blocos": 0}), encoding="utf-8")
        return {"area_blocos": 0}
    curto = [b.split(":", 1)[-1] for b in m.blocos]
    tab_agua = np.array([(n in AGUA) or ("water" in n) for n in curto])
    tab_gelo = np.array([n in GELO for n in curto])
    agua = tab_agua[m.base] & feito
    gelo = tab_gelo[m.base] & feito
    terra = feito & ~agua
    sup, chao, solo = m.sup.astype(np.float32), m.chao.astype(np.float32), m.solo.astype(np.float32)
    referencia = float(np.median(solo[feito]))
    bruto = np.where(feito, np.minimum(chao, solo), referencia)
    # chão firme: a abertura tira o que é mais estreito que 5 blocos (tronco, poste, galho caído)
    terreno = ndimage.grey_opening(ndimage.median_filter(bruto, size=3), size=(5, 5))
    nivel = np.where(agua, solo, terreno)                   # onde se anda ou se navega
    nivel = np.where(feito, nivel, referencia)
    prof = np.where(agua, np.clip(solo - chao, 1, 64), 0)

    bio_curto = [b.split(":", 1)[-1] for b in m.biomas]
    eh_mar_bioma = np.array([any(k in b for k in MAR) for b in bio_curto])[m.bioma] & feito
    eh_rio_bioma = np.array(["river" in b for b in bio_curto])[m.bioma] & feito
    eh_campo = np.array([any(k in b for k in CAMPO) for b in bio_curto])[m.bioma] & terra

    # ---- mapa
    paleta = np.zeros((len(m.blocos), 3), np.float32)
    desconhecidos = {}
    cont_topo = np.bincount(m.bloco[feito], minlength=len(m.blocos))
    for i, nome in enumerate(m.blocos):
        c = cor_do_bloco(nome)
        if c is None:
            c = (120, 120, 110)
            if nome != "?" and cont_topo[i]:
                desconhecidos[nome] = int(cont_topo[i])
        paleta[i] = c
    img = paleta[m.bloco]
    tab_grama = np.array([n in GRAMA for n in curto])
    com_grama = tab_grama[m.bloco]
    tons = np.array([grama_do_bioma(b) for b in m.biomas], np.float32)
    img[com_grama] = tons[m.bioma][com_grama]
    visivel = agua & ~gelo & ((m.sup - m.solo) <= 1)
    f = np.clip(prof / 24.0, 0, 1)[..., None]
    agua_cor = np.array([70, 116, 206], np.float32) * (1 - f) + np.array([22, 40, 110], np.float32) * f
    img = np.where(visivel[..., None], agua_cor, img)
    dz = np.zeros_like(nivel)
    dz[1:, 1:] = (nivel[1:, 1:] - nivel[:-1, 1:]) + (nivel[1:, 1:] - nivel[1:, :-1])
    sombra = np.where(agua, 1.0, np.clip(1.0 + dz * 0.07, 0.72, 1.22))
    tom = np.where(agua, 1.0, np.clip(0.9 + (nivel - mar) / 600.0, 0.85, 1.15))
    img = np.clip(img * sombra[..., None] * tom[..., None], 0, 255)
    img[~feito] = (24, 24, 28)
    figura = Image.fromarray(img.astype(np.uint8))
    k = min(1.0, 2048 / max(figura.size))
    if k < 1:
        figura = figura.resize((max(1, int(figura.width * k)), max(1, int(figura.height * k))), Image.LANCZOS)
    ka = min(1.0, 1280 / max(img.shape[0], img.shape[1]))
    limpa = figura if ka >= k else figura.resize((max(1, int(img.shape[1] * ka)), max(1, int(img.shape[0] * ka))),
                                                 Image.LANCZOS)
    limpa = limpa.copy()
    ka = limpa.width / img.shape[1]
    escala(figura, k, m)
    figura.save(saida / "mapa.jpg", quality=86)

    pal_b = np.array([cor_do_bioma(b) for b in m.biomas], np.uint8)
    img_b = pal_b[m.bioma]
    img_b[~feito] = (24, 24, 28)
    fig_b = Image.fromarray(img_b)
    if max(fig_b.size) > 1024:
        kb = 1024 / max(fig_b.size)
        fig_b = fig_b.resize((max(1, int(fig_b.width * kb)), max(1, int(fig_b.height * kb))), Image.NEAREST)
    fig_b.quantize(colors=128).save(saida / "biomas.png", optimize=True)

    # ---- água e rios
    doce, mar_mask, cursos = medir_rios(m, agua, feito, eh_mar_bioma, eh_rio_bioma, mar)
    elevada = agua & (m.solo > mar)
    rio_b_ext, rios_b_500, _ = maior_extensao(eh_rio_bioma, 500)
    rio = cursos[0] if cursos else None

    # ---- relevo, campo e travessia
    relevo = ndimage.maximum_filter(terreno, size=9) - ndimage.minimum_filter(terreno, size=9)
    plano = terra & (relevo <= 3)
    campo_plano = ndimage.binary_opening(eh_campo & plano, iterations=2)
    campo_ext, campos_1500, campo_area = maior_extensao(campo_plano, 1500)
    plano_ext, _, plano_area = maior_extensao(ndimage.binary_opening(plano, iterations=2), 1500)
    comp_linha = int(min(1500, ((min(m.w, m.h) - 40) // 50) * 50))
    frac_linha, linha = melhor_linha(eh_campo & plano, comprimento=comp_linha) if comp_linha >= 500 else (0.0, None)
    trav = travessias(terreno, agua, feito)
    estr, marcas = medir_estruturas(m, nivel, agua, feito)

    # ---- imagem da análise
    base_cinza = np.asarray(limpa.convert("L").convert("RGB"), np.float32) * 0.5 + 38

    def reduzir(mascara):
        fig = Image.fromarray(mascara.astype(np.uint8) * 255)
        return np.asarray(fig.resize(limpa.size, Image.BILINEAR), np.float32)[..., None] / 255.0
    for mascara, cor, forca in ((campo_plano, (196, 214, 92), 0.55), (mar_mask, (30, 52, 120), 0.85),
                                (agua & ~mar_mask, (74, 144, 255), 0.9)):
        a = reduzir(mascara) * forca
        base_cinza = base_cinza * (1 - a) + np.array(cor, np.float32) * a
    fig_a = Image.fromarray(np.clip(base_cinza, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(fig_a)
    for i, c in reversed(list(enumerate(cursos[:5]))):
        pts = [(float(x) * ka, float(y) * ka) for y, x in zip(c["_ys"][::4], c["_xs"][::4])]
        if len(pts) > 1:
            d.line(pts, fill=(255, 48, 48) if i == 0 else (255, 160, 40), width=4 if i == 0 else 2)
    if linha:
        x0, z0, x1, z1 = linha
        d.line([(x0 * ka, z0 * ka), (x1 * ka, z1 * ka)], fill=(255, 240, 60), width=3)
        for x, z in ((x0, z0), (x1, z1)):
            d.ellipse([x * ka - 5, z * ka - 5, x * ka + 5, z * ka + 5], fill=(255, 240, 60), outline=(0, 0, 0))
    fnt = fonte(15)
    for nome, cx, cz in marcas:
        x, y = cx * ka, cz * ka
        if nome == "vila":
            d.rectangle([x - 9, y - 9, x + 9, y + 9], fill=(255, 255, 255), outline=(0, 0, 0), width=2)
            d.text((x - 5, y - 9), "V", fill=(0, 0, 0), font=fnt)
        else:
            d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(240, 120, 220), outline=(0, 0, 0))
    escala(fig_a, ka, m)
    fig_a.save(saida / "analise.jpg", quality=84)

    # ---- números
    n_terra = max(int(terra.sum()), 1)
    cont = np.bincount(m.bioma[feito], minlength=len(m.biomas))
    top = sorted(((int(c), m.biomas[i]) for i, c in enumerate(cont) if c), reverse=True)[:12]
    alt_terra = terreno[terra] if terra.any() else np.array([mar], np.float32)
    cont_base = np.bincount(m.base[agua], minlength=len(m.blocos))
    como_agua = {m.blocos[i]: int(c) for i, c in enumerate(cont_base) if c}
    para_fora = [{kk: v for kk, v in c.items() if not kk.startswith("_")} for c in cursos]
    metas = {
        "rio_longo": bool(rio and rio["comprimento"] >= 3000),
        "campo_longo": bool(comp_linha >= 1500 and frac_linha >= 0.8),
        "travessia": bool(trav.get("quantas") and trav["comprimento"] >= 2000 and trav["ok_pct"] >= 75),
    }
    r = {
        "titulo": titulo, "versao_da_analise": 5, "area_blocos": area, "chunks": m.chunks,
        "lado_x": m.w, "lado_z": m.h, "centro": [m.x0 + m.w // 2, m.z0 + m.h // 2],
        "min_y": m.min_y, "altura_do_mundo": m.altura, "nivel_do_mar": mar,
        "agua_pct": round(100 * agua.sum() / area, 1),
        "mar_pct": round(100 * mar_mask.sum() / area, 1),
        "agua_doce_pct": round(100 * doce.sum() / area, 2),
        "agua_acima_do_mar_pct": round(100 * elevada.sum() / area, 2),
        "rio": para_fora[0] if para_fora else None,
        "cursos": para_fora,
        "cursos_acima_de_1000": sum(1 for c in cursos if c["comprimento"] >= 1000),
        "cursos_acima_de_3000": sum(1 for c in cursos if c["comprimento"] >= 3000),
        "bioma_de_rio_pct": round(100 * eh_rio_bioma.sum() / area, 2),
        "maior_bioma_de_rio_blocos": rio_b_ext,
        "terra_plana_pct": round(100 * plano.sum() / n_terra, 1),
        "maior_area_plana_blocos": plano_ext,
        "campo_pct_da_terra": round(100 * eh_campo.sum() / n_terra, 1),
        "maior_campo_plano_blocos": campo_ext, "campos_acima_de_1500": campos_1500,
        "linha_de_campo": {"pct": int(round(100 * frac_linha)), "comprimento": comp_linha,
                           "de": [linha[0] + m.x0, linha[1] + m.z0] if linha else None,
                           "ate": [linha[2] + m.x0, linha[3] + m.z0] if linha else None},
        "travessia": trav,
        "altura_min": int(alt_terra.min()), "altura_media": round(float(alt_terra.mean()), 1),
        "altura_max": int(alt_terra.max()), "altura_p95": int(np.percentile(alt_terra, 95)),
        "estruturas": estr,
        "metas": metas,
        "biomas": [{"bioma": b, "pct": round(100 * c / area, 1), "cor": "#%02x%02x%02x" % cor_do_bioma(b)} for c, b in top],
        "biomas_todos": {m.biomas[i]: int(c) for i, c in sorted(enumerate(cont), key=lambda kv: -kv[1]) if c},
        "calor_norte_a_sul": calor_por_faixa(m, feito, 0),
        "calor_oeste_a_leste": calor_por_faixa(m, feito, 1),
        "emenda": medir_emenda(nivel, m.bioma, feito),
        "massas_de_terra": medir_massas(~mar_mask, feito, fechado),
        "blocos_sem_cor": dict(sorted(desconhecidos.items(), key=lambda kv: -kv[1])[:15]),
        "blocos_contados_como_agua": dict(sorted(como_agua.items(), key=lambda kv: -kv[1])[:8]),
    }
    (saida / "metricas.json").write_text(json.dumps(r, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    def sn(v):
        return "sim" if v else "não"
    l = [f"# {titulo}", "",
         f"- Área medida: {m.w} por {m.h} blocos, {m.chunks} chunks, centro em {r['centro'][0]}, {r['centro'][1]}",
         f"- Altura do mundo: de {m.min_y} a {m.min_y + m.altura - 1}. Nível do mar usado: {mar}", "",
         "## Régua", "", "| Critério | Medida | Meta | Atingiu |", "| --- | --- | --- | --- |"]
    if rio:
        extra = ", segue para fora da área" if rio["continua_fora_da_area"] else ""
        l.append(f"| Rio longo | {rio['comprimento']} blocos pelo leito sem a água subir, da nascente em "
                 f"{rio['de'][0]}, {rio['de'][1]} à foz em {rio['ate'][0]}, {rio['ate'][1]}{extra}. "
                 f"Largura mediana {rio['largura_mediana']}. Desce {rio['desnivel']} blocos | "
                 f"3.000 blocos, sem subir morro | {sn(metas['rio_longo'])} |")
    else:
        l.append("| Rio longo | nenhum curso de água doce na área | 3.000 blocos, sem subir morro | não |")
    if linha:
        l.append(f"| Campo longo | {r['linha_de_campo']['pct']}% das amostras em campo plano, numa reta de "
                 f"{comp_linha} blocos de {r['linha_de_campo']['de'][0]}, {r['linha_de_campo']['de'][1]} a "
                 f"{r['linha_de_campo']['ate'][0]}, {r['linha_de_campo']['ate'][1]} | 80% em 1.500 blocos | "
                 f"{sn(metas['campo_longo'])} |")
    else:
        l.append("| Campo longo | nenhuma reta com campo plano | 80% em 1.500 blocos | não |")
    if trav.get("quantas"):
        l.append(f"| Travessia | {trav['ok_pct']}% de {trav['quantas']} caminhadas retas de {trav['comprimento']} blocos "
                 f"sem paredão a cada minuto e sem água larga. Paredões: {trav['paredoes_mediana_por_1000']} a cada "
                 f"1.000 blocos. Com água larga: {trav['com_agua_larga_pct']}% | 75% em 2.000 blocos | "
                 f"{sn(metas['travessia'])} |")
    l += ["", "## Água e relevo", "", "| Medida | Valor |", "| --- | --- |",
          f"| Água | {r['agua_pct']}% da área. Mar: {r['mar_pct']}%. Água doce: {r['agua_doce_pct']}% |",
          f"| Cursos de água doce com mais de 1.000 blocos | {r['cursos_acima_de_1000']} |",
          f"| Água acima do nível do mar | {r['agua_acima_do_mar_pct']}% |",
          f"| Bioma de rio | {r['bioma_de_rio_pct']}%, maior trecho {rio_b_ext} blocos |",
          f"| Terra plana | {r['terra_plana_pct']}% da terra |",
          f"| Maior área plana contínua | {plano_ext} blocos de ponta a ponta |",
          f"| Bioma de campo | {r['campo_pct_da_terra']}% da terra |",
          f"| Maior campo plano contínuo | {campo_ext} blocos de ponta a ponta |",
          f"| Altura do chão | mínima {r['altura_min']}, média {r['altura_media']}, "
          f"95% abaixo de {r['altura_p95']}, máxima {r['altura_max']} |"]
    if len(para_fora) > 1:
        l += ["", "## Maiores cursos de água doce", "",
              "| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |",
              "| --- | --- | --- | --- | --- | --- |"]
        l += [f"| {i} | {c['comprimento']} | {c['reta']} | {c['largura_mediana']} | {c['desnivel']} | "
              f"{c['no_bioma_de_rio_pct']}% |" for i, c in enumerate(para_fora[:5], 1)]
    l += ["", "## Estruturas", ""]
    if estr["contagem"]:
        l.append(", ".join(f"{n}: {q}" for n, q in estr["contagem"].items()))
    else:
        l.append("Nenhuma estrutura na área.")
    if estr.get("casas"):
        l += ["", f"- Vilas: {estr['vilas']}, com {estr['casas']} construções conferidas",
              f"- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): "
              f"{estr['casas_fora_do_chao_pct']}%",
              f"- Construções sobre água: {estr['casas_sobre_agua_pct']}%",
              f"- Desvio mediano entre a base da construção e o terreno: {estr['desvio_mediano']} bloco(s)"]
    l += ["", "## Biomas mais comuns", "", "| Bioma | Parte da área | Cor no mapa de biomas |", "| --- | --- | --- |"]
    l += [f"| `{b['bioma']}` | {b['pct']}% | `{b['cor']}` |" for b in r["biomas"]]
    if desconhecidos:
        l += ["", "## Blocos sem cor definida", "", ", ".join(f"`{kk}` ({v})" for kk, v in r["blocos_sem_cor"].items())]
    l += ["", "## Imagens", "", "![mapa](mapa.jpg)", "",
          "Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, "
          "amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila "
          "e ponto rosa é outra estrutura de superfície.", "",
          "![análise](analise.jpg)", "", "![biomas](biomas.png)"]
    (saida / "metricas.md").write_text("\n".join(l) + "\n", encoding="utf-8")
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("args", nargs="+")
    ap.add_argument("--centro", nargs=2, type=int)
    ap.add_argument("--raio", type=int)
    ap.add_argument("--mar", type=int, default=62)
    ap.add_argument("--titulo", default="Mapa")
    ap.add_argument("--fechado", action="store_true",
                    help="o mundo dá a volta e a área medida é o mundo inteiro: as bordas opostas contam como vizinhas")
    a = ap.parse_args()
    if a.args[0] == "ler" and len(a.args) == 3:
        m = carregar(pathlib.Path(a.args[1]), a.centro, a.raio)
        m.gravar(a.args[2])
        print(json.dumps({"chunks": m.chunks, "lado_x": m.w, "lado_z": m.h, "estruturas": len(m.estruturas)}))
        return
    if a.args[0] == "analisar" and len(a.args) == 3:
        m = Mundo.abrir(a.args[1])
        saida = pathlib.Path(a.args[2])
    elif len(a.args) == 2:
        m = carregar(pathlib.Path(a.args[0]), a.centro, a.raio)
        saida = pathlib.Path(a.args[1])
    else:
        raise SystemExit(__doc__)
    r = analisar(m, a.mar, saida, a.titulo, a.fechado)
    print(json.dumps({kk: v for kk, v in r.items() if kk in ("titulo", "area_blocos", "chunks", "metas", "rio")},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
