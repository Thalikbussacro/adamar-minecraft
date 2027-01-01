# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 70s
- Linha de carga: Done (20.386s)!
- Erros no log: 0
- Avisos no log: 22
- Seed 6: "-909157733281446612"
- Pré-geração: ok. Raio de 1536 blocos em volta de [304, 800]
- Chunks novos: 37200, em 1887s. Ritmo: 19.7 chunks por segundo
- Tamanho da pasta de regiões: 407 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 13:42:01.525] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 13:42:02.575] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 13:42:02.579] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 13:42:02.579] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 13:42:02.580] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 13:42:02.583] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 13:42:02.584] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 304, 800.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 304, 800 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.162 ms/tick)
The Nether: 20.000 TPS (0.004 ms/tick)
The End: 20.000 TPS (0.003 ms/tick)
Overall: 20.000 TPS (0.177 ms/tick)

```

## Medidas: Pack a, seed 6

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 304, 800
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 2493 blocos pelo curso, de 711, 326 a 1506, 1820. Largura mediana 25. Desnível 49. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | não |
| Campo longo | 81% das amostras em campo plano, numa reta de 1500 blocos de 416, 1632 a 1802, 2206 | 80% em 1.500 blocos | sim |
| Travessia | 44% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.5 a cada 1.000 blocos. Com água larga: 54% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 30.6% da área. Mar: 26.5%. Água doce: 2.45% |
| Cursos de água doce com mais de 1.000 blocos | 3 |
| Água acima do nível do mar | 1.21% |
| Bioma de rio | 0.96%, maior trecho 2114 blocos |
| Terra plana | 61.0% da terra |
| Maior área plana contínua | 1631 blocos de ponta a ponta |
| Bioma de campo | 17.9% da terra |
| Maior campo plano contínuo | 1163 blocos de ponta a ponta |
| Altura do chão | mínima 8, média 95.4, 95% abaixo de 140, máxima 198 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2493 | 1692 | 25 | 49 | 0 | 68% |
| 2 | 1379 | 525 | 5 | 12 | 0 | 29% |
| 3 | 1235 | 1097 | 3 | 12 | 4 | 54% |
| 4 | 678 | 602 | 7 | 9 | 4 | 80% |
| 5 | 671 | 599 | 9 | 0 | 0 | 83% |

### Estruturas

mina abandonada: 141, câmaras de desafio: 30, ruína submersa: 26, portal em ruínas: 25, naufrágio: 22, tesouro enterrado: 8, templo da selva: 5, ruínas de trilha: 4, vila: 3, cidade ancestral: 1, fortaleza subterrânea: 1, mansão da floresta: 1, pirâmide do deserto: 1, posto de saqueadores: 1

- Vilas: 3, com 51 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:jungle` | 19.7% | `#3ca01e` |
| `minecraft:ocean` | 15.1% | `#2846a0` |
| `minecraft:savanna` | 11.4% | `#b4aa50` |
| `minecraft:sparse_jungle` | 9.2% | `#64aa32` |
| `minecraft:dark_forest` | 7.8% | `#285424` |
| `minecraft:forest` | 7.0% | `#3c8232` |
| `minecraft:frozen_ocean` | 5.6% | `#96aadc` |
| `minecraft:cold_ocean` | 4.3% | `#3c5aaa` |
| `minecraft:bamboo_jungle` | 3.5% | `#6eb428` |
| `minecraft:birch_forest` | 3.1% | `#6ea05a` |
| `minecraft:beach` | 2.8% | `#ece0aa` |
| `minecraft:desert` | 2.4% | `#e6d28c` |

### Blocos sem cor definida

`minecraft:azalea` (208), `minecraft:flowering_azalea` (87), `minecraft:polished_granite` (13), `minecraft:crying_obsidian` (8), `minecraft:bone_block` (7), `minecraft:suspicious_gravel` (6), `minecraft:gold_block` (5), `minecraft:iron_bars` (1)

### Imagens

![mapa](a.mundo-6/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-6/analise.jpg)

![biomas](a.mundo-6/biomas.png)
