# Teste de mundo

- Resultado: OK
- Pack base, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 40s
- Linha de carga: Done (6.817s)!
- Erros no log: 0
- Avisos no log: 20
- Seed 1: "4810263957118342176"
- Pré-geração: ok. Raio de 768 blocos em volta de [48, 32]
- Chunks novos: 9367, em 502s. Ritmo: 18.7 chunks por segundo
- Tamanho da pasta de regiões: 118 MB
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

> cs radius 768
[Chunksmith] Radius changed to 768.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 48, 32 with radius 768.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.137 ms/tick)
The Nether: 20.000 TPS (0.004 ms/tick)
The End: 20.000 TPS (0.002 ms/tick)
Overall: 20.000 TPS (0.152 ms/tick)

```

## Medidas: Pack base, seed 1

- Área medida: 1536 por 1536 blocos, 9216 chunks, centro em 48, 32
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 1061 blocos pelo curso, de 815, -134 a 267, 506, segue para fora da área. Largura mediana 34. Desnível 0. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | não |
| Campo longo | 30% das amostras em campo plano, numa reta de 1450 blocos de -640, -720 a -640, 730 | 80% em 1.500 blocos | não |
| Travessia | 5% de 64 caminhadas retas de 1024 blocos sem paredão a cada minuto e sem água larga. Paredões: 5.9 a cada 1.000 blocos. Com água larga: 72% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 32.9% da área. Mar: 20.8%. Água doce: 10.3% |
| Cursos de água doce com mais de 1.000 blocos | 1 |
| Água acima do nível do mar | 0.01% |
| Bioma de rio | 6.85%, maior trecho 1068 blocos |
| Terra plana | 61.0% da terra |
| Maior área plana contínua | 872 blocos de ponta a ponta |
| Bioma de campo | 18.5% da terra |
| Maior campo plano contínuo | 393 blocos de ponta a ponta |
| Altura do chão | mínima -43, média 71.4, 95% abaixo de 105, máxima 135 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1061 | 843 | 34 | 0 | 0 | 44% |
| 2 | 809 | 575 | 33 | 0 | 0 | 75% |
| 3 | 702 | 400 | 34 | 0 | 0 | 59% |
| 4 | 538 | 405 | 17 | 0 | 0 | 80% |
| 5 | 346 | 271 | 40 | 0 | 0 | 15% |

### Estruturas

mina abandonada: 42, câmaras de desafio: 6, portal em ruínas: 6, ruína submersa: 5, naufrágio: 4, ruínas de trilha: 4, tesouro enterrado: 1, vila: 1

- Vilas: 1, com 18 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:old_growth_spruce_taiga` | 14.9% | `#365a4c` |
| `minecraft:forest` | 13.7% | `#3c8232` |
| `minecraft:ocean` | 11.0% | `#2846a0` |
| `minecraft:birch_forest` | 7.6% | `#6ea05a` |
| `minecraft:snowy_plains` | 7.1% | `#f0f6f6` |
| `minecraft:taiga` | 6.6% | `#326450` |
| `minecraft:deep_cold_ocean` | 5.0% | `#28408c` |
| `minecraft:river` | 4.8% | `#5a96e6` |
| `minecraft:dark_forest` | 4.6% | `#285424` |
| `minecraft:plains` | 3.9% | `#96c85a` |
| `minecraft:old_growth_pine_taiga` | 3.1% | `#3c6046` |
| `minecraft:cold_ocean` | 3.1% | `#3c5aaa` |

### Blocos sem cor definida

`minecraft:azalea` (54), `minecraft:flowering_azalea` (27), `minecraft:crying_obsidian` (2), `minecraft:ladder` (2), `minecraft:gold_block` (1), `minecraft:suspicious_gravel` (1)

### Imagens

![mapa](base.mundo-1/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](base.mundo-1/analise.jpg)

![biomas](base.mundo-1/biomas.png)
