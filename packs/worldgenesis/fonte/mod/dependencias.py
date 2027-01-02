from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
dest=Path(sys.argv[1]).resolve()
dest.mkdir(parents=True,exist_ok=True)
urls={
"loader-4.0.46.jar":"https://maven.neoforged.net/releases/net/neoforged/fancymodloader/loader/4.0.46/loader-4.0.46.jar",
"mergetool-2.0.0-api.jar":"https://maven.neoforged.net/releases/net/neoforged/mergetool/2.0.0/mergetool-2.0.0-api.jar",
"sponge-mixin-0.16.4+mixin.0.8.7.jar":"https://maven.fabricmc.net/net/fabricmc/sponge-mixin/0.16.4+mixin.0.8.7/sponge-mixin-0.16.4+mixin.0.8.7.jar",
"ultraterraforged-1.0.5%2B1.21.1-neoforge.jar":"https://github.com/Pandaismyname1/ultraterraforged/releases/download/1.0.5%2B1.21.1/ultraterraforged-1.0.5%2B1.21.1-neoforge.jar",
}
for line in (root/'sha256.txt').read_text().splitlines():
 sha,name=line.split()
 p=dest/name
 if not p.exists(): subprocess.run(["curl","-fL","--retry","3","-o",str(p),urls[name]],check=True)
 if hashlib.sha256(p.read_bytes()).hexdigest()!=sha: raise ValueError(name)
 print(name, "OK")
