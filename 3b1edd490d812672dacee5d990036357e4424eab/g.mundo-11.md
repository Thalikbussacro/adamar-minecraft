# Teste de mundo

- Resultado: OK
- Pack g, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 474s
- Linha de carga: 
- Erros no log: 0
- Avisos no log: 0
- Arquivos .jar na pasta mods do servidor: 33. Mods de servidor no pack: 33
- Seed 11: "-1032081847764844335"
- Pré-geração: ok. Raio de 1536 blocos em volta de [2256, 4512]
- Chunks novos: 37200, em 2856s. Ritmo: 13.0 chunks por segundo
- Tamanho da pasta de regiões: 433 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 5

```
[02Jan2027 00:00:10.064] [streamsreflowing-prefetch/INFO] [StreamsReflowing/]: SR-D0065 98 97 16 32 interpolated false false
[02Jan2027 00:00:10.065] [streamsreflowing-prefetch/INFO] [StreamsReflowing/]: SR-D0066 50 50 32 715 banded CPU
[02Jan2027 00:00:13.206] [streamsreflowing-prefetch/INFO] [StreamsReflowing/]: SR-D0067 on 646 1865 35
[02Jan2027 00:00:14.510] [streamsreflowing-prefetch/INFO] [StreamsReflowing/]: SR-D0056 PlateKey[cx=4, cz=8] 19217 0 15063 4235 78
[02Jan2027 00:00:14.511] [streamsreflowing-prefetch/INFO] [StreamsReflowing/]: [SR-NETHASH] plate PlateKey[cx=4, cz=8] segs=0 lakes=2 shape=5c97ddf8bae1c2d9
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 2256, 4512.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 2256, 4512 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.211 ms/tick)
The Nether: 20.000 TPS (0.008 ms/tick)
The End: 20.000 TPS (0.004 ms/tick)
Overall: 20.000 TPS (0.230 ms/tick)

```

## Medidas: Pack g, seed 11

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 2256, 4512
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 3046 blocos pelo leito sem a água subir, da nascente em 3335, 5721 à foz em 3324, 2977, segue para fora da área. Largura mediana 42. Desce 18 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 87% das amostras em campo plano, numa reta de 1500 blocos de 2112, 2976 a 3612, 2976 | 80% em 1.500 blocos | sim |
| Travessia | 76% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.0 a cada 1.000 blocos. Com água larga: 3% | 75% em 2.000 blocos | sim |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 4.8% da área. Mar: 0.0%. Água doce: 4.76% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 4.36% |
| Bioma de rio | 6.59%, maior trecho 2543 blocos |
| Terra plana | 51.2% da terra |
| Maior área plana contínua | 2660 blocos de ponta a ponta |
| Bioma de campo | 20.6% da terra |
| Maior campo plano contínuo | 1144 blocos de ponta a ponta |
| Altura do chão | mínima 27, média 102.4, 95% abaixo de 152, máxima 213 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 3046 | 2744 | 42 | 18 | 82% |
| 2 | 3038 | 1953 | 23 | 16 | 88% |
| 3 | 553 | 375 | 15 | 64 | 96% |
| 4 | 513 | 320 | 12 | 13 | 99% |
| 5 | 401 | 326 | 38 | 30 | 100% |

### Estruturas

mina abandonada: 140, câmaras de desafio: 24, portal em ruínas: 20, cidade ancestral: 11, vila: 7, ruínas de trilha: 6, posto de saqueadores: 2, fortaleza subterrânea: 1

- Vilas: 7, com 102 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:forest` | 21.4% | `#3c8232` |
| `minecraft:plains` | 14.2% | `#96c85a` |
| `minecraft:taiga` | 10.6% | `#326450` |
| `minecraft:birch_forest` | 10.1% | `#6ea05a` |
| `minecraft:old_growth_birch_forest` | 8.0% | `#78aa64` |
| `minecraft:river` | 6.2% | `#5a96e6` |
| `minecraft:old_growth_spruce_taiga` | 5.0% | `#365a4c` |
| `minecraft:flower_forest` | 3.6% | `#5a9650` |
| `minecraft:eroded_badlands` | 3.2% | `#d2783c` |
| `minecraft:savanna` | 3.2% | `#b4aa50` |
| `minecraft:badlands` | 2.5% | `#c86e32` |
| `minecraft:old_growth_pine_taiga` | 2.2% | `#3c6046` |

### Blocos sem cor definida

`survivalistessentials:diorite_loose_rock` (6456), `survivalistessentials:granite_loose_rock` (5548), `survivalistessentials:andesite_loose_rock` (4689), `farmersdelight:wild_carrots` (603), `farmersdelight:wild_onions` (532), `farmersdelight:wild_potatoes` (182), `farmersdelight:wild_tomatoes` (114), `minecraft:azalea` (34), `minecraft:flowering_azalea` (29), `farmersdelight:onions` (29), `farmersdelight:tomatoes` (23), `minecraft:rail` (17), `minecraft:crying_obsidian` (6), `farmersdelight:cabbages` (4), `minecraft:carved_pumpkin` (4)

### Imagens

![mapa](g.mundo-11/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](g.mundo-11/analise.jpg)

![biomas](g.mundo-11/biomas.png)
