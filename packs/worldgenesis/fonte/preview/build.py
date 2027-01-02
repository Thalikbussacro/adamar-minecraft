from pathlib import Path
root=Path(__file__).resolve().parent
def src(p):
 path=root/p
 if not path.exists():path=root.parent/p
 return path.read_text(encoding="utf8")
(root/"WorldGenesis-0.3.html").write_text(src("layout.html").replace("/*CODE*/","\n".join(src(p+".js") for p in ["validator","metrics","legacy","biome","climate","engine","atlas","ui"])),encoding="utf8")
