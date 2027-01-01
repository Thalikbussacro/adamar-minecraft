# Teste de mundo

- Resultado: OK
- Pack base, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 7: "3175520986447038219"
- Pré-geração: ok. Raio de 1536 blocos em volta de [-96, 256]
- Chunks novos: 37200, em 2921s. Ritmo: 12.7 chunks por segundo
- Tamanho da pasta de regiões: 390 MB
- Mapa: ok

## Medidas: Pack base, seed 7

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em -96, 256
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 1231 blocos pelo leito sem a água subir, da nascente em -37, 511 à foz em -469, 1228. Largura mediana 34. Desce 0 blocos | 3.000 blocos, sem subir morro | não |
| Campo longo | 48% das amostras em campo plano, numa reta de 1500 blocos de 142, -16 a -432, 1370 | 80% em 1.500 blocos | não |
| Travessia | 0% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.0 a cada 1.000 blocos. Com água larga: 100% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 74.1% da área. Mar: 67.8%. Água doce: 4.15% |
| Cursos de água doce com mais de 1.000 blocos | 1 |
| Água acima do nível do mar | 0.01% |
| Bioma de rio | 4.14%, maior trecho 1066 blocos |
| Terra plana | 52.2% da terra |
| Maior área plana contínua | 770 blocos de ponta a ponta |
| Bioma de campo | 19.2% da terra |
| Maior campo plano contínuo | 568 blocos de ponta a ponta |
| Altura do chão | mínima -5, média 78.3, 95% abaixo de 126, máxima 182 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 1231 | 837 | 34 | 0 | 64% |
| 2 | 902 | 313 | 31 | 0 | 54% |
| 3 | 578 | 390 | 33 | 0 | 37% |
| 4 | 506 | 113 | 44 | 0 | 50% |
| 5 | 479 | 442 | 47 | 0 | 81% |

### Estruturas

mina abandonada: 122, ruína submersa: 70, naufrágio: 44, câmaras de desafio: 33, tesouro enterrado: 24, portal em ruínas: 23, monumento oceânico: 8, cidade ancestral: 4, ruínas de trilha: 2, templo da selva: 2, mansão da floresta: 1

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:ocean` | 21.1% | `#2846a0` |
| `minecraft:lukewarm_ocean` | 16.0% | `#3264b4` |
| `minecraft:deep_lukewarm_ocean` | 12.7% | `#244e96` |
| `minecraft:deep_ocean` | 11.2% | `#1c3282` |
| `minecraft:beach` | 4.7% | `#ece0aa` |
| `minecraft:forest` | 4.5% | `#3c8232` |
| `minecraft:plains` | 4.3% | `#96c85a` |
| `minecraft:river` | 4.1% | `#5a96e6` |
| `minecraft:old_growth_birch_forest` | 3.4% | `#78aa64` |
| `minecraft:dark_forest` | 2.9% | `#285424` |
| `minecraft:bamboo_jungle` | 2.5% | `#6eb428` |
| `minecraft:cold_ocean` | 2.1% | `#3c5aaa` |

### Blocos sem cor definida

`minecraft:azalea` (38), `minecraft:flowering_azalea` (16), `minecraft:polished_granite` (8), `minecraft:suspicious_gravel` (7), `minecraft:gold_block` (6), `minecraft:crying_obsidian` (3)

### Imagens

![mapa](base.mundo-7/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](base.mundo-7/analise.jpg)

![biomas](base.mundo-7/biomas.png)
