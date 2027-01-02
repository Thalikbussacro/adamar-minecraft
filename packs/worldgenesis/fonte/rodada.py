"""Executar o núcleo e registrar a validação antes de construir o JAR."""
from pathlib import Path
import json,subprocess,sys,gzip
p=Path(__file__).resolve().parent
deps=Path(sys.argv[1]).resolve()
def run(*args): subprocess.run(args,cwd=p,check=True)
run(sys.executable,"validar.py")
run("node","benchmark.cjs","384","1","100")
rows=json.loads((p/"report-384-1.json").read_text())
assert len(rows)==100 and len({r['seed'] for r in rows})==100
print("Critérios completos:",sum(not r['fail'] for r in rows),"/100",flush=True)
# Ensaio pareado e conjunto independente; o atlas entregue deve ser idêntico.
run("node","benchmark.cjs","384","1001","100")
run("node","test_clima.cjs")
run("node","test_export.cjs")
assert gzip.decompress((p.parent/"config/worldgenesis/active.wga.gz").read_bytes())==(p/"seed11-384.wga").read_bytes(), "Atlas do pack divergente do núcleo"
run(sys.executable,"mod/dependencias.py",str(deps))
run(sys.executable,"mod/build.py",str(deps))
run("java","-cp","mod/worldgenesis-0.3.1.jar","mod/Verify.java","../config/worldgenesis/active.wga.gz","seed11-384.wga")
