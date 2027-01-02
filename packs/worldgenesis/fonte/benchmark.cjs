const {defaults,generate,check,audit,metrics,thermalTests,names,compare,atlas,origin}=require('./core.cjs')
const fs=require('fs'),w=+process.argv[2]||384,first=+process.argv[3]||1,N=+process.argv[4]||100,rows=[]
for(let seed=first;seed<first+N;seed++){
 const a=generate({...defaults,seed},w),ts=check(a).concat(audit(a),thermalTests(a)),counts=names.map(()=>0)
 let hot=0,cold=0,maxRain=0,minT=100,maxT=-100,rain=0,nn=0,vertical=0,horizontal=0
 for(let i=0;i<a.height.length;i++){
  counts[a.biome[i]]++
  hot+=a.anomaly[i]>.5;cold+=a.anomaly[i]<-.5
  if(a.height[i]>0){rain+=a.rain[i];nn++}
  maxRain=Math.max(maxRain,a.rain[i]);minT=Math.min(minT,a.temp[i]);maxT=Math.max(maxT,a.temp[i])
  if(i>=w)vertical+=Math.abs(a.rain[i]-a.rain[i-w])
  if(i%w)horizontal+=Math.abs(a.rain[i]-a.rain[i-1])
 }
 if(!hot||!cold||!ts[0].ok||ts[6].ok===false)throw Error('Erro '+seed+JSON.stringify(ts[6]))
 if(seed===11||seed===1001){
  const o=origin(a)
  fs.writeFileSync('seed'+seed+'-'+w+'.wga',atlas(a))
  if(!compare(a,generate(a.c,w)).identical)throw Error('Determinismo')
 }
 rows.push({seed,ms:a.ms,...metrics(a),fail:ts.filter(x=>!x.ok).map(x=>x.id),hot,cold,maxRain,minT,maxT,meanRain:rain/nn,ratio:vertical/horizontal,counts})
}
fs.writeFileSync('report-'+w+'-'+first+'.json',JSON.stringify(rows))
console.log(rows.length,rows[0].fail,rows[0].ms,rows[0].meanRain,rows[0].ratio)
