# Teste de mundo

- Resultado: OK
- Pack base, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 61s
- Linha de carga: Done (11.848s)!
- Erros no log: 0
- Avisos no log: 23
- Seed 4: "-2288175403966151820"
- Pré-geração: ok. Raio de 1536 blocos em volta de [0, 32]
- Chunks novos: 37200, em 2868s. Ritmo: 13.0 chunks por segundo
- Tamanho da pasta de regiões: 400 MB
- Mapa: ok

## Primeiros erros

```
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 0, 32.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 0, 32 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.175 ms/tick)
The End: 20.000 TPS (0.005 ms/tick)
The Nether: 20.000 TPS (0.004 ms/tick)
Overall: 20.000 TPS (0.193 ms/tick)

```

## Medidas: Pack base, seed 4

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 0, 32
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 2569 blocos pelo curso, de 740, -600 a -318, 71. Largura mediana 29. Desnível 0. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | não |
| Campo longo | 58% das amostras em campo plano, numa reta de 1500 blocos de -150, -32 a -1536, 542 | 80% em 1.500 blocos | não |
| Travessia | 38% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.0 a cada 1.000 blocos. Com água larga: 55% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 24.7% da área. Mar: 8.4%. Água doce: 14.64% |
| Cursos de água doce com mais de 1.000 blocos | 6 |
| Água acima do nível do mar | 0.03% |
| Bioma de rio | 8.46%, maior trecho 2323 blocos |
| Terra plana | 58.1% da terra |
| Maior área plana contínua | 2803 blocos de ponta a ponta |
| Bioma de campo | 21.9% da terra |
| Maior campo plano contínuo | 860 blocos de ponta a ponta |
| Altura do chão | mínima -52, média 76.3, 95% abaixo de 118, máxima 197 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2569 | 1253 | 29 | 0 | 0 | 67% |
| 2 | 2454 | 1681 | 27 | 0 | 0 | 59% |
| 3 | 2110 | 1428 | 32 | 0 | 0 | 55% |
| 4 | 2009 | 1103 | 30 | 0 | 0 | 64% |
| 5 | 1779 | 1498 | 37 | 0 | 0 | 55% |

### Estruturas

mina abandonada: 122, câmaras de desafio: 28, portal em ruínas: 21, tesouro enterrado: 8, naufrágio: 7, ruína submersa: 7, vila: 7, ruínas de trilha: 3, cabana do pântano: 2, cidade ancestral: 2, fortaleza subterrânea: 1, mansão da floresta: 1, monumento oceânico: 1

- Vilas: 7, com 85 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 1%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:forest` | 20.6% | `#3c8232` |
| `minecraft:plains` | 10.9% | `#96c85a` |
| `minecraft:dark_forest` | 10.7% | `#285424` |
| `minecraft:river` | 8.5% | `#5a96e6` |
| `minecraft:taiga` | 6.3% | `#326450` |
| `minecraft:birch_forest` | 6.1% | `#6ea05a` |
| `minecraft:swamp` | 5.7% | `#50643c` |
| `minecraft:ocean` | 5.2% | `#2846a0` |
| `minecraft:sunflower_plains` | 4.5% | `#b0d25a` |
| `minecraft:old_growth_birch_forest` | 4.1% | `#78aa64` |
| `minecraft:beach` | 2.6% | `#ece0aa` |
| `minecraft:old_growth_pine_taiga` | 2.6% | `#3c6046` |

### Blocos sem cor definida

`minecraft:azalea` (32), `minecraft:flowering_azalea` (11), `minecraft:crying_obsidian` (10), `minecraft:iron_bars` (7), `minecraft:gold_block` (3), `minecraft:rail` (2), `minecraft:suspicious_gravel` (2), `minecraft:bee_nest` (1), `minecraft:ladder` (1), `minecraft:jack_o_lantern` (1)

### Imagens

![mapa](base.mundo-4/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](base.mundo-4/analise.jpg)

![biomas](base.mundo-4/biomas.png)
