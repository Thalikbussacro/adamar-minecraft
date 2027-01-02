// Contrato independente do gerador. Uma amostra por célula, do norte ao sul.
const fields=['height','temp','rain','windX','windY','currentX','currentY','flow','down','biome','ice','plate','anomaly']
const pending=[
 ['G01','Relevo local • comparar a costa do atlas com 1.000 colunas do UltraTerraForged, excluindo a faixa costeira de uma célula. Proposta ≥95% de acordo.'],
 ['G02','Rios • percorrer a rede no mundo e conferir foz, pontes e margens com Streams Reflowing. Sem degraus ascendentes em água corrente.'],
 ['G03','Exotic Worlds • cruzar a emenda nos dois sentidos, a pé e de barco. Conferir altura, bioma, estruturas e entidades.'],
 ['G04','Biomas • conferir IDs reais e tags no servidor, incluindo biomas de terceiros, exclusões e fallback.'],
 ['G05','Clima mensal • comparar 12 meses nos dois hemisférios com Serene Seasons e Cold Sweat. Inverter máximas e mínimas, testar extremos e congelamento.'],
 ['G06','Correntes • comparar deslocamento do barco e objetos com e sem corrente. Verificar advecção de calor costeiro.'],
 ['G07','Criação • alterar seed e preset, selecionar spawn, entrar e reabrir. Conferir seed, posição segura e versão do atlas.'],
 ['G08','Tempo • medir 20 partidas frias em máquina documentada. Metas propostas de p95 até 15 s para atlas final e 30 s para entrar.'],
 ['G09','Horizonte • comparar costa e relevo real com LOD do Distant Horizons antes e depois de explorar. Repetir com Iris e shader.'],
 ['G10','Servidor • conferir igualdade de atlas entre cliente, servidor, reinício e geração em ordem diferente. Rejeitar versão incompatível.'],
 ['G11','Geologia • validar colisão, subducção, riftes, vulcões e minérios contra mapas de referência sintéticos.'],
 ['G12','Hidrologia • comparar bacias, volume, lagos e deltas com casos conhecidos. Testar seca e chuva artificial.'],
 ['G13','Topologia • validar toro opcional com norte e sul periódicos e cilindro com polos separados.'],
 ['G14','Interface e API • verificar integração NeoForge, contrato Java, presets JSON, migração de saves e outro adaptador.'],
 ['G15','Ecologia • conferir influência de altitude, correntes e sombra de chuva com ensaios A/B em relevo fixo.'],
 ['G16','Conteúdo • revisar manualmente os 20 mapas, corredores de navegação, formas repetidas, escalas de estepes e rios no jogo.']
]
function check(a){
 const {w,h,c}=a,n=w*h, rows=[]
 function test(id,label,ok,value){rows.push({id,label,ok:!!ok,value:String(value)})}
 const valid=Number.isInteger(w)&&Number.isInteger(h)&&w>=16&&h>=8&&n<=2000000&&c&&Number.isFinite(c.sea)&&Number.isInteger(c.count)&&fields.every(k=>a[k]?.length===n&&a[k].every(Number.isFinite))
 test('A01','Dimensões e campos finitos',valid,valid?w+' × '+h:'atlas inválido')
 if(!valid)return rows
 let land=0,wet=0,bad=0,polar=0,ice=0,eq=0,ne=0,ends=0,step=0,seam=0,north=0,south=0
 const seen=new Uint8Array(n),size=[],q=new Int32Array(n),dx=(i,j)=>Math.min(Math.abs(i%w-j%w),w-Math.abs(i%w-j%w))
 for(let i=0;i<n;i++){
  const x=i%w,y=i/w|0,z=a.height[i],d=a.down[i],lat=Math.abs((y+.5)/h*2-1)
  if(z>0)land++
  if(a.rain[i]<0||a.flow[i]<0||![0,1].includes(a.ice[i])||!Number.isInteger(a.biome[i])||a.biome[i]<0||a.biome[i]>(a.version==='wg-0.3'?50:11)||!Number.isInteger(a.plate[i])||a.plate[i]<0)bad++
  if(lat>.85){polar++;ice+=a.ice[i];if(a.ice[i])y<h/2?north++:south++}
  if(lat<.15){eq+=a.temp[i];ne++}
  if(z>0&&(a.currentX[i]||a.currentY[i]))wet++
  if(z<=0?d!==-1:(!Number.isInteger(d)||d<0||d>=n||dx(i,d)+Math.abs(y-(d/w|0))!==1||a.height[d]>=z||a.flow[d]+.01<a.flow[i]))ends++
  if(x)step+=Math.abs(z-a.height[i-1]);else seam+=Math.abs(z-a.height[i+w-1])
  if(z<=0||seen[i])continue
  let head=0,tail=1;q[0]=i;seen[i]=1
  while(head<tail){
   const j=q[head++],u=j%w
   for(const k of [j-w,j+w,u?j-1:j+w-1,u===w-1?j-w+1:j+1])if(k>=0&&k<n&&!seen[k]&&a.height[k]>0){seen[k]=1;q[tail++]=k}
  }
  if(tail>=n*.005)size.push(tail)
 }
 size.sort((x,y)=>y-x)
 const sea=100*(1-land/n),ratio=size.length>1?size[0]/size.at(-1):0,edge=seam*(w-1)/Math.max(step,1e-9)
 test('A02','Oceano • alvo ±1 ponto percentual',Math.abs(sea-c.sea)<=1,sea.toFixed(1)+'%')
 test('A03','Massas ≥0,5% do mapa • alvo ±1',size.length>0&&Math.abs(size.length-c.count)<=1,size.length+' / '+c.count)
 test('A04','Maior / menor massa ≥2',ratio>=2,ratio.toFixed(1)+'×')
 test('A05','Gelo nos dois polos • cobertura conjunta ≥40%',north&&south&&ice>=polar*.4,Math.round(100*ice/polar)+'%')
 test('A06','Equador mais quente que ambos os extremos',eq/ne>Math.max(...[0,n-w].map(j=>a.temp.slice(j,j+w).reduce((s,t)=>s+t,0)/w)),(eq/ne).toFixed(1)+' °C')
 test('A07','Drenagem vizinha, descendente e sem perda',!ends,ends+' erros')
 test('A08','Correntes apenas no mar',!wet,wet+' erros')
 test('A09','Domínios de chuva, fluxo, gelo, bioma e placa',!bad,bad+' erros')
 test('A10','Salto médio na emenda ≤3× o interior',edge<=3,edge.toFixed(2)+'×')
 test('A11','Prévia em até 2 segundos',a.ms>=0&&a.ms<=2000,Math.round(a.ms)+' ms')
 return rows
}
function compare(a,b){
 if(a.w!==b.w||a.h!==b.h)throw Error('Resoluções diferentes')
 let diff=0,union=0,identical=true
 for(let i=0;i<a.height.length;i++){const x=a.height[i]>0,y=b.height[i]>0;diff+=x!==y;union+=x||y}
 for(const k of fields)if(a[k].some((v,i)=>v!==b[k][i]))identical=false
 return {identical,change:diff/Math.max(1,union)}
}
