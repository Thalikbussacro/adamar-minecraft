# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 70s
- Linha de carga: Done (25.518s)!
- Erros no log: 0
- Avisos no log: 31
- Seed 1: "4810263957118342176"
- Pré-geração: ok. Raio de 768 blocos em volta de [-266, 384]
- Chunks novos: 9360, em 685s. Ritmo: 13.7 chunks por segundo
- Tamanho da pasta de regiões: 124 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 20

```
[01Jan2027 12:39:12.220] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "dynamicwaters-15.1.0-neoforge+1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:39:12.234] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "lithostitched-1.8.1-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:39:12.242] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "tectonic-3.0.28-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:39:12.370] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "apollib-1.2.0-neoforge-21.1.jar" [parent: lithostitched-1.8.1-neoforge-21.1.jar, locator: jarinjar, reader: mod manifest]
		Dynamic Waters 15.1.0 (dynamicwaters)
		Lithostitched 1.8.1 (lithostitched)
		Tectonic 3.0.28 (tectonic)
[01Jan2027 12:39:19.187] [modloading-sync-worker/INFO] [STDOUT/]: [com.AdamNew.dynamicwaters.DynamicWaters:disableTectonicUndergroundRivers:280]: [Dynamic Waters] Successfully disabled Tectonic underground rivers for performance.
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to -266, 384.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 768
[Chunksmith] Radius changed to 768.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at -266, 384 with radius 768.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.272 ms/tick)
The End: 20.000 TPS (0.004 ms/tick)
The Nether: 20.000 TPS (0.003 ms/tick)
Overall: 20.000 TPS (0.285 ms/tick)

```

## Medidas: Pack b, seed 1

- Área medida: 1536 por 1536 blocos, 9312 chunks, centro em -266, 384
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 2694 blocos pelo curso, de -34, -339 a -216, 1016. Largura mediana 25. Desnível 72. Subida no meio do curso: 1 | 3.000 blocos, sem subir morro | não |
| Campo longo | 67% das amostras em campo plano, numa reta de 1450 blocos de -1018, -176 a -212, 1030 | 80% em 1.500 blocos | não |
| Travessia | 17% de 64 caminhadas retas de 1024 blocos sem paredão a cada minuto e sem água larga. Paredões: 6.8 a cada 1.000 blocos. Com água larga: 33% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 11.8% da área. Mar: 0.0%. Água doce: 11.82% |
| Cursos de água doce com mais de 1.000 blocos | 3 |
| Água acima do nível do mar | 5.15% |
| Bioma de rio | 8.56%, maior trecho 1339 blocos |
| Terra plana | 54.6% da terra |
| Maior área plana contínua | 747 blocos de ponta a ponta |
| Bioma de campo | 25.8% da terra |
| Maior campo plano contínuo | 654 blocos de ponta a ponta |
| Altura do chão | mínima 37, média 92.5, 95% abaixo de 207, máxima 298 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2694 | 1367 | 25 | 72 | 1 | 52% |
| 2 | 1404 | 316 | 13 | 28 | 0 | 59% |
| 3 | 1308 | 863 | 23 | 0 | 0 | 62% |
| 4 | 867 | 624 | 18 | 6 | 0 | 58% |
| 5 | 350 | 276 | 9 | 0 | 0 | 58% |

### Estruturas

mina abandonada: 40, câmaras de desafio: 7, portal em ruínas: 6, iglu: 2, cidade ancestral: 1, posto de saqueadores: 1, vila: 1

- Vilas: 1, com 7 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:old_growth_spruce_taiga` | 14.7% | `#365a4c` |
| `minecraft:snowy_plains` | 14.3% | `#f0f6f6` |
| `minecraft:forest` | 11.6% | `#3c8232` |
| `minecraft:taiga` | 8.7% | `#326450` |
| `minecraft:snowy_taiga` | 7.5% | `#96b4aa` |
| `minecraft:plains` | 6.4% | `#96c85a` |
| `minecraft:river` | 6.1% | `#5a96e6` |
| `minecraft:ice_spikes` | 5.9% | `#c8dcfa` |
| `minecraft:frozen_peaks` | 4.4% | `#c8d7f0` |
| `minecraft:dark_forest` | 4.2% | `#285424` |
| `minecraft:old_growth_birch_forest` | 3.4% | `#78aa64` |
| `minecraft:birch_forest` | 2.7% | `#6ea05a` |

### Blocos sem cor definida

`minecraft:azalea` (2), `minecraft:gold_block` (1)

### Imagens

![mapa](b.mundo-1/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-1/analise.jpg)

![biomas](b.mundo-1/biomas.png)
