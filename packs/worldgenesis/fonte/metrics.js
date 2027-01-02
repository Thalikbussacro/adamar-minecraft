// Independent coarse-scale morphology, measured on the wet/dry grid.
function metrics(a){
 const {height:z,w,h}=a,n=w*h,land=new Uint8Array(n),ids=new Set(),newer=a.version==='wg-0.3'
 let dry=0,seaIce=0,forest=0,alpine=0,turn=0,wet=0,impact=0,variance=0
 for(let y=0;y<h;y++){
  let sum=0,sq=0
  for(let i=y*w;i<(y+1)*w;i++){
   sum+=a.temp[i];sq+=a.temp[i]**2
   if(z[i]>0){
    land[i]=1;dry++
    if(newer?forests.has(a.biome[i]):[4,7,10].includes(a.biome[i])){forest++;ids.add(a.biome[i])}
    alpine+=z[i]>=2000
   }else{
    seaIce+=a.ice[i]
    let u=a.currentX[i],v=a.currentY[i],x=i%w
    if(Math.hypot(u,v)>.03){
     wet++;turn+=Math.abs(v)>.17
     const j=u<0?(x?i-1:i+w-1):(x===w-1?i-w+1:i+1)
     if((u!==0&&z[j]>0)||(v!==0&&z[v<0?i-w:i+w]>0))impact++
    }
   }
  }
  variance+=Math.sqrt(Math.max(0,sq/w-(sum/w)**2))/h
 }
 // Compare opposite points at 8 cells. A thin strip of land or sheltered water is a proxy.
 let neck=0,bay=0,largest=0,inland=0,mountains=0,round=0
 const size=[],q=new Int32Array(n),seen=new Uint8Array(n)
 const delta=8*w/384
 for(let i=0;i<n;i++){
  const x=i%w,y=i/w|0
  const left=i+(x<delta?w:0)-delta,right=i-(x>=w-delta?w:0)+delta
  if((land[left]!==land[i]&&land[right]!==land[i])||(y>=delta&&y<h-delta&&land[i-w*delta]!==land[i]&&land[i+w*delta]!==land[i]))land[i]?neck++:bay++
  if(seen[i])continue
  let head=0,end=1,per=0;q[0]=i;seen[i]=1
  while(head<end){
   const j=q[head++],u=j%w
   for(let k of [j-w,j+w,u?j-1:j+w-1,u===w-1?j-w+1:j+1]){
    if(land[j]!==land[k])per++
    else if(!seen[k]){seen[k]=1;q[end++]=k}
   }
  }
  if(land[i]&&end>=n*.005){
   size.push(end)
   if(end>largest){largest=end;round=4*Math.PI*end/(per*per)}
  }else if(!land[i]&&end>=15*(w/384)**2&&end<n*.15)inland++
 }
 seen.fill(0)
 for(let i=0;i<n;i++)if(!seen[i]&&z[i]>=2000){
  let head=0,end=1;q[0]=i;seen[i]=1
  while(head<end){
   const j=q[head++],u=j%w
   for(let k of [j-w,j+w,u?j-1:j+w-1,u===w-1?j-w+1:j+1])if(!seen[k]&&z[k]>=2000){seen[k]=1;q[end++]=k}
  }
  mountains=Math.max(mountains,end)
 }
 const edges=[]
 for(let x=0;x<w;x++)for(let sign of [1,-1]){
  let y=0
  while(y<h/2&&a.ice[(sign>0?y:h-1-y)*w+x])y++
  edges.push(y)
 }
 const avg=edges.reduce((x,y)=>x+y,0)/edges.length
 return {masses:size.length,main:100*largest/dry,round,neck:100*neck/dry,bay:100*bay/(n-dry),inland,ice:100*seaIce/n,
  polarSD:384/w*Math.sqrt(edges.reduce((s,x)=>s+(x-avg)**2,0)/edges.length),forest:100*forest/dry,types:ids.size,thermal:variance,
  high:100*alpine/dry,mountains:mountains*(384/w)**2,impact:100*impact/Math.max(1,wet),turn:100*turn/Math.max(1,wet),classes:new Set(a.biome).size}
}
function audit(a){
 const v=metrics(a)
 const rows=[
 ['M01','Circularidade digital da maior massa ≤0,21',v.round<=.21,v.round],
 ['M02','Maior continente ≥25% da terra',v.main>=25,v.main],
 ['M03','Terras estreitas ≥6% da terra',v.neck>=6,v.neck],
 ['M04','Variação das frentes de gelo ≥4 células',v.polarSD>=4,v.polarSD],
 ['M05','Gelo marinho entre 2% e 14% do planeta',v.ice>=2&&v.ice<=14,v.ice],
 ['M06','Florestas ≥15% da terra e ≥6 classes',v.forest>=15&&v.types>=6,v.forest.toFixed(1)+'% / '+v.types],
 ['M07','Variação térmica por latitude ≥5 °C',v.thermal>=5,v.thermal],
 ['M08','Águas estreitas ≥1,4% da água',v.bay>=1.4,v.bay],
 ['M09','Bacia interna de pelo menos 15 células equivalentes',v.inland>0,v.inland],
 ['M10','Relevo contínuo ≥300 células equivalentes acima de 2.000 m',v.mountains>=300,v.mountains],
 ['M11','Correntes sem componente contra terra e ≥20% com desvio N–S',v.impact===0&&v.turn>=20,v.impact.toFixed(1)+'% / '+v.turn.toFixed(1)+'%'],
 ['M12','Pelo menos 42 classes no perfil terrestre',v.classes>=42,v.classes]
 ]
 return rows.map(([id,label,ok,value])=>({id,label,ok,value:typeof value==='number'?+value.toFixed(3):value}))
}
function thermalTests(a){
 let cold=0,warm=0,err=0,rain=0,wet=0
 for(let i=0;i<a.height.length;i++){
  if(a.height[i]<=0){wet++;cold+=a.anomaly[i]<-.5;warm+=a.anomaly[i]>.5}
  else{rain+=a.rain[i];err+=a.anomaly[i]!==0}
 }
 const mm=rain/(a.height.length-wet)
 return [['C01','Aquecimento em ≥1% do mar',warm>=.01*wet,warm],['C02','Resfriamento em ≥1% do mar',cold>=.01*wet,cold],['C03','Anomalia oceânica restrita ao mar',err===0,err],['C04','Média terrestre entre 400 e 1.600 mm/ano',mm>=400&&mm<=1600,Math.round(mm)]].map(([id,label,ok,value])=>({id,label,ok,value}))
}
