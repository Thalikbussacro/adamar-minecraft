# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 71s
- Linha de carga: Done (24.682s)!
- Erros no log: 0
- Avisos no log: 36
- Seed 3: "1947305586212098431"
- Pré-geração: ok. Raio de 1536 blocos em volta de [16, -16]
- Chunks novos: 37200, em 2944s. Ritmo: 12.6 chunks por segundo
- Tamanho da pasta de regiões: 424 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 20

```
[01Jan2027 12:58:01.884] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "dynamicwaters-15.1.0-neoforge+1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:58:01.899] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "lithostitched-1.8.1-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:58:01.907] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "tectonic-3.0.28-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:58:02.013] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "apollib-1.2.0-neoforge-21.1.jar" [parent: lithostitched-1.8.1-neoforge-21.1.jar, locator: jarinjar, reader: mod manifest]
		Dynamic Waters 15.1.0 (dynamicwaters)
		Lithostitched 1.8.1 (lithostitched)
		Tectonic 3.0.28 (tectonic)
[01Jan2027 12:58:08.774] [modloading-sync-worker/INFO] [STDOUT/]: [com.AdamNew.dynamicwaters.DynamicWaters:disableTectonicUndergroundRivers:280]: [Dynamic Waters] Successfully disabled Tectonic underground rivers for performance.
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 16, -16.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 16, -16 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.118 ms/tick)
The Nether: 20.000 TPS (0.004 ms/tick)
The End: 20.000 TPS (0.003 ms/tick)
Overall: 20.000 TPS (0.132 ms/tick)

```

## Medidas: Pack b, seed 3

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 16, -16
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 5174 blocos pelo curso, de 1167, -912 a -1441, 1480. Largura mediana 29. Desnível 71. Subida no meio do curso: 1 | 3.000 blocos, sem subir morro | sim |
| Campo longo | 81% das amostras em campo plano, numa reta de 1500 blocos de -1440, -1280 a 60, -1280 | 80% em 1.500 blocos | sim |
| Travessia | 66% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.0 a cada 1.000 blocos. Com água larga: 25% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 12.7% da área. Mar: 0.1%. Água doce: 12.55% |
| Cursos de água doce com mais de 1.000 blocos | 8 |
| Água acima do nível do mar | 8.69% |
| Bioma de rio | 9.87%, maior trecho 2509 blocos |
| Terra plana | 52.6% da terra |
| Maior área plana contínua | 1674 blocos de ponta a ponta |
| Bioma de campo | 17.0% da terra |
| Maior campo plano contínuo | 649 blocos de ponta a ponta |
| Altura do chão | mínima 52, média 107.0, 95% abaixo de 219, máxima 301 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 5174 | 3539 | 29 | 71 | 1 | 49% |
| 2 | 2770 | 1440 | 25 | 166 | 0 | 82% |
| 3 | 2302 | 1239 | 21 | 46 | 0 | 58% |
| 4 | 1618 | 271 | 13 | 25 | 0 | 49% |
| 5 | 1398 | 360 | 18 | 27 | 0 | 52% |

### Estruturas

mina abandonada: 100, câmaras de desafio: 22, portal em ruínas: 14, cidade ancestral: 13, pirâmide do deserto: 6, vila: 4, tesouro enterrado: 2, posto de saqueadores: 1

- Vilas: 4, com 49 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 2%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:desert` | 29.6% | `#e6d28c` |
| `minecraft:wooded_badlands` | 12.8% | `#b48246` |
| `minecraft:river` | 9.9% | `#5a96e6` |
| `minecraft:badlands` | 9.3% | `#c86e32` |
| `minecraft:forest` | 5.9% | `#3c8232` |
| `minecraft:plains` | 5.8% | `#96c85a` |
| `minecraft:eroded_badlands` | 5.7% | `#d2783c` |
| `minecraft:savanna_plateau` | 4.9% | `#aaa05a` |
| `minecraft:mangrove_swamp` | 4.9% | `#466e46` |
| `minecraft:savanna` | 4.4% | `#b4aa50` |
| `minecraft:stony_peaks` | 2.9% | `#a0a0a0` |
| `minecraft:sparse_jungle` | 1.2% | `#64aa32` |

### Blocos sem cor definida

`minecraft:sea_pickle` (114), `minecraft:rail` (31), `minecraft:potted_cactus` (20), `minecraft:iron_bars` (13), `minecraft:gold_block` (10), `minecraft:crying_obsidian` (8), `minecraft:carved_pumpkin` (6), `minecraft:azalea` (5), `minecraft:spawner` (1)

### Imagens

![mapa](b.mundo-3/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-3/analise.jpg)

![biomas](b.mundo-3/biomas.png)
