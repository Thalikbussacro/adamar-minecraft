# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 81s
- Linha de carga: Done (25.602s)!
- Erros no log: 0
- Avisos no log: 38
- Seed 2: "-7350919208744210583"
- Pré-geração: ok. Raio de 1536 blocos em volta de [0, 0]
- Chunks novos: 37200, em 3094s. Ritmo: 12.0 chunks por segundo
- Tamanho da pasta de regiões: 413 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 12:58:01.524] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "dynamicwaters-15.1.0-neoforge+1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:58:01.546] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "lithostitched-1.8.1-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:58:01.558] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "tectonic-3.0.28-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:58:01.719] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "apollib-1.2.0-neoforge-21.1.jar" [parent: lithostitched-1.8.1-neoforge-21.1.jar, locator: jarinjar, reader: mod manifest]
		Dynamic Waters 15.1.0 (dynamicwaters)
		Lithostitched 1.8.1 (lithostitched)
		Tectonic 3.0.28 (tectonic)
[01Jan2027 12:58:11.105] [modloading-sync-worker/INFO] [STDOUT/]: [com.AdamNew.dynamicwaters.DynamicWaters:disableTectonicUndergroundRivers:280]: [Dynamic Waters] Successfully disabled Tectonic underground rivers for performance.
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
Overworld: 20.000 TPS (0.124 ms/tick)
The End: 20.000 TPS (0.003 ms/tick)
The Nether: 20.000 TPS (0.002 ms/tick)
Overall: 20.000 TPS (0.135 ms/tick)

```

## Medidas: Pack b, seed 2

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 0, 0
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 2187 blocos pelo curso, de -657, 209 a 265, 1358. Largura mediana 34. Desnível 14. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | não |
| Campo longo | 74% das amostras em campo plano, numa reta de 1500 blocos de -1120, 288 a -287, 1535 | 80% em 1.500 blocos | não |
| Travessia | 9% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 0.2 a cada 1.000 blocos. Com água larga: 91% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 64.7% da área. Mar: 57.0%. Água doce: 6.23% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 0.56% |
| Bioma de rio | 1.88%, maior trecho 1047 blocos |
| Terra plana | 76.2% da terra |
| Maior área plana contínua | 2657 blocos de ponta a ponta |
| Bioma de campo | 21.9% da terra |
| Maior campo plano contínuo | 1216 blocos de ponta a ponta |
| Altura do chão | mínima -19, média 73.4, 95% abaixo de 114, máxima 193 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2187 | 1473 | 34 | 14 | 0 | 16% |
| 2 | 1740 | 483 | 16 | 70 | 0 | 68% |
| 3 | 815 | 524 | 11 | 66 | 0 | 46% |
| 4 | 605 | 504 | 18 | 54 | 0 | 65% |
| 5 | 434 | 218 | 3 | 64 | 0 | 52% |

### Estruturas

mina abandonada: 150, ruína submersa: 53, naufrágio: 41, câmaras de desafio: 30, portal em ruínas: 20, tesouro enterrado: 12, monumento oceânico: 11, iglu: 5, ruínas de trilha: 4, vila: 3, cidade ancestral: 1, fortaleza subterrânea: 1

- Vilas: 3, com 37 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:deep_ocean` | 26.3% | `#1c3282` |
| `minecraft:ocean` | 10.6% | `#2846a0` |
| `minecraft:snowy_taiga` | 9.6% | `#96b4aa` |
| `minecraft:cold_ocean` | 8.1% | `#3c5aaa` |
| `minecraft:forest` | 7.6% | `#3c8232` |
| `minecraft:frozen_ocean` | 6.3% | `#96aadc` |
| `minecraft:snowy_plains` | 5.4% | `#f0f6f6` |
| `minecraft:deep_cold_ocean` | 3.6% | `#28408c` |
| `minecraft:taiga` | 3.6% | `#326450` |
| `minecraft:plains` | 3.2% | `#96c85a` |
| `minecraft:deep_frozen_ocean` | 2.8% | `#788cc8` |
| `minecraft:beach` | 2.7% | `#ece0aa` |

### Blocos sem cor definida

`minecraft:iron_bars` (4), `minecraft:gold_block` (2), `minecraft:crying_obsidian` (2), `minecraft:diorite_wall` (2), `minecraft:azalea` (1)

### Imagens

![mapa](b.mundo-2/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-2/analise.jpg)

![biomas](b.mundo-2/biomas.png)
