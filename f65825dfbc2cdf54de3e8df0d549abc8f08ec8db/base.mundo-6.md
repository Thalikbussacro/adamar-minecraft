# Teste de mundo

- Resultado: OK
- Pack base, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 60s
- Linha de carga: Done (9.491s)!
- Erros no log: 0
- Avisos no log: 24
- Seed 6: "-909157733281446612"
- Pré-geração: ok. Raio de 1536 blocos em volta de [-32, 224]
- Chunks novos: 37200, em 2806s. Ritmo: 13.3 chunks por segundo
- Tamanho da pasta de regiões: 390 MB
- Mapa: ok

## Primeiros erros

```
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to -32, 224.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at -32, 224 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.143 ms/tick)
The End: 20.000 TPS (0.006 ms/tick)
The Nether: 20.000 TPS (0.004 ms/tick)
Overall: 20.000 TPS (0.159 ms/tick)

```

## Medidas: Pack base, seed 6

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em -32, 224
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 2828 blocos pelo curso, de 3, 832 a -272, 1400. Largura mediana 32. Desnível 10. Subida no meio do curso: 4 | 3.000 blocos, sem subir morro | não |
| Campo longo | 55% das amostras em campo plano, numa reta de 1500 blocos de -482, 304 a -1056, 1690 | 80% em 1.500 blocos | não |
| Travessia | 10% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.0 a cada 1.000 blocos. Com água larga: 89% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 46.5% da área. Mar: 30.7%. Água doce: 12.88% |
| Cursos de água doce com mais de 1.000 blocos | 5 |
| Água acima do nível do mar | 0.02% |
| Bioma de rio | 8.36%, maior trecho 1956 blocos |
| Terra plana | 52.7% da terra |
| Maior área plana contínua | 1027 blocos de ponta a ponta |
| Bioma de campo | 22.3% da terra |
| Maior campo plano contínuo | 378 blocos de ponta a ponta |
| Altura do chão | mínima -19, média 77.1, 95% abaixo de 115, máxima 184 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2828 | 631 | 32 | 10 | 4 | 71% |
| 2 | 1549 | 1293 | 46 | 0 | 0 | 51% |
| 3 | 1354 | 214 | 35 | 0 | 0 | 58% |
| 4 | 1346 | 441 | 36 | 0 | 0 | 61% |
| 5 | 1222 | 19 | 26 | 0 | 0 | 55% |

### Estruturas

mina abandonada: 161, ruína submersa: 33, câmaras de desafio: 31, naufrágio: 23, portal em ruínas: 21, vila: 9, monumento oceânico: 5, ruínas de trilha: 5, tesouro enterrado: 5, cidade ancestral: 3, pirâmide do deserto: 2, mansão da floresta: 1

- Vilas: 9, com 119 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 2%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:desert` | 12.0% | `#e6d28c` |
| `minecraft:ocean` | 11.0% | `#2846a0` |
| `minecraft:forest` | 9.1% | `#3c8232` |
| `minecraft:lukewarm_ocean` | 8.4% | `#3264b4` |
| `minecraft:river` | 8.4% | `#5a96e6` |
| `minecraft:deep_ocean` | 8.0% | `#1c3282` |
| `minecraft:plains` | 6.6% | `#96c85a` |
| `minecraft:savanna` | 5.2% | `#b4aa50` |
| `minecraft:mangrove_swamp` | 2.9% | `#466e46` |
| `minecraft:sparse_jungle` | 2.6% | `#64aa32` |
| `minecraft:deep_lukewarm_ocean` | 2.6% | `#244e96` |
| `minecraft:beach` | 2.4% | `#ece0aa` |

### Blocos sem cor definida

`minecraft:rail` (52), `minecraft:potted_cactus` (18), `minecraft:azalea` (13), `minecraft:flowering_azalea` (6), `minecraft:crying_obsidian` (5), `minecraft:gold_block` (5), `minecraft:ladder` (3), `minecraft:bee_nest` (1), `minecraft:suspicious_gravel` (1), `minecraft:granite_wall` (1)

### Imagens

![mapa](base.mundo-6/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](base.mundo-6/analise.jpg)

![biomas](base.mundo-6/biomas.png)
