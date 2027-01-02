const oldDefaults={seed:11,sea:71,count:7,heat:0,wet:100,relief:100}
function legacy(c,w=384){
 const start=performance.now(),h=w/2,n=w*h,a={version:'wg-0.2',w,h,c:{...c}}
 for(const k of fields.filter(f=>f!=='anomaly'))a[k]=new Float64Array(n)
 let state=Number(c.seed)>>>0
 function rand(){state=(Math.imul(state,1664525)+1013904223)>>>0;return state/4294967296}
 const mix=(x,y,t)=>x+(y-x)*t,s=t=>t*t*(3-2*t),wrap=x=>x-Math.floor(x+.5)
 function noise(f){
  const g=Float64Array.from({length:f*(f+2)},()=>rand()*2-1)
  return (x,y)=>{
   x=(x-Math.floor(x))*f;y=y*f/2
   let u=Math.floor(x),v=Math.floor(y),j=v*f,t=s(x-u),r=(u+1)%f
   return mix(mix(g[j+u],g[j+r],t),mix(g[j+f+u],g[j+f+r],t),s(y-v))
  }
 }
 const [nx,ny,coast,rough,fine,ridge,weather]=[10,12,24,54,120,36,8].map(noise)
 const plates=Array.from({length:16},()=>[rand(),rand()])
 // Each nucleus grows asymmetric fragments on a branching spine.
 // Distances are in units of the north-south extent. X has period two.
 const radius=Math.sqrt(2*(1-c.sea/100)/(Math.PI*c.count))
 const roots=[]
 const widths=Array.from({length:c.count},(_,i)=>.65+1.21*Math.pow(1-i/c.count,3)*(.85+.3*rand())+.13*rand())
 for(let k=0;k<c.count;k++){
  let best=-1,p
  const r=radius*widths[k]
  for(let j=0;j<48;j++){
   const x=rand(),y=.09+.82*rand()
   const score=Math.min(4,...roots.map(t=>Math.hypot(2*wrap(x-t.x),y-t.y)/(r+t.r)))
   if(score>best){best=score;p={x,y}}
   if(score>2.45)break
  }
  const pieces=[],angle=rand()*Math.PI*2
  roots.push({...p,r,pieces,angle})
  function add(u,v,size,ang,stretch){
   pieces.push({u,v,rr:size*size,xx:Math.cos(ang)/stretch,xy:Math.sin(ang)/stretch})
  }
  add(0,0,.58,angle,1.39)
  const arms=2+Math.floor(3*rand())
  for(let j=0;j<arms;j++){
   let u=0,v=0,t=angle+j*2*Math.PI/arms+(rand()-.5)*1.2
   const steps=2+Math.floor(4*rand())+(j===0?1:0)
   for(let l=0;l<steps;l++){
    t+=(rand()-.5)*1.65
    u+=.335*Math.cos(t);v+=.335*Math.sin(t)
    add(u,v,(.485-.044*l)*(.75+.34*rand()),t,1.48)
   }
  }
 }
 a.rock=new Float64Array(n)
 const shelf=noise(18),rock=noise(28),weather2=noise(6),oceanHeat=noise(14),gyre=noise(7)
 const raw=new Float64Array(n),mount=new Float64Array(n)
 for(let i=0;i<n;i++){
  const x=(i%w+.5)/w,y=((i/w|0)+.5)/h,X=x+.032*nx(x,y)+.007*rough(x,y),Y=y+.061*ny(x,y)+.011*fine(x,y)
  let first=10,second=10,top=-9,next=-9
  for(const p of roots){
   const dx=wrap(X-p.x)*2/p.r,dy=(Y-p.y)/p.r
   if(dx*dx+dy*dy>16)continue
   let val=-8
   for(const b of p.pieces){
    const u=dx-b.u,v=dy-b.v
    const f=b.rr-u*u-v*v+(b.xx*u+b.xy*v)**2
    if(f>val)val=f
   }
   // Broad inland basin plus an open gulf between two spines.
   if(p===roots[0]&&c.count>1){
    const ca=Math.cos(p.angle),sa=Math.sin(p.angle),along=dx*ca+dy*sa,across=dy*ca-dx*sa
    const basin=(along+.19)**2+2.15*(across-.05)**2
    val=Math.min(val,3.9*basin-.19-.08*Math.sin(p.angle*5))
   }
   if(val>top){next=top;top=val}else if(val>next)next=val
  }
  for(let j=0;j<plates.length;j++){
   const d=Math.hypot(2*wrap(X-plates[j][0]),Y-plates[j][1])
   if(d<first){second=first;first=d;a.plate[i]=j}else if(d<second)second=d
  }
  mount[i]=Math.exp(-20*(second-first))*(1-.78*Math.abs(ridge(x,y)))
  const bay=Math.max(0,shelf(x,y)-.26)
  raw[i]=.52*top+.059*coast(x,y)+.021*rough(x,y)+.014*fine(x,y)-.18*Math.exp(-11*(top-next))-.192*bay
  a.rock[i]=rock(x,y)
 }
 const cut=raw.slice().sort()[Math.floor(n*c.sea/100)]
 for(const k of ['distance','pool','slope','inland'])a[k]=new Float64Array(n)
 const queue=[],z=a.height,D=a.down
 // Preenchimento de depressões por fronteira mínima. A fila contém índices de células.
 function push(j){
  let k=queue.length
  while(k){let p=(k-1)>>1;if(z[queue[p]]<=z[j])break;queue[k]=queue[p];k=p}
  queue[k]=j
 }
 function pop(){
  let top=queue[0],last=queue.pop(),k=0
  if(queue.length){
   while(k*2+1<queue.length){
    let p=k*2+1;if(p+1<queue.length&&z[queue[p+1]]<z[queue[p]])p++
    if(z[last]<=z[queue[p]])break
    queue[k]=queue[p];k=p
   }
   queue[k]=last
  }
  return top
 }
 D.fill(-2)
 for(let i=0;i<n;i++){
  const d=raw[i]-cut
  z[i]=d>0?(d*3150+Math.min(1,d*18)*mount[i]*4450)*c.relief/100:Math.tanh(d*1.8)*(3850+710*gyre((i%w+.5)/w,((i/w|0)+.5)/h))
  if(d<=0)D[i]=-1
 }
 function adj(i){const u=i%w;return [i-w,i+w,u?i-1:i+w-1,u===w-1?i-w+1:i+1]}
 // Repair shallow cuts only when a major fragment exceeds the requested count.
 // Search for nearby major fragments; never cross a deep strait.
 const labels=new Int32Array(n),work=new Int32Array(n),groups=[]
 for(let i=0;i<n;i++)if(z[i]>0&&!labels[i]){
  const id=groups.length+1;let head=0,tail=1
  labels[i]=id;work[0]=i
  while(head<tail)for(const j of adj(work[head++]))if(!labels[j]&&z[j]>0){labels[j]=id;work[tail++]=j}
  groups.push({id,cells:work.slice(0,tail)})
 }
 const main=groups.filter(g=>g.cells.length>=.005*n).sort((a,b)=>b.cells.length-a.cells.length)
 for(let iter=main.length;iter>c.count;iter--){
  const prev=new Int32Array(n),depth=new Uint8Array(n)
  let head=0,tail=0,from=-1,to=-1
  for(const g of main)for(const i of g.cells)work[tail++]=i
  while(head<tail&&from<0){
   const i=work[head++]
   for(const j of adj(i)){
    if(!(j>=0&&j<n)||labels[i]===labels[j])continue
    if(labels[j]&&main.some(g=>g.id===labels[j])&&depth[i]+depth[j]<=7){from=i;to=j;break}
    if(!labels[j]&&depth[i]<4&&z[j]>-510){
     labels[j]=labels[i];prev[j]=i;depth[j]=depth[i]+1;work[tail++]=j
    }
   }
  }
  if(from<0)break
  // Rerun component labelling after each join to account for third neighbours.
  for(let j of [from,to])while(depth[j]){
   z[j]=22+depth[j]*3;D[j]=-2
   for(const k of adj(j))if(z[k]<=0&&z[k]>-185){z[k]=7;D[k]=-2}
   j=prev[j]
  }
  labels.fill(0);main.length=0;let id=0
  for(let i=0;i<n;i++)if(z[i]>0&&!labels[i]){
   let start=0,end=1;work[0]=i;labels[i]=++id
   while(start<end)for(const j of adj(work[start++]))if(!labels[j]&&z[j]>0){labels[j]=id;work[end++]=j}
   if(end>=n*.005)main.push({id,cells:work.slice(0,end)})
  }
  if(main.length<=c.count)break
 }
 for(let i=0;i<n;i++)if(z[i]<=0&&adj(i).some(j=>z[j]>0))push(i)
 const order=[],base=z.slice()
 while(queue.length){
  let i=pop();order.push(i)
  for(let j of adj(i))if(D[j]===-2){D[j]=i;z[j]=Math.max(z[j],z[i]+.01);push(j)}
 }
 // Coastal distance on both sides and enclosed water components.
 const fifo=new Int32Array(n),dist=a.distance
 let head=0,tail=0
 for(let i=0;i<n;i++){
  a.pool[i]=z[i]-base[i]
  let slope=0,shore=false
  for(const j of adj(i))if(j>=0&&j<n){
   if((z[j]>0)!==(z[i]>0))shore=true
   slope=Math.max(slope,Math.abs(z[i]-z[j]))
  }
  a.slope[i]=slope
  if(shore){fifo[tail++]=i;dist[i]=1}
 }
 while(head<tail){
  const i=fifo[head++]
  for(const j of adj(i))if(dist[j]===0){fifo[tail++]=j;dist[j]=dist[i]+1}
 }
 const seen=new Uint8Array(n)
 for(let i=0;i<n;i++)if(z[i]<=0&&!seen[i]){
  head=0;tail=1;fifo[0]=i;seen[i]=1
  while(head<tail)for(const j of adj(fifo[head++]))if(z[j]<=0&&!seen[j]){fifo[tail++]=j;seen[j]=1}
  if(tail<n*.15)for(let j=0;j<tail;j++)a.inland[fifo[j]]=tail>=15?1:2
 }
 // Coastal gyres: differentiate a stream function with zero value at shores.
 const psi=new Float64Array(n),temp=a.temp,wet=new Float64Array(n)
 for(let i=0;i<n;i++){
  const x=(i%w+.5)/w,v=((i/w|0)+.5)/h,lat=2*v-1,t=Math.abs(lat),land=z[i]>0
  const drift=weather2(x,v),local=weather(x,v)
  const belt=-Math.cos(2*Math.PI*(t+.06*local))
  a.windX[i]=belt+.28*drift;a.windY[i]=.35*Math.sin(lat*10)+.52*local
  if(!land)psi[i]=Math.min(13,dist[i]-1)*(Math.sin(2*Math.PI*lat)+.62*drift+.52*gyre(x,v))*Math.min(1,(1-t)*12)
  temp[i]=28+c.heat-43*t**2.25+local*6+drift*7+oceanHeat(x,v)*5+gyre(x,v)*6+nx(x,v)*3+.001*Math.min(0,z[i])*.22-Math.max(0,z[i])*.0059
  wet[i]=1+.47*local+.29*coast(x,v)+.23*drift
 }
 const transport=temp.slice()
 for(let i=0;i<n;i++)if(z[i]<=0){
  const [up,dn,left,right]=adj(i)
  let u=((psi[dn]||0)-(psi[up]||0))/2,v=(psi[left]-psi[right])/2
  if(z[u<0?left:right]>0)u=0
  if(!(z[v<0?up:dn]<=0))v=0
  const speed=Math.max(1,Math.hypot(u,v))
  a.currentX[i]=u/speed;a.currentY[i]=v/speed
  transport[i]+=Math.sign(i-n/2)*v/speed*6
 }
 for(let y=0;y<h;y++){
  const v=(y+.5)/h,lat=2*v-1,t=Math.abs(lat),dir=t<.30||t>.69?-1:1
  let humidity=.5,marine=0
  for(let j=0;j<w*2;j++){
   const x=dir>0?j%w:w-1-j%w,i=y*w+x,u=(x+.5)/w,e=Math.max(z[i],0),sea=z[i]<=0
   const rise=Math.max(0,e-Math.max(0,z[y*w+(x-dir+w)%w]))
   if(sea){humidity+=.24*(1-humidity);marine=transport[i]-temp[i]}else marine*=.88
   const band=t+.087*weather(u,v)+.06*ny(u,v)
   const rain=humidity*(.58+1.42*Math.exp(-56*band*band)+.69*Math.exp(-32*(band-.55)**2)+Math.min(2.4,rise/340))
   if(!sea)humidity=Math.max(.06,humidity-Math.min(.31,rain*.018))
   if(j<w)continue
   temp[i]+=marine
   const mm=c.wet*11.6*rain*wet[i]*(1-.56*t**3)
   a.rain[i]=mm;a.flow[i]=sea?0:mm
   a.ice[i]=+(temp[i]<(sea?-5:-8))
  }
 }
 for(let j=order.length-1;j>=0;j--){let i=order[j];if(D[i]>=0)a.flow[D[i]]+=a.flow[i]}
 for(let i=0;i<n;i++)a.biome[i]=classify(a,i)
 a.ms=performance.now()-start
 return a
}
