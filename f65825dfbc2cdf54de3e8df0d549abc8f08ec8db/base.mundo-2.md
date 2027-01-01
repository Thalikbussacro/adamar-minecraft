# Teste de mundo

- Resultado: OK
- Pack base, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 61s
- Linha de carga: Done (12.106s)!
- Erros no log: 0
- Avisos no log: 22
- Seed 2: "-7350919208744210583"
- Pré-geração: ok. Raio de 1536 blocos em volta de [0, 0]
- Chunks novos: 37200, em 3178s. Ritmo: 11.7 chunks por segundo
- Tamanho da pasta de regiões: 405 MB
- Mapa: ok

## Primeiros erros

```
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 0, 0.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 0, 0 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.158 ms/tick)
The End: 20.000 TPS (0.005 ms/tick)
The Nether: 20.000 TPS (0.003 ms/tick)
Overall: 20.000 TPS (0.175 ms/tick)

```

## Medidas: Pack base, seed 2

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 0, 0
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 3470 blocos pelo curso, de -476, -1213 a 1534, -319, segue para fora da área. Largura mediana 33. Desnível 0. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | sim |
| Campo longo | 52% das amostras em campo plano, numa reta de 1500 blocos de -928, 928 a 458, 1502 | 80% em 1.500 blocos | não |
| Travessia | 27% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.8 a cada 1.000 blocos. Com água larga: 56% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 32.5% da área. Mar: 12.5%. Água doce: 18.3% |
| Cursos de água doce com mais de 1.000 blocos | 7 |
| Água acima do nível do mar | 0.04% |
| Bioma de rio | 6.51%, maior trecho 2026 blocos |
| Terra plana | 57.0% da terra |
| Maior área plana contínua | 3302 blocos de ponta a ponta |
| Bioma de campo | 14.0% da terra |
| Maior campo plano contínuo | 468 blocos de ponta a ponta |
| Altura do chão | mínima -57, média 75.1, 95% abaixo de 116, máxima 145 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 3470 | 2200 | 33 | 0 | 0 | 46% |
| 2 | 2202 | 1578 | 38 | 0 | 0 | 37% |
| 3 | 1240 | 672 | 35 | 0 | 0 | 5% |
| 4 | 1165 | 784 | 39 | 0 | 0 | 27% |
| 5 | 1143 | 191 | 31 | 0 | 0 | 6% |

### Estruturas

mina abandonada: 150, câmaras de desafio: 30, portal em ruínas: 21, ruína submersa: 14, naufrágio: 11, cabana do pântano: 8, vila: 6, iglu: 5, ruínas de trilha: 5, tesouro enterrado: 5, cidade ancestral: 3, monumento oceânico: 2, fortaleza subterrânea: 1

- Vilas: 6, com 111 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:forest` | 20.5% | `#3c8232` |
| `minecraft:swamp` | 16.3% | `#50643c` |
| `minecraft:snowy_taiga` | 7.7% | `#96b4aa` |
| `minecraft:plains` | 5.0% | `#96c85a` |
| `minecraft:frozen_ocean` | 5.0% | `#96aadc` |
| `minecraft:old_growth_birch_forest` | 5.0% | `#78aa64` |
| `minecraft:taiga` | 4.9% | `#326450` |
| `minecraft:snowy_plains` | 4.8% | `#f0f6f6` |
| `minecraft:river` | 4.2% | `#5a96e6` |
| `minecraft:deep_frozen_ocean` | 3.9% | `#788cc8` |
| `minecraft:dark_forest` | 3.2% | `#285424` |
| `minecraft:birch_forest` | 3.1% | `#6ea05a` |

### Blocos sem cor definida

`minecraft:gold_block` (4), `minecraft:crying_obsidian` (3), `minecraft:bee_nest` (1), `minecraft:iron_bars` (1), `minecraft:ladder` (1), `minecraft:polished_granite` (1), `minecraft:diorite_wall` (1), `minecraft:jack_o_lantern` (1)

### Imagens

![mapa](base.mundo-2/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](base.mundo-2/analise.jpg)

![biomas](base.mundo-2/biomas.png)
