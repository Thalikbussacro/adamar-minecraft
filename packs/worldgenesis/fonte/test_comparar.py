import json, tempfile, unittest
from pathlib import Path
import numpy as np
from comparar_mundo import load_atlas, prediction, compare

ATLAS=Path(__file__).resolve().parents[1]/"config/worldgenesis/active.wga.gz"

class TestCompare(unittest.TestCase):
    def test_map(self):
        a=load_atlas(ATLAS)
        w,h=384,192
        x0,z0=-18432,-9216
        z,x=np.ogrid[:h,:w]
        elev,land=prediction(a,x0+x*96,z0+z*96)
        self.assertTrue(land.any() and (~land).any())
        self.assertTrue(np.array_equal(land,prediction(a,x0+x*96+36864,z0+z*96)[1]))
        self.assertFalse(prediction(a,np.array([0]),np.array([50000]))[1][0])
        # Test input is synthetic at one sample per cell, with a lower-right missing chunk.
        meta=dict(x0=x0,z0=z0,blocos=["?","grass_block","water"],biomas=["?","plains","ocean"])
        # Use contiguous X/Z columns in a smaller subwindow around a deterministic coastal crossing.
        iy,ix=np.argwhere(land[:,1:]!=land[:,:-1])[0]
        x0,z0=x0+int(ix)*96,z0+int(iy)*96
        zz,xx=np.ogrid[:4,:192]
        _,p=prediction(a,x0+xx,z0+zz)
        self.assertTrue(p.any() and (~p).any())
        meta.update(x0=x0,z0=z0)
        base=np.where(p,1,2).astype(np.uint16)
        chao=np.where(p,80,40).astype(np.int16)
        solo=np.where(p,80,63).astype(np.int16)
        def write(path,wrong=False):
            b=base.copy(); c=chao.copy(); s=solo.copy()
            if wrong:
                b[0,0]=3-b[0,0]; c[0,0]=80 if b[0,0]==1 else 40; s[0,0]=80 if b[0,0]==1 else 63
            c[-1,-1]=-9999
            np.savez_compressed(path,sup=s,chao=c,solo=s,base=b,bioma=b,meta=np.frombuffer(json.dumps(meta).encode(),np.uint8))
        with tempfile.TemporaryDirectory() as d:
            d=Path(d)
            write(d/"world.npz")
            r=compare(ATLAS,d/"world.npz",d,step=1)
            self.assertEqual(r["costa_fisica"]["acerto_pct"],100)
            self.assertEqual(r["amostras_disponiveis"],767)
            write(d/"world.npz",True)
            r=compare(ATLAS,d/"world.npz",d,step=1)
            self.assertEqual(r["costa_fisica"]["terra_prevista_mar_real"]+r["costa_fisica"]["mar_previsto_terra_real"],1)
if __name__=="__main__": unittest.main()
