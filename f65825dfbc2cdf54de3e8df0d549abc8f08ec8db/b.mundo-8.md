# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 71s
- Linha de carga: Done (20.901s)!
- Erros no log: 0
- Avisos no log: 34
- Seed 8: "-5526801173390264477"
- Pré-geração: ok. Raio de 1536 blocos em volta de [304, 160]
- Chunks novos: 37200, em 3052s. Ritmo: 12.2 chunks por segundo
- Tamanho da pasta de regiões: 397 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 12:58:01.286] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "dynamicwaters-15.1.0-neoforge+1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:58:01.304] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "lithostitched-1.8.1-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:58:01.314] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "tectonic-3.0.28-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:58:01.463] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "apollib-1.2.0-neoforge-21.1.jar" [parent: lithostitched-1.8.1-neoforge-21.1.jar, locator: jarinjar, reader: mod manifest]
		Dynamic Waters 15.1.0 (dynamicwaters)
		Lithostitched 1.8.1 (lithostitched)
		Tectonic 3.0.28 (tectonic)
[01Jan2027 12:58:09.916] [modloading-sync-worker/INFO] [STDOUT/]: [com.AdamNew.dynamicwaters.DynamicWaters:disableTectonicUndergroundRivers:280]: [Dynamic Waters] Successfully disabled Tectonic underground rivers for performance.
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 304, 160.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 304, 160 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.125 ms/tick)
The Nether: 20.000 TPS (0.003 ms/tick)
The End: 20.000 TPS (0.002 ms/tick)
Overall: 20.000 TPS (0.137 ms/tick)

```

## Medidas: Pack b, seed 8

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 304, 160
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 4518 blocos pelo curso, de 799, 192 a 1252, 1683, segue para fora da área. Largura mediana 20. Desnível 171. Subida no meio do curso: 1 | 3.000 blocos, sem subir morro | sim |
| Campo longo | 81% das amostras em campo plano, numa reta de 1500 blocos de 352, 288 a 1738, 862 | 80% em 1.500 blocos | sim |
| Travessia | 18% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 0.5 a cada 1.000 blocos. Com água larga: 82% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 60.3% da área. Mar: 55.2%. Água doce: 3.04% |
| Cursos de água doce com mais de 1.000 blocos | 1 |
| Água acima do nível do mar | 1.1% |
| Bioma de rio | 2.6%, maior trecho 2212 blocos |
| Terra plana | 60.9% da terra |
| Maior área plana contínua | 975 blocos de ponta a ponta |
| Bioma de campo | 43.8% da terra |
| Maior campo plano contínuo | 904 blocos de ponta a ponta |
| Altura do chão | mínima 22, média 97.1, 95% abaixo de 199, máxima 302 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 4518 | 1558 | 20 | 171 | 1 | 69% |
| 2 | 582 | 420 | 9 | 102 | 0 | 56% |
| 3 | 545 | 376 | 5 | 101 | 0 | 55% |
| 4 | 449 | 274 | 7 | 6 | 0 | 60% |
| 5 | 428 | 353 | 4 | 19 | 0 | 41% |

### Estruturas

mina abandonada: 137, ruína submersa: 51, naufrágio: 37, câmaras de desafio: 30, portal em ruínas: 24, monumento oceânico: 8, tesouro enterrado: 8, vila: 7, cidade ancestral: 4, fortaleza subterrânea: 1, iglu: 1, templo da selva: 1

- Vilas: 7, com 112 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 1%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:deep_ocean` | 24.9% | `#1c3282` |
| `minecraft:ocean` | 16.7% | `#2846a0` |
| `minecraft:plains` | 14.0% | `#96c85a` |
| `minecraft:forest` | 7.8% | `#3c8232` |
| `minecraft:cold_ocean` | 7.5% | `#3c5aaa` |
| `minecraft:stony_shore` | 4.8% | `#8c8c8c` |
| `minecraft:lukewarm_ocean` | 3.5% | `#3264b4` |
| `minecraft:river` | 2.6% | `#5a96e6` |
| `minecraft:beach` | 2.4% | `#ece0aa` |
| `minecraft:sparse_jungle` | 2.3% | `#64aa32` |
| `minecraft:flower_forest` | 2.2% | `#5a9650` |
| `minecraft:sunflower_plains` | 2.1% | `#b0d25a` |

### Blocos sem cor definida

`minecraft:rail` (26), `minecraft:iron_bars` (7), `minecraft:sea_pickle` (4), `minecraft:crying_obsidian` (3), `minecraft:diorite_wall` (3), `minecraft:gold_block` (2), `minecraft:ladder` (2), `minecraft:azalea` (2)

### Imagens

![mapa](b.mundo-8/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-8/analise.jpg)

![biomas](b.mundo-8/biomas.png)
