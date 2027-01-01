# Teste de mundo

- Resultado: OK
- Pack base, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 60s
- Linha de carga: Done (11.427s)!
- Erros no log: 0
- Avisos no log: 21
- Seed 10: "-3693318120657449058"
- Pré-geração: ok. Raio de 1536 blocos em volta de [-320, 96]
- Chunks novos: 37200, em 2915s. Ritmo: 12.8 chunks por segundo
- Tamanho da pasta de regiões: 380 MB
- Mapa: ok

## Primeiros erros

```
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to -320, 96.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at -320, 96 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.082 ms/tick)
The End: 20.000 TPS (0.002 ms/tick)
The Nether: 20.000 TPS (0.002 ms/tick)
Overall: 20.000 TPS (0.089 ms/tick)

```

## Medidas: Pack base, seed 10

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em -320, 96
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 2049 blocos pelo curso, de -956, -55 a -1045, 848. Largura mediana 53. Desnível 5. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | não |
| Campo longo | 68% das amostras em campo plano, numa reta de 1500 blocos de -1648, -1440 a -148, -1440 | 80% em 1.500 blocos | não |
| Travessia | 0% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.5 a cada 1.000 blocos. Com água larga: 100% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 57.4% da área. Mar: 41.4%. Água doce: 11.39% |
| Cursos de água doce com mais de 1.000 blocos | 4 |
| Água acima do nível do mar | 0.01% |
| Bioma de rio | 6.27%, maior trecho 1355 blocos |
| Terra plana | 57.6% da terra |
| Maior área plana contínua | 1083 blocos de ponta a ponta |
| Bioma de campo | 36.3% da terra |
| Maior campo plano contínuo | 687 blocos de ponta a ponta |
| Altura do chão | mínima -25, média 73.0, 95% abaixo de 101, máxima 176 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2049 | 907 | 53 | 5 | 0 | 32% |
| 2 | 1476 | 602 | 25 | 0 | 0 | 64% |
| 3 | 1235 | 893 | 29 | 0 | 0 | 53% |
| 4 | 1062 | 192 | 44 | 0 | 0 | 35% |
| 5 | 938 | 699 | 76 | 0 | 0 | 34% |

### Estruturas

mina abandonada: 137, ruína submersa: 37, câmaras de desafio: 32, naufrágio: 26, portal em ruínas: 23, tesouro enterrado: 9, vila: 7, monumento oceânico: 6, fortaleza subterrânea: 3, ruínas de trilha: 3, posto de saqueadores: 2, cabana do pântano: 1

- Vilas: 7, com 89 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:ocean` | 18.1% | `#2846a0` |
| `minecraft:forest` | 14.4% | `#3c8232` |
| `minecraft:plains` | 13.1% | `#96c85a` |
| `minecraft:cold_ocean` | 8.5% | `#3c5aaa` |
| `minecraft:deep_ocean` | 7.8% | `#1c3282` |
| `minecraft:deep_cold_ocean` | 7.1% | `#28408c` |
| `minecraft:river` | 6.3% | `#5a96e6` |
| `minecraft:stony_shore` | 3.7% | `#8c8c8c` |
| `minecraft:beach` | 3.4% | `#ece0aa` |
| `minecraft:taiga` | 2.9% | `#326450` |
| `minecraft:old_growth_birch_forest` | 2.9% | `#78aa64` |
| `minecraft:birch_forest` | 1.8% | `#6ea05a` |

### Blocos sem cor definida

`minecraft:azalea` (13), `minecraft:polished_granite` (9), `minecraft:flowering_azalea` (7), `minecraft:crying_obsidian` (6), `minecraft:carved_pumpkin` (6), `minecraft:gold_block` (5), `minecraft:bee_nest` (1), `minecraft:jack_o_lantern` (1), `minecraft:iron_bars` (1)

### Imagens

![mapa](base.mundo-10/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](base.mundo-10/analise.jpg)

![biomas](base.mundo-10/biomas.png)
