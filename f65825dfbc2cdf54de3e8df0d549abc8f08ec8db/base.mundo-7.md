# Teste de mundo

- Resultado: OK
- Pack base, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 60s
- Linha de carga: Done (9.890s)!
- Erros no log: 0
- Avisos no log: 23
- Seed 7: "3175520986447038219"
- Pré-geração: ok. Raio de 1536 blocos em volta de [-96, 256]
- Chunks novos: 37200, em 2921s. Ritmo: 12.7 chunks por segundo
- Tamanho da pasta de regiões: 390 MB
- Mapa: ok

## Primeiros erros

```
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to -96, 256.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at -96, 256 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.232 ms/tick)
The End: 20.000 TPS (0.005 ms/tick)
The Nether: 20.000 TPS (0.003 ms/tick)
Overall: 20.000 TPS (0.252 ms/tick)

```

## Medidas: Pack base, seed 7

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em -96, 256
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 1303 blocos pelo curso, de -37, 511 a -491, 1183. Largura mediana 35. Desnível 0. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | não |
| Campo longo | 48% das amostras em campo plano, numa reta de 1500 blocos de 142, -16 a -432, 1370 | 80% em 1.500 blocos | não |
| Travessia | 0% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.0 a cada 1.000 blocos. Com água larga: 100% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 74.1% da área. Mar: 63.0%. Água doce: 6.5% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 0.01% |
| Bioma de rio | 4.14%, maior trecho 1066 blocos |
| Terra plana | 52.2% da terra |
| Maior área plana contínua | 770 blocos de ponta a ponta |
| Bioma de campo | 19.2% da terra |
| Maior campo plano contínuo | 568 blocos de ponta a ponta |
| Altura do chão | mínima -5, média 78.3, 95% abaixo de 126, máxima 182 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1303 | 811 | 35 | 0 | 0 | 59% |
| 2 | 1199 | 559 | 31 | 0 | 0 | 64% |
| 3 | 689 | 567 | 49 | 0 | 0 | 74% |
| 4 | 655 | 500 | 43 | 0 | 0 | 36% |
| 5 | 578 | 390 | 32 | 0 | 0 | 33% |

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
