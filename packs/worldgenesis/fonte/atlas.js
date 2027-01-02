function origin(a){
 let best=-1e9,index=0
 for(let i=0;i<a.height.length;i++)if(a.height[i]>0){
  const score=Math.min(10,a.distance[i]*384/a.w)-Math.abs(a.temp[i]-16)/5-a.slope[i]/120-a.height[i]/500-Math.abs(i%a.w/a.w-.5)*5-Math.abs((i/a.w|0)/a.h-.5)*10-a.pool[i]/20
  if(score>best){index=i;best=score}
 }
 return index
}
function atlas(a){
 const data=new Uint8Array(28+a.w*a.h*12),view=new DataView(data.buffer),o=origin(a)
 ;[0x57474133,a.w,a.h,a.c.seed,o%a.w,o/a.w|0].forEach((x,i)=>view.setUint32(i*4,x))
 let cursor=24
 for(let i=0;i<a.height.length;i++){
  for(let v of [a.height[i]>0?Math.max(1,a.height[i]):Math.min(-1,a.height[i]),a.temp[i]*100,a.rain[i],a.currentX[i]*100,a.currentY[i]*100,a.anomaly[i]*100]){
   if(!Number.isFinite(v))throw Error('Campo inválido')
   view.setInt16(cursor,Math.max(-32768,Math.min(32767,Math.round(v))));cursor+=2
  }
 }
 const table=Uint32Array.from({length:256},(_,x)=>{for(let i=0;i<8;i++)x=x&1?0xedb88320^(x>>>1):x>>>1;return x})
 let crc=-1
 for(let i=0;i<cursor;i++)crc=(crc>>>8)^table[(crc^data[i])&255]
 view.setUint32(cursor,~crc)
 return data
}

// Browser and Node share the exact WGA3 gzip exporter.
async function compressedAtlas(a){
 const stream=new Blob([atlas(a)]).stream().pipeThrough(new CompressionStream("gzip"));
 return new Response(stream).blob();
}
