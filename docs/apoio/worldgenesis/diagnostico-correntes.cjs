// Spatial diagnostics, independent of generator. No calibrated Earth thresholds yet.
const fs=require('node:fs'),assert=require('node:assert/strict')
function coherence(a){
 const {w,h,height:z,anomaly:t,currentX:u,currentY:v}=a,n=w*h,scale=w/384
 const sign=new Int8Array(n),seen=new Uint8Array(n),q=new Int32Array(n)
 const totals=[0,0,0],sizes=[[],[],[]]
 const adj=i=>[i>=w?i-w:-1,i+w<n?i+w:-1,i%w?i-1:i+w-1,i%w===w-1?i-w+1:i+1]
 let pairs=0,opposite=0,coherent=0,active=0,angle=0,div=0,divN=0
 for(let i=0;i<n;i++)if(z[i]<=0&&!a.inland?.[i]){
  sign[i]=t[i]>.5?2:t[i]<-.5?1:0
  if(sign[i])totals[sign[i]]++
 }
 for(let i=0;i<n;i++)if(z[i]<=0&&!a.inland?.[i]){
  const [up,dn,left,right]=adj(i)
  for(const j of [dn,right])if(j>=0&&z[j]<=0&&!a.inland?.[j]){
   if(sign[i]&&sign[j]){pairs++;opposite+=sign[i]!==sign[j]}
   const m=Math.hypot(u[i],v[i])*Math.hypot(u[j],v[j])
   if(m>.05){active++;const dot=(u[i]*u[j]+v[i]*v[j])/m;angle+=Math.acos(Math.max(-1,Math.min(1,dot)));coherent+=dot>0}
  }
  if(up>=0&&dn>=0&&[up,dn,left,right].every(j=>z[j]<=0&&!a.inland?.[j])){div+=Math.abs((v[dn]-v[up]+u[right]-u[left])*.5)*scale;divN++}
  if(!sign[i]||seen[i])continue
  let head=0,end=1;q[0]=i;seen[i]=1
  while(head<end){const j=q[head++];for(const k of adj(j))if(k>=0&&!seen[k]&&sign[k]===sign[i]){seen[k]=1;q[end++]=k}}
  sizes[sign[i]].push(end)
 }
 return {oppositeEdgeRate:pairs?opposite/pairs:0,positiveDirectionFraction:active?coherent/active:0,meanDirectionChangeDeg:active?angle/active*180/Math.PI:0,meanAbsDivergence:divN?div/divN:0,thermal:[1,2].map(k=>({kind:k===1?'cold':'warm',cells:totals[k],components:sizes[k].length,smallPatchShare:totals[k]?sizes[k].filter(x=>x<16*scale*scale).reduce((s,x)=>s+x,0)/totals[k]:0,largestShare:totals[k]?Math.max(...sizes[k])/totals[k]:0}))}
}
function test(){
 const w=32,h=16,n=w*h,flat=()=>new Float32Array(n),z=flat(),u=flat().fill(.8),v=flat(),anomaly=flat()
 for(let i=0;i<n;i++)anomaly[i]=(i%w<w/2)?2:-2
 let r=coherence({w,h,height:z,currentX:u,currentY:v,anomaly})
 assert.equal(r.thermal[0].components,1);assert.equal(r.thermal[1].components,1);assert.equal(r.meanAbsDivergence,0);assert.equal(r.positiveDirectionFraction,1)
 for(let i=0;i<n;i++){anomaly[i]=(i%w+(i/w|0))%2?2:-2;u[i]=anomaly[i]}
 r=coherence({w,h,height:z,currentX:u,currentY:v,anomaly})
 assert.equal(r.oppositeEdgeRate,1);assert.equal(r.positiveDirectionFraction,0);assert.equal(r.thermal[0].components,n/2)
}
test()
if(require.main===module){
 const {generate,defaults}=require(require('node:path').resolve(process.argv[2]||'core.cjs')),rows=[]
 for(let seed=1;seed<=100;seed++)rows.push({seed:String(seed),...coherence(generate({...defaults,seed},384))})
 fs.writeFileSync(process.argv[3]||'diagnostico-correntes.json',JSON.stringify(rows));console.log('PASS: synthetic bands / checkerboard and 100 seeds')
}
module.exports={coherence}
