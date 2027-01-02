"""Conferir o manifesto, as dependências e o atlas antes da instalação."""
from pathlib import Path
import hashlib, tomllib, gzip, struct, zlib, json, zipfile
root=Path(__file__).resolve().parents[1]
def read(f):
 return tomllib.loads((root/f).read_text(encoding='utf-8'))
def check(f,h):
 if hashlib.sha256((root/f).read_bytes()).hexdigest()!=h:raise ValueError(f)
pack=read('pack.toml')
check('index.toml',pack['index']['hash'])
index=read('index.toml')['files']
assert len(index)==len({e['file'] for e in index})
for entry in index:
 f=entry['file']
 assert not f.startswith('fonte/')
 check(f,entry['hash'])
 if entry.get('metafile'):assert read(f)['download']['hash']
assert read('mods/ultraterraforged.pw.toml')['download']['hash']==(root/'fonte/mod/sha256.txt').read_text().splitlines()[-1].split()[0]
with zipfile.ZipFile(root/'mods/worldgenesis-0.3.1.jar') as jar:
 assert jar.testzip() is None
 assert all(not f.endswith('.class') or f.startswith('wg/') for f in jar.namelist())
 assert 'wg/mixins/AtlasMixin.class' in jar.namelist()
raw=gzip.decompress((root/'config/worldgenesis/active.wga.gz').read_bytes())
magic,w,h,seed,x,y=struct.unpack('>4s5I',raw[:24])
assert magic==b'WGA3' and len(raw)==28+12*w*h and seed==11
assert zlib.crc32(raw[:-4])==int.from_bytes(raw[-4:],'big')
assert struct.unpack_from('>h',raw,24+12*(x+y*w))[0]>0
preset=json.loads((root/'config/ultraterraforged/modpack-presets/adamar.json').read_text(encoding='utf-8'))
assert preset['world']['properties']['spawnType']=='WORLD_ORIGIN'
print(len(index),'arquivos, atlas e hashes conferidos')
