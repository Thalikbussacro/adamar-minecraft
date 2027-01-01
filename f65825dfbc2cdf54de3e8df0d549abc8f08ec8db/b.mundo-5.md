# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 71s
- Linha de carga: Done (20.184s)!
- Erros no log: 0
- Avisos no log: 39
- Seed 5: "6601428837519920043"
- Pré-geração: ok. Raio de 1536 blocos em volta de [16, -16]
- Chunks novos: 37200, em 3792s. Ritmo: 9.8 chunks por segundo
- Tamanho da pasta de regiões: 405 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 20

```
[01Jan2027 13:45:29.979] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "dynamicwaters-15.1.0-neoforge+1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 13:45:30.000] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "lithostitched-1.8.1-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 13:45:30.011] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "tectonic-3.0.28-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 13:45:30.150] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "apollib-1.2.0-neoforge-21.1.jar" [parent: lithostitched-1.8.1-neoforge-21.1.jar, locator: jarinjar, reader: mod manifest]
		Dynamic Waters 15.1.0 (dynamicwaters)
		Lithostitched 1.8.1 (lithostitched)
		Tectonic 3.0.28 (tectonic)
[01Jan2027 13:45:38.573] [modloading-sync-worker/INFO] [STDOUT/]: [com.AdamNew.dynamicwaters.DynamicWaters:disableTectonicUndergroundRivers:280]: [Dynamic Waters] Successfully disabled Tectonic underground rivers for performance.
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
Overworld: 20.000 TPS (0.163 ms/tick)
The End: 20.000 TPS (0.005 ms/tick)
The Nether: 20.000 TPS (0.004 ms/tick)
Overall: 20.000 TPS (0.185 ms/tick)

```

## Medidas: Pack b, seed 5

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 16, -16
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 698 blocos pelo curso, de -1338, 225 a -1351, 627. Largura mediana 7. Desnível 41. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | não |
| Campo longo | 61% das amostras em campo plano, numa reta de 1500 blocos de -1520, 512 a -20, 512 | 80% em 1.500 blocos | não |
| Travessia | 0% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.5 a cada 1.000 blocos. Com água larga: 100% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 82.6% da área. Mar: 80.5%. Água doce: 0.61% |
| Cursos de água doce com mais de 1.000 blocos | 0 |
| Água acima do nível do mar | 0.47% |
| Bioma de rio | 0.46%, maior trecho 458 blocos |
| Terra plana | 57.6% da terra |
| Maior área plana contínua | 962 blocos de ponta a ponta |
| Bioma de campo | 44.8% da terra |
| Maior campo plano contínuo | 825 blocos de ponta a ponta |
| Altura do chão | mínima -9, média 93.5, 95% abaixo de 130, máxima 207 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 698 | 402 | 7 | 41 | 0 | 59% |
| 2 | 493 | 392 | 9 | 83 | 0 | 70% |
| 3 | 444 | 324 | 7 | 9 | 1 | 60% |
| 4 | 391 | 308 | 7 | 7 | 0 | 64% |
| 5 | 343 | 136 | 5 | 39 | 0 | 71% |

### Estruturas

mina abandonada: 152, ruína submersa: 74, naufrágio: 49, câmaras de desafio: 32, portal em ruínas: 23, monumento oceânico: 13, tesouro enterrado: 4, cidade ancestral: 3, vila: 2, fortaleza subterrânea: 1

- Vilas: 2, com 40 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:deep_lukewarm_ocean` | 32.0% | `#244e96` |
| `minecraft:lukewarm_ocean` | 19.1% | `#3264b4` |
| `minecraft:warm_ocean` | 13.0% | `#3c82c8` |
| `minecraft:deep_ocean` | 5.0% | `#1c3282` |
| `minecraft:ocean` | 4.9% | `#2846a0` |
| `minecraft:savanna` | 4.8% | `#b4aa50` |
| `minecraft:cold_ocean` | 3.4% | `#3c5aaa` |
| `minecraft:deep_cold_ocean` | 2.5% | `#28408c` |
| `minecraft:stony_shore` | 2.3% | `#8c8c8c` |
| `minecraft:forest` | 1.7% | `#3c8232` |
| `minecraft:plains` | 1.5% | `#96c85a` |
| `minecraft:bamboo_jungle` | 1.1% | `#6eb428` |

### Blocos sem cor definida

`minecraft:azalea` (9), `minecraft:polished_granite` (5), `minecraft:flowering_azalea` (5), `minecraft:crying_obsidian` (3), `minecraft:gold_block` (1)

### Imagens

![mapa](b.mundo-5/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-5/analise.jpg)

![biomas](b.mundo-5/biomas.png)
