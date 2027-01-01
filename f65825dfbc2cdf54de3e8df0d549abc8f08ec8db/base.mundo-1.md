# Teste de mundo

- Resultado: OK
- Pack base, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 40s
- Linha de carga: Done (6.616s)!
- Erros no log: 0
- Avisos no log: 24
- Seed 1: "4810263957118342176"
- Pré-geração: ok. Raio de 1536 blocos em volta de [48, 32]
- Chunks novos: 37200, em 2441s. Ritmo: 15.2 chunks por segundo
- Tamanho da pasta de regiões: 397 MB
- Mapa: ok

## Primeiros erros

```
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 48, 32.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 48, 32 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.182 ms/tick)
The Nether: 20.000 TPS (0.006 ms/tick)
The End: 20.000 TPS (0.003 ms/tick)
Overall: 20.000 TPS (0.202 ms/tick)

```

## Medidas: Pack base, seed 1

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 48, 32
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 3190 blocos pelo curso, de 1198, -226 a 766, 862. Largura mediana 31. Desnível 0. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | sim |
| Campo longo | 65% das amostras em campo plano, numa reta de 1500 blocos de 432, -96 a 1493, 965 | 80% em 1.500 blocos | não |
| Travessia | 17% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.5 a cada 1.000 blocos. Com água larga: 80% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 45.8% da área. Mar: 33.4%. Água doce: 10.5% |
| Cursos de água doce com mais de 1.000 blocos | 6 |
| Água acima do nível do mar | 0.01% |
| Bioma de rio | 7.02%, maior trecho 2115 blocos |
| Terra plana | 62.8% da terra |
| Maior área plana contínua | 1891 blocos de ponta a ponta |
| Bioma de campo | 31.3% da terra |
| Maior campo plano contínuo | 812 blocos de ponta a ponta |
| Altura do chão | mínima -43, média 73.1, 95% abaixo de 110, máxima 162 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 3190 | 1171 | 31 | 0 | 0 | 64% |
| 2 | 1574 | 1227 | 41 | 0 | 0 | 54% |
| 3 | 1315 | 438 | 28 | 0 | 0 | 82% |
| 4 | 1193 | 813 | 34 | 0 | 0 | 49% |
| 5 | 1064 | 394 | 22 | 0 | 0 | 66% |

### Estruturas

mina abandonada: 148, câmaras de desafio: 31, ruína submersa: 31, portal em ruínas: 25, naufrágio: 22, monumento oceânico: 4, ruínas de trilha: 4, tesouro enterrado: 4, iglu: 3, vila: 3, cidade ancestral: 1

- Vilas: 3, com 51 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:forest` | 11.0% | `#3c8232` |
| `minecraft:ocean` | 9.9% | `#2846a0` |
| `minecraft:plains` | 8.5% | `#96c85a` |
| `minecraft:snowy_plains` | 7.6% | `#f0f6f6` |
| `minecraft:deep_cold_ocean` | 7.5% | `#28408c` |
| `minecraft:deep_frozen_ocean` | 5.4% | `#788cc8` |
| `minecraft:river` | 5.0% | `#5a96e6` |
| `minecraft:cold_ocean` | 4.1% | `#3c5aaa` |
| `minecraft:old_growth_spruce_taiga` | 3.7% | `#365a4c` |
| `minecraft:birch_forest` | 3.1% | `#6ea05a` |
| `minecraft:lukewarm_ocean` | 3.0% | `#3264b4` |
| `minecraft:dark_forest` | 2.9% | `#285424` |

### Blocos sem cor definida

`minecraft:azalea` (52), `minecraft:flowering_azalea` (17), `minecraft:gold_block` (5), `minecraft:crying_obsidian` (5), `minecraft:polished_granite` (4), `minecraft:ladder` (3), `minecraft:suspicious_gravel` (1), `minecraft:diorite_wall` (1)

### Imagens

![mapa](base.mundo-1/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](base.mundo-1/analise.jpg)

![biomas](base.mundo-1/biomas.png)
