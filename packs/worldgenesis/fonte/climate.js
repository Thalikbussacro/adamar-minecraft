// Annual two-dimensional transport. All lateral neighbours wrap in longitude.
function climate(a,weather,weather2,gyre,oceanHeat,coast,oceanTransport=true){
 const {w,h,height:z,temp,rain,currentX:u,currentY:v,windX:wx,windY:wy,distance,c}=a,n=w*h,r=w/384
 const plane=()=>new Float32Array(n),base=plane(),psi=plane(),evap=plane(),lift=plane(),source=plane()
 let A=plane(),B=plane()
 for(let i=0;i<n;i++){
  const x=(i%w+.5)/w,y=((i/w|0)+.5)/h,lat=2*y-1,t=Math.abs(lat)
  const broad=weather2(x,y),mid=weather(x,y),meander=gyre(x,y),finer=oceanHeat(x,y)
  const phase=lat+.078*mid+.063*meander+.025*finer
  wx[i]=-Math.cos(2.65*Math.PI*phase)+.29*broad
  wy[i]=-.47*Math.sin(3.1*Math.PI*phase)+.5*mid+.26*finer
  const d=Math.min(1,distance[i]/(28*r))
  // Heat budget at sea level. No seafloor depth term.
  base[i]=28+c.heat-45*t**2.18+mid*3.4+broad*7.25+meander*4.3+finer*1.7+(z[i]>0?1:.45)*(broad*2.5+meander*1.5)
  if(z[i]<=0){
   const scale=1-Math.exp(-(distance[i]-1)/(15*r))
   psi[i]=scale*17*r*(Math.sin(2*Math.PI*lat+.75*meander)+.48*broad+.24*finer)*Math.min(1,(1-t)*12)
  }else base[i]+=d*(4.5-14*t*t)
  source[i]=(.45+1.02*Math.exp(-43*phase*phase)+.46*Math.exp(-44*(Math.abs(phase)-.59)**2))*(1+.24*mid+.21*meander+.17*finer+.11*coast(x,y))
 }
 const left=i=>i%w?i-1:i+w-1,right=i=>i%w===w-1?i-w+1:i+1
 const up=i=>i<w?i:i-w,down=i=>i>=n-w?i:i+w
 for(let i=0;i<n;i++)if(z[i]<=0&&!a.inland[i]){
  let dx=(psi[down(i)]-psi[up(i)])*.5,dy=(psi[left(i)]-psi[right(i)])*.5
  if(z[dx>0?right(i):left(i)]>0)dx=0
  if(z[dy>0?down(i):up(i)]>0||i<w&&dy<0||i>=n-w&&dy>0)dy=0
  const m=Math.max(1,Math.hypot(dx,dy))
  u[i]=dx/m;v[i]=dy/m
 }
 // Upwind stencil, no import from dry cells in ocean pass.
 const ix=new Int32Array(n),iy=new Int32Array(n),fx=plane(),fy=plane()
 function stencil(dx,dy,ocean){
  for(let i=0;i<n;i++){
   const j=dx[i]>0?left(i):right(i),k=dy[i]>0?up(i):down(i)
   const q=.94/Math.max(1,Math.abs(dx[i])+Math.abs(dy[i]))
   ix[i]=j;iy[i]=k
   fx[i]=ocean&&z[j]>0?0:q*Math.abs(dx[i])
   fy[i]=ocean&&z[k]>0?0:q*Math.abs(dy[i])
  }
 }
 stencil(u,v,true)
 A.set(base)
 for(let pass=0;pass<(oceanTransport?32*r:0);pass++){
  for(let i=0;i<n;i++)if(z[i]<=0){
   const p=A[i],adv=p+fx[i]*(A[ix[i]]-p)+fy[i]*(A[iy[i]]-p)
   B[i]=adv+(base[i]-adv)*(.035/r)
  }
  ;[A,B]=[B,A]
 }
 for(let i=0;i<n;i++){
  a.anomaly[i]=z[i]>0?0:A[i]-base[i]
  A[i]=a.anomaly[i]
 }
 stencil(wx,wy,false)
 for(let pass=0;pass<27*r;pass++){
  for(let i=0;i<n;i++){
   const p=A[i]
   B[i]=z[i]<=0?a.anomaly[i]:(p+fx[i]*(A[ix[i]]-p)+fy[i]*(A[iy[i]]-p))*(1-.09/r)
  }
  ;[A,B]=[B,A]
 }
 for(let i=0;i<n;i++){
  temp[i]=base[i]+A[i]-Math.max(0,z[i])*.0059
  source[i]*=Math.min(1.3,Math.max(.68,1+A[i]*.065))
  a.ice[i]=+(temp[i]<(z[i]<=0?-5:-8))
  evap[i]=Math.max(.16,Math.min(1.14,.74+.014*temp[i]))
  const rise=(Math.max(0,z[i])-Math.max(0,z[ix[i]]))*fx[i]+(Math.max(0,z[i])-Math.max(0,z[iy[i]]))*fy[i]
  lift[i]=Math.min(1.4,Math.max(-.29,rise*r/460))
 }
 // Evaporation, advection and condensation. Retain a moisture floor for local recycling.
 A.set(evap)
 for(let pass=0;pass<68*r;pass++){
  for(let i=0;i<n;i++){
   let m=A[i]+fx[i]*(A[ix[i]]-A[i])+fy[i]*(A[iy[i]]-A[i])
   m+=(evap[i]-m)*(z[i]<=0?.23:.007)/r
   const rate=Math.max(.09,source[i]+lift[i])
   B[i]=m*(1-.021*rate/r)
  }
  ;[A,B]=[B,A]
 }
 for(let i=0;i<n;i++)rain[i]=c.wet*16.8*A[i]*Math.max(.09,source[i]+lift[i])
 // Diffuse only over a short neighbourhood, preserving coastal contrast.
 for(let pass=0;pass<r;pass++){
  for(let i=0;i<n;i++)B[i]=.5*rain[i]+.125*(rain[left(i)]+rain[right(i)]+rain[up(i)]+rain[down(i)])
  rain.set(B)
 }
 for(let i=0;i<n;i++)a.flow[i]=z[i]>0?rain[i]/(r*r):0
}
