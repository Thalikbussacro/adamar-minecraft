# Teste de mundo

- Resultado: OK
- Pack base, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 61s
- Linha de carga: Done (9.376s)!
- Erros no log: 0
- Avisos no log: 23
- Seed 9: "8120046693315577902"
- Pré-geração: ok. Raio de 1536 blocos em volta de [-176, -16]
- Chunks novos: 37200, em 2974s. Ritmo: 12.5 chunks por segundo
- Tamanho da pasta de regiões: 381 MB
- Mapa: ok

## Primeiros erros

```
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to -176, -16.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at -176, -16 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.146 ms/tick)
The End: 20.000 TPS (0.004 ms/tick)
The Nether: 20.000 TPS (0.003 ms/tick)
Overall: 20.000 TPS (0.161 ms/tick)

```

## Medidas: Pack base, seed 9

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em -176, -16
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 3247 blocos pelo curso, de -254, 1518 a -1711, 1142, segue para fora da área. Largura mediana 30. Desnível 0. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | sim |
| Campo longo | 61% das amostras em campo plano, numa reta de 1500 blocos de -1648, 208 a -148, 208 | 80% em 1.500 blocos | não |
| Travessia | 5% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.5 a cada 1.000 blocos. Com água larga: 90% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 51.4% da área. Mar: 39.2%. Água doce: 8.89% |
| Cursos de água doce com mais de 1.000 blocos | 4 |
| Água acima do nível do mar | 0.02% |
| Bioma de rio | 5.48%, maior trecho 2464 blocos |
| Terra plana | 48.9% da terra |
| Maior área plana contínua | 1081 blocos de ponta a ponta |
| Bioma de campo | 39.1% da terra |
| Maior campo plano contínuo | 983 blocos de ponta a ponta |
| Altura do chão | mínima -35, média 80.0, 95% abaixo de 118, máxima 209 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 3247 | 1505 | 30 | 0 | 0 | 44% |
| 2 | 1978 | 1492 | 42 | 0 | 0 | 40% |
| 3 | 1638 | 531 | 38 | 0 | 0 | 47% |
| 4 | 1188 | 910 | 37 | 0 | 0 | 35% |
| 5 | 885 | 684 | 35 | 0 | 0 | 51% |

### Estruturas

mina abandonada: 147, ruína submersa: 38, câmaras de desafio: 32, naufrágio: 31, portal em ruínas: 22, vila: 15, monumento oceânico: 5, tesouro enterrado: 4, pirâmide do deserto: 3, cidade ancestral: 1, ruínas de trilha: 1

- Vilas: 15, com 201 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:cold_ocean` | 13.3% | `#3c5aaa` |
| `minecraft:plains` | 10.5% | `#96c85a` |
| `minecraft:forest` | 8.0% | `#3c8232` |
| `minecraft:desert` | 7.5% | `#e6d28c` |
| `minecraft:deep_cold_ocean` | 7.4% | `#28408c` |
| `minecraft:frozen_ocean` | 6.5% | `#96aadc` |
| `minecraft:ocean` | 6.5% | `#2846a0` |
| `minecraft:river` | 5.1% | `#5a96e6` |
| `minecraft:deep_frozen_ocean` | 4.7% | `#788cc8` |
| `minecraft:savanna` | 4.4% | `#b4aa50` |
| `minecraft:stony_shore` | 3.3% | `#8c8c8c` |
| `minecraft:taiga` | 3.3% | `#326450` |

### Blocos sem cor definida

`minecraft:polished_granite` (8), `minecraft:azalea` (7), `minecraft:ladder` (3), `minecraft:flowering_azalea` (3), `minecraft:potted_cactus` (2), `minecraft:bee_nest` (1), `minecraft:crying_obsidian` (1), `minecraft:rail` (1)

### Imagens

![mapa](base.mundo-9/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](base.mundo-9/analise.jpg)

![biomas](base.mundo-9/biomas.png)
