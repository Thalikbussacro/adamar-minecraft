from pathlib import Path
import os,subprocess,zipfile,sys,tempfile
root=Path(__file__).resolve().parent
deps=Path(sys.argv[1]).resolve()
cp=os.pathsep.join(str(next(deps.glob(k))) for k in ['ultraterraforged-1.0.5*1.21.1-neoforge.jar','sponge-mixin-0.16.4*mixin.0.8.7.jar','loader-4.0.46.jar','mergetool-2.0.0-api.jar'])
with tempfile.TemporaryDirectory() as d:
 subprocess.run(['java',str(root/'Compile.java'),'-source','21','-target','21','-proc:none','-cp',cp,'-d',d,*map(str,(root/'src').rglob('*.java'))],check=True)
 with zipfile.ZipFile(root/'worldgenesis-0.3.1.jar','w',8) as f:
  f.writestr('META-INF/MANIFEST.MF','Manifest-Version: 1.0\r\nAutomatic-Module-Name: wg.worldgenesis\r\n\r\n')
  for base in [Path(d),root/'resources']:
   for p in base.rglob('*'):
    if p.is_file():f.write(p,p.relative_to(base))
