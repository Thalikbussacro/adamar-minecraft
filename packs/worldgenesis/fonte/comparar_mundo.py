"""Compare an actual Anvil surface summary with a WGA3 atlas. No save writes.

The summary is produced by ferramentas/mapa.py ler. Coordinates are the same
block coordinates used by Atlas.java. Height in the WGA is not Minecraft Y.
"""
import argparse
import gzip
import hashlib
import json
import struct
import zlib
from pathlib import Path

import numpy as np
from PIL import Image

WIDTH = 36864
BEACH = np.float32(.327)
EMPTY = -9999


def load_atlas(path):
    raw = Path(path).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if raw[:2] == b'\x1f\x8b':
        raw = gzip.decompress(raw)
    if len(raw) < 28:
        raise ValueError("Atlas truncado")
    magic, w, h, seed, ox, oz = struct.unpack_from(">4s5I", raw)
    if (magic != b"WGA3" or w not in (384, 768, 1536) or h != w//2
            or not (ox < w and oz < h) or len(raw) != 28 + w*h*12):
        raise ValueError("Cabeçalho inválido")
    if zlib.crc32(raw[:-4]) != int.from_bytes(raw[-4:], "big"):
        raise ValueError("CRC inválido")
    heights = np.frombuffer(raw, dtype=">i2", offset=24, count=w*h*6).reshape(h,w,6)[:,:,0]
    if heights[oz,ox] <= 0:
        raise ValueError("Origem não terrestre")
    return heights, ox, oz, str(seed), digest


def prediction(atlas, x, z):
    heights, ox, oz, _, _ = atlas
    h, w = heights.shape
    u = np.asarray(x, dtype=np.float64)*w/WIDTH+ox
    row = np.asarray(z, dtype=np.float64)*w/WIDTH+oz
    v = np.clip(row, 0, h-1)
    i = np.floor(u).astype(np.int64) % w
    j = v.astype(np.int64)
    dx = (u - np.floor(u)).astype(np.float32)
    dz = (v - j).astype(np.float32)
    def f(a,b):
        return heights[a,b].astype(np.float32)
    r, d = (i+1)%w, np.minimum(j+1,h-1)
    top = f(j,i)+dx*(f(j,r)-f(j,i))
    bottom = f(d,i)+dx*(f(d,r)-f(d,i))
    elev = top+dz*(bottom-top)
    # Match Atlas.continental(), including the polar taper.
    coast = np.empty_like(elev)
    land = elev > 0
    coast[land] = BEACH+np.float32(.66)*elev[land]/(elev[land]+240)
    coast[~land] = BEACH/(1-elev[~land]/300)
    t = np.clip(np.maximum(-row,row-(h-1))*WIDTH/w/384,0,1).astype(np.float32)
    coast += (np.float32(.04)-coast)*t*t*(3-2*t)
    return elev, coast > BEACH


def confusion(pred, truth, known):
    tp, tn = int((known & pred & truth).sum()), int((known & ~pred & ~truth).sum())
    fp, fn = int((known & pred & ~truth).sum()), int((known & ~pred & truth).sum())
    n = tp+tn+fp+fn
    return {"amostras":n,"terra_correta":tp,"mar_correto":tn,
            "terra_prevista_mar_real":fp,"mar_previsto_terra_real":fn,
            "acerto_pct":round(100*(tp+tn)/n,2) if n else None,
            "acerto_balanceado_pct":round(50*(tp/(tp+fn)+tn/(tn+fp)),2) if tp+fn and tn+fp else None}


def compare(atlas_file, npz_file, out, sea=63, step=16, spawn=None):
    if step < 1: raise ValueError("Passo inválido")
    atlas=load_atlas(atlas_file)
    with np.load(npz_file,allow_pickle=False) as d:
        meta=json.loads(bytes(d["meta"]))
        ss=np.s_[::step,::step]
        sup,chao,solo,base,bioma=(d[k][ss] for k in ["sup","chao","solo","base","bioma"])
        spawn_column=None
        if spawn is not None:
            sx,sz=spawn
            bx,bz=sx-meta["x0"],sz-meta["z0"]
            if 0<=bz<d["sup"].shape[0] and 0<=bx<d["sup"].shape[1] and d["sup"][bz,bx]>EMPTY:
                spawn_column={"topo_y":int(d["sup"][bz,bx]),
                              "chao_y":int(d["chao"][bz,bx]),
                              "solo_y":int(d["solo"][bz,bx]),
                              "bloco":meta["blocos"][int(d["base"][bz,bx])],
                              "bioma":meta["biomas"][int(d["bioma"][bz,bx])]}
    z,x=np.ogrid[:sup.shape[0],:sup.shape[1]]
    x=meta["x0"]+x*step
    z=meta["z0"]+z*step
    elev,pred=prediction(atlas,x,z)
    done=(sup>EMPTY)&(chao>EMPTY)&(solo>EMPTY)&(base>0)&(bioma>0)
    water_ids=np.array([s.split(":")[-1] in ('water','bubble_column','seagrass','tall_seagrass','kelp','kelp_plant','ice','frosted_ice') for s in meta["blocos"]])
    ocean_ids=np.array([any(k in b.split(":")[-1] for k in ("ocean","deep_sea","open_sea")) for b in meta["biomas"]])
    water=water_ids[base]
    ocean_biome=ocean_ids[bioma]
    # Count ocean only if ocean biome, water surface, and surface near sea level.
    # Inland lakes, rivers, uncertain beaches and anomalous columns stay unclassified.
    physical_sea=water & ocean_biome & (np.abs(solo-sea)<=2) & (chao<solo)
    physical_land=~water & (chao>=sea-1)
    known=done & (physical_land | physical_sea)
    results={"atlas_seed":atlas[3],"atlas_sha256":atlas[4],"passo_blocos":step,
             "x0":meta["x0"],"z0":meta["z0"],
             "amostras_disponiveis":int(done.sum()),"amostras_ambiguas":int((done&~known).sum()),
             "costa_fisica":confusion(pred,physical_land,known),
             "biomas_oceanicos":confusion(pred,~ocean_biome,done),
             "nota":"Elevação WGA em metros e Y de Minecraft são escalas distintas. Acerto físico exclui colunas ambíguas."}
    if spawn is not None:
        sx,sz=spawn
        e,p=prediction(atlas,np.array([sx]),np.array([sz]))
        results["spawn"]={"x":sx,"z":sz,"elevacao_prevista_m":float(e[0]),"terra_prevista":bool(p[0]), "coluna_real":spawn_column}
    out=Path(out)
    out.mkdir(parents=True,exist_ok=True)
    (out/"comparacao.json").write_text(json.dumps(results,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    # Gray=ambiguous/unavailable; green=correct land; blue=correct ocean;
    # orange=predicted land/actual sea; magenta=predicted sea/actual land.
    pixels=np.full((*pred.shape,3),100,dtype=np.uint8)
    for mask,color in [(known&pred&physical_land,(60,143,81)),(known&~pred&physical_sea,(47,91,168)),
                       (known&pred&physical_sea,(244,158,52)),(known&~pred&physical_land,(200,52,144))]:
        pixels[mask]=color
    Image.fromarray(pixels).save(out/"comparacao.png")
    return results


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("atlas")
    p.add_argument("npz")
    p.add_argument("saida")
    p.add_argument("--mar",type=int,default=63)
    p.add_argument("--passo",type=int,default=16)
    p.add_argument("--spawn",type=int,nargs=2)
    args=p.parse_args()
    print(json.dumps(compare(args.atlas,args.npz,args.saida,args.mar,args.passo,args.spawn),indent=2,ensure_ascii=False))
