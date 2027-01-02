"""Use the existing world ruler output, including its spawn-based center."""
from pathlib import Path
import json
from comparar_mundo import compare
root=Path(__file__).resolve().parents[3]
out=root/"saida"
atlas=root/"packs/worldgenesis/config/worldgenesis/active.wga.gz"
meta=json.loads((out/"anexos/execucao.json").read_text())
if meta["seed"]!="11" or meta["pack"]!="worldgenesis" or not meta["centro"]:
    raise ValueError("Mundo ou seed incompatível com o ensaio")
if meta["pregeracao"]!="ok":
    raise ValueError("Pré-geração incompleta")
r=compare(atlas,out/"mundo.npz",out/"worldgenesis",spawn=meta["centro"])
print(json.dumps(r,indent=2,ensure_ascii=False))
if r["costa_fisica"]["amostras"]==0:
    raise SystemExit("Sem amostras classificáveis")
