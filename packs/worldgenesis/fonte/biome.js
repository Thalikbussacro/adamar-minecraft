// ID, grupo e símbolo cartográfico estáveis em wg-0.2.
const catalog=[
 ['Polar','Calota polar|Deserto polar|Geleira|Tundra','ffffff e2e6ec c5e6f2 a8af9a'],
 ['Subpolar','Taiga|Floresta boreal|Tundra arbustiva','3c6861 254f47 899e80'],
 ['Temperado','Floresta decídua|Floresta mista|Floresta de coníferas|Pradaria','598e43 387443 296156 98b961'],
 ['Mediterrâneo','Bosque mediterrâneo|Matagal seco','919c4a b5af6a'],
 ['Continental','Estepe fria|Estepe quente|Campos secos','bdaf7a cda650 d8c574'],
 ['Árido','Deserto arenoso|Deserto rochoso|Deserto frio|Semideserto','f5ce85 b5835a d2c4a6 e4b36a'],
 ['Tropical','Selva|Floresta tropical sazonal|Savana|Floresta seca','0c5740 188346 c4ad4e 82903f'],
 ['Altitude','Floresta montana|Campo alpino|Pico rochoso|Pico nevado','255943 9aab83 87776f eaf5ff'],
 ['Úmido','Pântano|Brejo|Turfeira|Manguezal','446e51 72a478 675a4a 116c62'],
 ['Costa','Praia|Costa rochosa|Falésia|Dunas|Estuário','efdb9a 887d73 615556 e4bf74 60a89e'],
 ['Marinho','Oceano tropical|Oceano temperado|Oceano frio|Oceano congelado|Oceano profundo|Recife','1a6885 24567b 365979 b8e0f0 103652 49c4b5'],
 ['Fluvial','Rio|Lago|Delta|Planície de inundação','429edd 4886bc 62aa82 7dba71'],
 ['Geológico','Região vulcânica|Terreno cárstico|Salina','8b4c39 749b8a e8ddcd'],
 ['Interior','Mar interior','387496']
]
const names=catalog.flatMap(row=>row[1].split('|')),palette=catalog.flatMap(row=>row[2].split(' '))
const forests=new Set([4,5,7,8,9,11,20,21,23,24,31])
function classify(a,i){
 const t=a.temp[i],p=a.rain[i],z=a.height[i],r=a.flow[i],s=a.slope[i],coast=a.distance[i]===1,g=a.rock[i],pool=a.pool[i]
 if(z<=0){
  if(a.ice[i])return 40
  if(a.inland[i])return a.inland[i]===1?50:44
  if(t>22&&z>-85&&g>.01&&r<4500)return 42
  return z< -1600?41:t>=21?37:t>=9?38:39
 }
 if(a.ice[i])return z>1900?2:0
 if(z>2600||z>1550&&t<2)return t<.5?27:26
 if(z>1000&&g>.62&&s>100)return 47
 if(t< -3&&p<240)return 1
 if(pool>32)return p<270&&t>8?49:44
 if(coast&&r>12500)return s<95&&p>520?45:36
 if(r>32000)return 43
 if(t<1)return 3
 if(coast&&z<210){
  if(t>21&&p>1250&&s<85)return 31
  return s>190?34:s>95?33:p<410?35:32
 }
 if(z>1450)return t<7?25:p>590?24:26
 if(r>10000&&s<85)return 46 // floodplain
 if(s<65&&p>920&&(pool>1||r>4500))return t<9?30:p>1650?28:29
 if(g<-.53&&p>850&&s>50)return 48
 if(t<6)return p<420?6:p<790?4:5
 if(p<215)return t<12?18:s>83?17:16
 if(p<335)return 19
 if(p<575)return t<13?13:t>21?14:15
 if(t>21)return p>1760?20:p>1100?21:p>850?23:22
 if(t>14&&a.distance[i]<14*a.w/384&&p<910)return p>745?11:12
 if(p<775)return 10
 return t<10?9:t<15?8:7
}
