const $=id=>document.getElementById(id),canvas=$('map')
const layers=['Geografia','Biomas','Altitude','Temperatura','Chuva','Rios','Ventos','Correntes','Gelo','Placas']
const sets=[{}, {count:1,sea:64},{count:18,sea:82},{heat:-14},{wet:23,heat:6},{sea:89,count:9},{heat:12,wet:155}]
const controls=[['sea','Oceano (%)',45,91],['count','Continentes',1,20],['heat','Ajuste térmico (°C)',-20,20],['wet','Chuva (%)',10,200],['relief','Relevo (%)',30,180]]
let current,ref,layer=0,zoom=1,tx=0,ty=0,drag,tests,batch=[]
const ignored=['173e60','b5e3ed','f0f9fc','aab2a0','386961','b6ae60','80ab61','397951','e7bd76','cc9f48','125844','927e70']
const ramps={2:['092741','20638a','73b7b2','628351','b5a36a','997559','fffafa'],3:['454484','75badf','eff2df','efbd64','bd4635'],4:['d9945c','e6d59f','94c8ac','348c99','223d71']}
function rgb(s){return [0,2,4].map(i=>parseInt(s.slice(i,i+2),16))}
const colors=palette.map(rgb),oldColors=colors
let highlight=-1
function scale(arr,v){v=Math.min(.99999,Math.max(0,v))*(arr.length-1);let i=v|0;return arr[i].map((x,k)=>x+(arr[i+1][k]-x)*(v-i))}
const scales={
 3:[[-40,-25,-15,-5,0,5,10,15,20,25,30,35,40],['422766','5951ab','357ac7','52c0de','d0f4f8','99d6b0','60ba80','b7d568','f0e682','ffbb54','f4773d','c23837','751e40']],
 4:[[0,100,250,500,750,1000,1500,2000,3000,4500],['975630','d89952','f0cf8a','ede5b5','b4d989','6fc188','289d98','2178a5','354799','582679']],
 7:[[-6,-3,-1,-.5,0,.5,1,3,6],['64eeff','3aacf6','3563bc','254575','132539','6f3b42','b84c36','ff8741','ffe77c']]
}
function tint(l,t){
 const limits=scales[l][0],values=heat[l];let k=1
 while(k<limits.length-1&&t>limits[k])k++
 const f=Math.max(0,Math.min(1,(t-limits[k-1])/(limits[k]-limits[k-1])))
 const a=values[k-1],b=values[k]
 return [a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f,a[2]+(b[2]-a[2])*f]
}
const heat=Object.fromEntries(Object.entries(scales).map(([k,v])=>[k,v[1].map(rgb)]))
const ocean=['091f36','113551','1c536e','38899b','7bbcb5'].map(rgb)
function render(a,l,target){
 const {w,h,height:z}=a,buf=document.createElement('canvas');buf.width=w;buf.height=h
 const ctx=buf.getContext('2d'),im=ctx.createImageData(w,h),ramp=ramps[l]?.map(rgb)
 for(let i=0;i<w*h;i++){
  const land=z[i]>0,x=i%w
  let col=(a.version==='wg-0.2'?oldColors:colors)[a.biome[i]],shade=1
  if(l===1&&highlight>=0&&a.version==='wg-0.3')col=a.biome[i]===highlight?[255,207,79]:land?[68,89,87]:[12,34,55]
  if(l===0){
   if(!land&&!a.ice[i])col=scale(ocean,1+z[i]/2400)
   if(land&&z[i]<42&&!a.ice[i])col=[217,204,154]
   if(land&&a.flow[i]>29000)col=[89,166,191]
   const d=z[i]-z[x?i-1:i+w-1]+z[i]-z[i>=w?i-w:i]
   shade=1+Math.max(-.36,Math.min(.24,d*w/(384*(land?1750:5200))))
  }
  if(l===2)col=scale(ramp,land?.5+z[i]/6800:.5+z[i]/6400)
  if(l===3)col=tint(l,a.temp[i])
  if(l===4)col=tint(l,a.rain[i])
  if(l===5)col=!land?[15,42,62]:a.flow[i]>20000?[93,202,241]:a.flow[i]>4800?[54,126,154]:[90,110,87]
  if(l===6||l===7||l===8)col=l===8&&a.ice[i]?[216,247,255]:land?[72,103,90]:[24,61,83]
  if(l===7){
   const speed=Math.hypot(a.currentX[i],a.currentY[i])
   col=land?[48,67,68]:a.anomaly?tint(7,a.anomaly[i]):[21,44,67]
   shade=land?1:.84+.16*speed
  }
  if([2,3,4,6,7,8,9].includes(l)){
   const L=x?i-1:i+w-1,R=x===w-1?i-w+1:i+1
   const up=i>=w?i-w:i,dn=i+w<w*h?i+w:i
   if(land){
    const dz=z[R]-z[L]+z[dn]-z[up]
    shade*=1+Math.max(-.18,Math.min(.18,dz*w/3000000))
    if(z[L]<=0||z[R]<=0||z[up]<=0||z[dn]<=0)col=l===7?[148,170,162]:[22,45,50]
   }else if(l===4)shade=.81
  }
  if(l===9)col=[0,2,4].map(t=>(land?149:79)+53*Math.sin(a.plate[i]*2.4+t))
  if(l===10)col=land===(ref.height[i]>0)?land?[108,130,113]:[18,48,69]:land?[115,238,184]:[252,144,92]
  for(let k=0;k<3;k++)im.data[i*4+k]=col[k]*shade
  im.data[i*4+3]=255
 }
 ctx.putImageData(im,0,0)
 const g=target.getContext('2d');g.imageSmoothingEnabled=l!==1&&l!==9&&l!==10;g.drawImage(buf,0,0,target.width,target.height)
 if(l===6||l===7){
  const unit=target.width/1152,step=Math.max(5,Math.round(11*w/384));g.strokeStyle='#bcf6ed';g.lineWidth=1.5*unit
  for(let y=step>>1;y<h;y+=step)for(let x=step>>1;x<w;x+=step){
   const i=x+w*y,k=l===6?'wind':'current',u=a[k+'X'][i],v=a[k+'Y'][i]
   if(Math.hypot(u,v)<.12)continue
   g.strokeStyle=l===7&&a.anomaly?(a.anomaly[i]>.5?'#fff1bc':a.anomaly[i]<-.5?'#cbfaff':'#9fb5c7'):'#d5fff2' 
   g.save();g.translate((x+.5)*target.width/w,(y+.5)*target.height/h);g.rotate(Math.atan2(v,u));g.scale(unit,unit)
   g.beginPath();g.moveTo(-8,0);g.lineTo(8,0);g.lineTo(3,4);g.moveTo(8,0);g.lineTo(3,-4);g.stroke();g.restore()
  }
 }
}
function legend(){
 let items=[
 [['143651','Oceano'],['7bbcb5','Costa'],['387443','Floresta mista'],['f5ce85','Deserto arenoso'],['b8e0f0','Gelo marinho'],['c5e6f2','Geleira']],
 names.map((v,i)=>[palette[i],v]),...[[2,['−3200','−2133','−1067','0','1133','2267','3400 m']],[3,['−35','−16','3','21','40 °C']],[4,['0','625','1250','1875','≥2500 mm']]].map(([n,t])=>t.map((v,i)=>[ramps[n][i],v])),
 [['365e67','Terra'],['367e9a','Afluente'],['5dcaf1','Fluxo alto']], [['bcf6ed','Vento predominante']], [['bcf6ed','Giros costeiros estimados']], [['d8f7ff','Gelo estimado']], [['889892','Uma cor por placa · oceano em tom escuro']], [['73eeb8','Terra nova'],['fc905c','Terra perdida'],['6c8271','Terra comum']]
 ][layer]
 if(scales[layer]){
  const [stops,cols]=scales[layer]
  items=stops.map((v,i)=>[cols[i],(layer===7&&v>0?'+':'')+v+(layer===4?' mm':' °C')])
 }
 $('note').textContent=({3:'Temperatura média anual estimada · em terra, inclui altitude. No mar, temperatura superficial.',4:'Chuva anual em escala não linear · o mar aparece em tom mais escuro. Linhas escuras delimitam a costa.',7:'Vermelho indica transporte de calor e azul indica resfriamento, em relação ao mar local sem advecção. Setas mostram a direção. |ΔT| ≤ 0,5 °C é neutro.'})[layer]||''
 if(layer===1)items=highlight<0?palette.map((k,i)=>[k,names[i]]).filter((_,i)=>totals[i]>0):[['ffcf4f',names[highlight]+' · '+totals[highlight]+' células']]
 $('legend').innerHTML=items.map(([k,v])=>'<span><i style="background:#'+k+'"></i>'+v+'</span>').join('')
}
let totals=[],cached=null,previousMap,checks
function update(){
 const a=current
 totals=Array(names.length).fill(0);for(const v of a.biome)totals[v]++
 if(canvas.width!==a.w||canvas.height!==a.h){canvas.width=a.w;canvas.height=a.h}
 render(a,layer,canvas);legend()
 if(cached!==a){previousMap=legacy(a.c);checks=check(a).concat(audit(a),thermalTests(a));cached=a}
 const old=previousMap,view=layer===10?0:layer
 render(old,view,$('oldMap'))
 const keep=highlight;highlight=-1;render(a,view,$('newMap'));highlight=keep
 const v=metrics(a),u=metrics(old)
 $('vers').textContent=(view===7?'A 0.2 só mostra direção. ':'')+'Mesma seed '+a.c.seed+' · '+layers[view]+' · '+u.masses+' → '+v.masses+' massas · gelo no mar '+u.ice.toFixed(1)+'% → '+v.ice.toFixed(1)+'% do planeta'
 $('inventory').innerHTML=catalog.map(([group,list])=>'<tr><td colspan="3" class="tag">'+group+'</td></tr>'+list.split('|').map(name=>{
  const i=names.indexOf(name)
  return '<tr><td><i style="background:#'+palette[i]+'"></i>'+name+'</td><td>'+totals[i]+' células</td><td>'+(100*totals[i]/a.height.length).toFixed(3)+'%</td></tr>'
 }).join('')).join('')
 $('classes').textContent='Classes presentes · '+v.classes+' de 51 · áreas em relação ao mapa inteiro'
 $('filter').value=highlight
 
 $('title').textContent=layers[layer]||'Diferenças'
 $('subtitle').textContent=' · Seed '+a.c.seed+' · '+a.w+' × '+a.h
 ;[...$('layers').children].forEach((b,i)=>b.classList.toggle('active',i===layer))
 $('info').textContent='Passe o cursor sobre o mapa para inspecionar uma célula.'
 tests=checks
 const ok=tests.filter(t=>t.ok).length
 $('stats').innerHTML=[['Oceano',tests[1].value],['Massas / meta',tests[2].value],['Gelo polar',tests[4].value],['Geração',tests[10].value],['Testes locais',ok+' / '+tests.length]].map(([t,v])=>'<div><small>'+t+'</small><strong>'+v+'</strong></div>').join('')
 $('summary').textContent='Validação do atlas · '+ok+' de '+tests.length+' critérios atendidos'
 $('results').innerHTML=tests.map(t=>'<tr><td>'+t.id+'</td><td>'+t.label+'</td><td>'+t.value+'</td><td class="'+(t.ok?'ok':'bad')+'">'+(t.ok?'Passou':'Falhou')+'</td></tr>').join('')
 if(ref)$('comparison').textContent='Referência '+ref.c.seed+' · '+(100*compare(a,ref).change).toFixed(1)+'% de terra divergente'
}
$('todo').innerHTML=pending.map(([id,t])=>'<tr><td>'+id+'</td><td>'+t+'</td></tr>').join('')
layers.forEach((l,i)=>{const b=document.createElement('button');b.textContent=l;b.onclick=()=>{layer=i;highlight=-1;update()};$('layers').append(b)})
for(const [k,label,min,max] of controls){
 $('params').insertAdjacentHTML('beforeend','<div><label for="'+k+'">'+label+'<output id="'+k+'V"></output></label><input type="range" min="'+min+'" max="'+max+'" id="'+k+'"></div>')
 $(k).oninput=()=>{$(k+'V').textContent=$(k).value;$('preset').selectedIndex=7;$('msg').textContent='Clique em Gerar planeta para aplicar.'}
}
function config(c){$('seed').value=c.seed;for(const [k] of controls)$(k+'V').textContent=$(k).value=c[k]}
function read(){return Object.fromEntries(Object.keys(defaults).map(k=>[k,+$(k).value]))}
function run(){
 if(!$('seed').value||!$('seed').checkValidity())return $('msg').textContent='Use uma seed inteira entre 0 e 4294967295.'
 const w=Number($('resolution').value)
 if(ref&&ref.w!==w){ref=null;$('diff').disabled=true;$('comparison').textContent='Referência removida por mudança de resolução.';if(layer===10)layer=0}
 current=generate(read(),w);$('msg').textContent='';update()
}
$('preset').onchange=()=>{let p=sets[$('preset').selectedIndex];if(p){config({...defaults,...p,seed:+$('seed').value});run()}}
$('random').onclick=()=>{$('seed').value=Math.floor(Math.random()*4294967296);run()}
$('draw').onclick=run
$('pin').onclick=()=>{ref=current;$('diff').disabled=false;update()}
$('diff').onclick=()=>{layer=10;update()}
function save(url,name){let b=document.createElement('a');b.href=url;b.download='WG-'+current.c.seed+'-'+name;b.click()}
function exportData(obj,name){const url=URL.createObjectURL(new Blob([JSON.stringify(obj,(_,v)=>ArrayBuffer.isView(v)?Array.from(v):v)],{type:'application/json'}));save(url,name+'.json');setTimeout(()=>URL.revokeObjectURL(url),5000)}
$('png').onclick=()=>save(canvas.toDataURL(),$('title').textContent+'.png')
$('json').onclick=()=>{
 if(current.w===1536){$('msg').textContent='Para alta resolução use o formato WGA. O JSON é limitado a 768 × 384.';return}
 exportData(current,'atlas')
}
$('mod').onclick=async()=>{const a=current;try{const blob=await compressedAtlas(a);const url=URL.createObjectURL(blob);const b=document.createElement('a');b.href=url;b.download='WG-'+a.c.seed+'-active.wga.gz';b.click();setTimeout(()=>URL.revokeObjectURL(url),5000)}catch(e){$('msg').textContent='Não foi possível compactar o atlas: '+e.message}}
$('report').onclick=()=>exportData({version:current.version,config:current.c,tests,pending,batch},'relatorio')
$('load').onclick=()=>$('file').click()
$('file').onchange=async()=>{
 try{
  let f=$('file').files[0];if(f.size>142000000)throw Error()
  let a=JSON.parse(await f.text())
  if(a.version!=='wg-0.3'||![384,768].includes(a.w)||a.h!==a.w/2||!fields.every(k=>Array.isArray(a[k]))||!Object.keys(defaults).every(k=>Number.isInteger(a.c[k]))||controls.some(([k,l,min,max])=>a.c[k]<min||a.c[k]>max)||a.c.seed<0||a.c.seed>4294967295||!Number.isFinite(a.ms)||!check(a)[0].ok||!check(a)[8].ok)throw Error()
  ref=null;$('diff').disabled=true;layer=0;$('resolution').value=a.w;current=a;config(a.c);$('preset').selectedIndex=7;update();$('msg').textContent='Atlas importado. Tempo registrado na origem.'
 }catch{$('msg').textContent='Arquivo inválido ou versão incompatível.'}
 $('file').value=''
}
function transform(){
 const r=$('box').getBoundingClientRect()
 tx=Math.min(0,Math.max(r.width*(1-zoom),tx));ty=Math.min(0,Math.max(r.height*(1-zoom),ty))
 canvas.style.transform='translate('+tx+'px,'+ty+'px) scale('+zoom+')';$('reset').textContent=zoom+'×'
}
function scaleMap(z){let r=$('box').getBoundingClientRect();tx=(tx-r.width/2)*z/zoom+r.width/2;ty=(ty-r.height/2)*z/zoom+r.height/2;zoom=z;transform()}
$('plus').onclick=()=>scaleMap(Math.min(8,zoom*2));$('minus').onclick=()=>scaleMap(Math.max(1,zoom/2));$('reset').onclick=()=>scaleMap(1)
canvas.onpointerdown=e=>{drag=[e.clientX-tx,e.clientY-ty];canvas.setPointerCapture(e.pointerId)}
canvas.onlostpointercapture=()=>drag=null
canvas.onpointermove=e=>{
 if(drag){tx=e.clientX-drag[0];ty=e.clientY-drag[1];transform()}
 const r=canvas.getBoundingClientRect(),x=Math.floor((e.clientX-r.left)/r.width*current.w),y=Math.floor((e.clientY-r.top)/r.height*current.h),i=y*current.w+x,a=current
 if(x>=0&&x<a.w&&y>=0&&y<a.h)$('info').textContent=[x+', '+y,names[a.biome[i]],Math.round(a.height[i])+' m',a.temp[i].toFixed(1)+' °C',Math.round(a.rain[i])+' mm/ano',a.height[i]>0?'Placa '+a.plate[i]:((a.anomaly[i]>.5?'Quente':a.anomaly[i]<-.5?'Fria':'Neutra')+' Δ '+a.anomaly[i].toFixed(1)+' °C')].join(' · ')
}
$('batch').onclick=()=>many(20)
$('hundred').onclick=()=>many(100)
async function many(amount){
 $('hundred').disabled=true;
 const cfg={...current.c};$('batch').disabled=true;$('grid').replaceChildren();batch=[]
 let previous
 try{for(let j=0;j<amount;j++){
  const a=generate({...cfg,seed:(cfg.seed+j)>>>0}),b=document.createElement('button'),img=document.createElement('canvas')
  img.width=384;img.height=192;render(a,0,img)
  const t=check(a).concat(audit(a),thermalTests(a)),c=a.c;batch.push({config:c,tests:t,metrics:metrics(a),change:previous?compare(previous,a).change:null});previous=a
  b.innerHTML='<img alt="Planeta" src="'+img.toDataURL()+'">Seed '+c.seed+' · '+t[2].value+' massas · '+t.filter(r=>r.ok).length+'/'+t.length
  b.onclick=()=>{$('resolution').value=384;config(c);$('preset').selectedIndex=7;layer=0;highlight=-1;run();scaleMap(1);scrollTo(0,0)}
  $('grid').append(b);$('msg').textContent=(j+1)+' / '+amount+' · clique em uma miniatura para explorar.'
  await new Promise(r=>setTimeout(r,10))
 }}finally{$('batch').disabled=false;$('hundred').disabled=false}
}
$('filter').innerHTML='<option value="-1">Todos os biomas</option>'+catalog.map(([g,l])=>'<optgroup label="'+g+'">'+l.split('|').map(t=>'<option value="'+names.indexOf(t)+'">'+t+'</option>').join('')+'</optgroup>').join('')
$('filter').onchange=()=>{highlight=+$('filter').value;layer=1;update()}
$('resolution').onchange=()=>{scaleMap(1);run()}
config(defaults);run()
