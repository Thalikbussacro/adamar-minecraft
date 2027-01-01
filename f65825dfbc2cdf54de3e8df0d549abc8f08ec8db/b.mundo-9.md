# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 61s
- Linha de carga: Done (22.858s)!
- Erros no log: 0
- Avisos no log: 33
- Seed 9: "8120046693315577902"
- Pré-geração: ok. Raio de 1536 blocos em volta de [24, 15]
- Chunks novos: 37200, em 2772s. Ritmo: 13.4 chunks por segundo
- Tamanho da pasta de regiões: 460 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 20

```
[01Jan2027 12:57:56.550] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "dynamicwaters-15.1.0-neoforge+1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:57:56.565] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "lithostitched-1.8.1-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:57:56.573] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "tectonic-3.0.28-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:57:56.685] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "apollib-1.2.0-neoforge-21.1.jar" [parent: lithostitched-1.8.1-neoforge-21.1.jar, locator: jarinjar, reader: mod manifest]
		Dynamic Waters 15.1.0 (dynamicwaters)
		Lithostitched 1.8.1 (lithostitched)
		Tectonic 3.0.28 (tectonic)
[01Jan2027 12:58:03.723] [modloading-sync-worker/INFO] [STDOUT/]: [com.AdamNew.dynamicwaters.DynamicWaters:disableTectonicUndergroundRivers:280]: [Dynamic Waters] Successfully disabled Tectonic underground rivers for performance.
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 24, 15.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 24, 15 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.147 ms/tick)
The Nether: 20.000 TPS (0.005 ms/tick)
The End: 20.000 TPS (0.003 ms/tick)
Overall: 20.000 TPS (0.167 ms/tick)

```

## Medidas: Pack b, seed 9

- Área medida: 3072 por 3072 blocos, 37249 chunks, centro em 24, 15
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 4503 blocos pelo curso, de 1091, -194 a 1200, 1296. Largura mediana 25. Desnível 265. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | sim |
| Campo longo | 71% das amostras em campo plano, numa reta de 1500 blocos de -648, 79 a 738, 653 | 80% em 1.500 blocos | não |
| Travessia | 54% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.0 a cada 1.000 blocos. Com água larga: 42% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 29.7% da área. Mar: 16.3%. Água doce: 12.9% |
| Cursos de água doce com mais de 1.000 blocos | 5 |
| Água acima do nível do mar | 8.11% |
| Bioma de rio | 12.55%, maior trecho 2232 blocos |
| Terra plana | 50.4% da terra |
| Maior área plana contínua | 1260 blocos de ponta a ponta |
| Bioma de campo | 34.7% da terra |
| Maior campo plano contínuo | 812 blocos de ponta a ponta |
| Altura do chão | mínima 46, média 121.9, 95% abaixo de 258, máxima 302 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 4503 | 1494 | 25 | 265 | 0 | 78% |
| 2 | 2934 | 701 | 42 | 9 | 0 | 80% |
| 3 | 2481 | 1371 | 22 | 53 | 0 | 84% |
| 4 | 1433 | 603 | 7 | 164 | 0 | 57% |
| 5 | 1196 | 1109 | 122 | 86 | 0 | 89% |

### Estruturas

mina abandonada: 103, câmaras de desafio: 23, cidade ancestral: 16, ruína submersa: 16, portal em ruínas: 12, naufrágio: 9, vila: 7, iglu: 4, tesouro enterrado: 3, posto de saqueadores: 1, ruínas de trilha: 1

- Vilas: 7, com 90 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 1%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:plains` | 9.8% | `#96c85a` |
| `minecraft:forest` | 9.0% | `#3c8232` |
| `minecraft:river` | 7.7% | `#5a96e6` |
| `minecraft:frozen_peaks` | 7.2% | `#c8d7f0` |
| `minecraft:meadow` | 7.1% | `#82c882` |
| `minecraft:snowy_plains` | 6.8% | `#f0f6f6` |
| `minecraft:warm_ocean` | 6.8% | `#3c82c8` |
| `minecraft:taiga` | 5.6% | `#326450` |
| `minecraft:frozen_river` | 4.9% | `#aac8f0` |
| `minecraft:lukewarm_ocean` | 4.6% | `#3264b4` |
| `minecraft:snowy_slopes` | 4.1% | `#e1ebf0` |
| `minecraft:jagged_peaks` | 3.7% | `#d7dce6` |

### Blocos sem cor definida

`minecraft:azalea` (9), `minecraft:ladder` (6), `minecraft:iron_bars` (6), `minecraft:sea_pickle` (2), `minecraft:crying_obsidian` (1)

### Imagens

![mapa](b.mundo-9/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-9/analise.jpg)

![biomas](b.mundo-9/biomas.png)
