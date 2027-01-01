# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 50s
- Linha de carga: Done (13.351s)!
- Erros no log: 0
- Avisos no log: 32
- Seed 10: "-3693318120657449058"
- Pré-geração: ok. Raio de 1536 blocos em volta de [0, 0]
- Chunks novos: 37200, em 2531s. Ritmo: 14.7 chunks por segundo
- Tamanho da pasta de regiões: 436 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 13:46:51.058] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "dynamicwaters-15.1.0-neoforge+1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 13:46:51.073] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "lithostitched-1.8.1-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 13:46:51.081] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "tectonic-3.0.28-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 13:46:51.193] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "apollib-1.2.0-neoforge-21.1.jar" [parent: lithostitched-1.8.1-neoforge-21.1.jar, locator: jarinjar, reader: mod manifest]
		Dynamic Waters 15.1.0 (dynamicwaters)
		Lithostitched 1.8.1 (lithostitched)
		Tectonic 3.0.28 (tectonic)
[01Jan2027 13:46:57.178] [modloading-sync-worker/INFO] [STDOUT/]: [com.AdamNew.dynamicwaters.DynamicWaters:disableTectonicUndergroundRivers:280]: [Dynamic Waters] Successfully disabled Tectonic underground rivers for performance.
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
Overworld: 20.000 TPS (0.148 ms/tick)
The Nether: 20.000 TPS (0.004 ms/tick)
The End: 20.000 TPS (0.003 ms/tick)
Overall: 20.000 TPS (0.165 ms/tick)

```

## Medidas: Pack b, seed 10

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 0, 0
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 1858 blocos pelo curso, de 664, 223 a 1534, -105, segue para fora da área. Largura mediana 23. Desnível 136. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | não |
| Campo longo | 65% das amostras em campo plano, numa reta de 1500 blocos de 1306, -704 a -80, -130 | 80% em 1.500 blocos | não |
| Travessia | 8% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.0 a cada 1.000 blocos. Com água larga: 91% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 59.0% da área. Mar: 52.8%. Água doce: 4.13% |
| Cursos de água doce com mais de 1.000 blocos | 5 |
| Água acima do nível do mar | 1.29% |
| Bioma de rio | 4.0%, maior trecho 1120 blocos |
| Terra plana | 49.6% da terra |
| Maior área plana contínua | 969 blocos de ponta a ponta |
| Bioma de campo | 26.5% da terra |
| Maior campo plano contínuo | 651 blocos de ponta a ponta |
| Altura do chão | mínima 3, média 110.6, 95% abaixo de 222, máxima 298 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1858 | 930 | 23 | 136 | 0 | 86% |
| 2 | 1803 | 731 | 25 | 23 | 0 | 83% |
| 3 | 1522 | 592 | 11 | 54 | 0 | 74% |
| 4 | 1514 | 517 | 29 | 50 | 0 | 84% |
| 5 | 1074 | 828 | 24 | 109 | 0 | 57% |

### Estruturas

mina abandonada: 120, ruína submersa: 54, naufrágio: 37, câmaras de desafio: 28, portal em ruínas: 17, monumento oceânico: 11, tesouro enterrado: 11, cidade ancestral: 9, posto de saqueadores: 3, fortaleza subterrânea: 2, ruínas de trilha: 1, vila: 1

- Vilas: 1, com 15 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:ocean` | 22.2% | `#2846a0` |
| `minecraft:deep_ocean` | 19.9% | `#1c3282` |
| `minecraft:forest` | 6.1% | `#3c8232` |
| `minecraft:deep_cold_ocean` | 6.0% | `#28408c` |
| `minecraft:plains` | 5.8% | `#96c85a` |
| `minecraft:cold_ocean` | 4.2% | `#3c5aaa` |
| `minecraft:jagged_peaks` | 3.8% | `#d7dce6` |
| `minecraft:river` | 3.8% | `#5a96e6` |
| `minecraft:taiga` | 3.7% | `#326450` |
| `minecraft:meadow` | 3.5% | `#82c882` |
| `minecraft:stony_shore` | 3.2% | `#8c8c8c` |
| `minecraft:birch_forest` | 2.6% | `#6ea05a` |

### Blocos sem cor definida

`minecraft:azalea` (13), `minecraft:carved_pumpkin` (6), `minecraft:crying_obsidian` (1), `minecraft:gold_block` (1), `minecraft:iron_bars` (1)

### Imagens

![mapa](b.mundo-10/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-10/analise.jpg)

![biomas](b.mundo-10/biomas.png)
