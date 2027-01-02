// Stress-test the user-visible ranges; only invariants shared by all profiles gate.
// Appearance checks are deliberately reported, not required on non-Earth profiles.
const {generate,defaults,check,atlas,origin,compare}=require(require('node:path').resolve(process.argv[2]||'core.cjs'))
const assert=require('node:assert/strict'),fs=require('node:fs')
let state=0x3346beef
function rand(){state=(Math.imul(state,1664525)+1013904223)>>>0;return state/4294967296}
function pick(min,max){return Math.floor(min+(max-min+1)*rand())}
const edge=[
 {sea:45,count:1,heat:-20,wet:10,relief:30},
 {sea:91,count:20,heat:20,wet:200,relief:180},
 {sea:45,count:20,heat:20,wet:10,relief:180},
 {sea:91,count:1,heat:-20,wet:200,relief:30},
 {sea:71,count:7,heat:0,wet:100,relief:100,seed:4294967295},
 {sea:71,count:7,heat:0,wet:100,relief:100,seed:0}
]
const rows=[]
for(let j=0;j<100;j++){
 const c={...defaults,seed:pick(0,4294967295),sea:pick(45,91),count:pick(1,20),heat:pick(-20,20),wet:pick(10,200),relief:pick(30,180),...edge[j]}
 const a=generate(c,384),tests=check(a)
 const b=atlas(a),dv=new DataView(b.buffer);const o=origin(a)
 assert.equal(dv.getUint32(12),c.seed)
 assert.ok(a.height[o]>0)
 assert.ok(compare(a,generate(c,384)).identical,'determinism '+j)
 rows.push({profile:{...c,seed:String(c.seed)},fail:tests.filter(r=>!r.ok).map(r=>r.id),invariants:tests.filter(r=>['A01','A02','A07','A08','A09','A10'].includes(r.id)&&!r.ok).map(r=>r.id)})
}
fs.writeFileSync(process.argv[3]||'parametros.json',JSON.stringify(rows))
const problems=rows.filter(r=>r.invariants.length)
console.log('profiles',rows.length,'invariant failures',problems.length)
assert.equal(problems.length,0,'invariants failed; see parametros.json')
