// Paired experiment: same topography, wind and parameters, ocean advection on/off.
// No changes to the 27 existing acceptance criteria.
const assert=require('node:assert/strict'),fs=require('node:fs')
const {defaults,generate}=require('./core.cjs')
const rows=[]
for(let seed=1;seed<=100;seed++){
 const a=generate({...defaults,seed},384), b=generate({...defaults,seed},384,{oceanTransport:false})
 let eq=0,eqN=0,north=0,nN=0,south=0,sN=0,warm=0,cold=0,coast=0,cN=0,inter=0,iN=0,coastRain=0,landMax=0,seaMax=0
 for(let i=0;i<a.height.length;i++){
  assert.equal(a.height[i],b.height[i]);assert.equal(a.windX[i],b.windX[i]);assert.equal(a.windY[i],b.windY[i]);assert.equal(b.anomaly[i],0)
  const dt=a.temp[i]-b.temp[i],latitude=2*((i/a.w|0)+.5)/a.h-1
  if(a.height[i]<=0&&!a.inland[i]){
   assert.ok(Math.abs(dt-a.anomaly[i])<.00002)
   if(Math.abs(latitude)<.15){eq+=a.temp[i];eqN++}
   if(latitude<-.85){north+=a.temp[i];nN++}
   if(latitude>.85){south+=a.temp[i];sN++}
   warm+=dt>.5;cold+=dt<-.5;seaMax=Math.max(seaMax,Math.abs(dt))
  }else if(a.height[i]>0){
   landMax=Math.max(landMax,Math.abs(dt))
   if(a.distance[i]<=5){coast+=Math.abs(dt);cN++;coastRain+=Math.abs(a.rain[i]-b.rain[i])}
   if(a.distance[i]>=15){inter+=Math.abs(dt);iN++}
  }
 }
 const latitudeContrast=Math.min(eq/eqN-north/nN,eq/eqN-south/sN)
 const row={seed:String(seed),latitudeContrast,seaMax,landMax,warm,cold,coastMean:coast/cN,interiorMean:iN?inter/iN:null,coastRainMean:coastRain/cN}
 assert.ok(latitudeContrast>seaMax,'latitude must dominate current anomaly: '+seed)
 assert.ok(warm>0&&cold>0&&row.coastMean>0&&row.coastRainMean>0,'missing effect: '+seed)
 rows.push(row)
}
fs.writeFileSync('clima-pareado.json',JSON.stringify(rows))
console.log('PASS',rows.length,'paired seeds, fixed topography, warm/cold, latitude dominates, coastal temperature and precipitation affected')
