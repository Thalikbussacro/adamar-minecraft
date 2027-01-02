"""Executar o núcleo e registrar a validação antes de construir o JAR."""
from pathlib import Path
import json,subprocess,sys
p=Path(__file__).resolve().parent
deps=Path(sys.argv[1]).resolve()
def run(*args): subprocess.run(args,cwd=p,check=True)
run(sys.executable,"validar.py")
run("node","benchmark.cjs","384","1","100")
rows=json.loads((p/"report-384-1.json").read_text())
assert len(rows)==100 and len({r['seed'] for r in rows})==100
print("Critérios completos:",sum(not r['fail'] for r in rows),"/100",flush=True)
run(sys.executable,"mod/dependencias.py",str(deps))
run(sys.executable,"mod/build.py",str(deps))
run("java","-cp","mod/worldgenesis-0.3.1.jar","mod/Verify.java","../config/worldgenesis/active.wga.gz","seed11-384.wga")
