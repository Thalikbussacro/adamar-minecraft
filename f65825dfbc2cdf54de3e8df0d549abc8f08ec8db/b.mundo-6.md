# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 60s
- Linha de carga: Done (19.203s)!
- Erros no log: 0
- Avisos no log: 34
- Seed 6: "-909157733281446612"
- Pré-geração: ok. Raio de 1536 blocos em volta de [248, -440]
- Chunks novos: 37128, em 3097s. Ritmo: 12.0 chunks por segundo
- Tamanho da pasta de regiões: 444 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 12:58:02.081] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "dynamicwaters-15.1.0-neoforge+1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:58:02.096] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "lithostitched-1.8.1-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:58:02.104] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "tectonic-3.0.28-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:58:02.200] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "apollib-1.2.0-neoforge-21.1.jar" [parent: lithostitched-1.8.1-neoforge-21.1.jar, locator: jarinjar, reader: mod manifest]
		Dynamic Waters 15.1.0 (dynamicwaters)
		Lithostitched 1.8.1 (lithostitched)
		Tectonic 3.0.28 (tectonic)
[01Jan2027 12:58:08.929] [modloading-sync-worker/INFO] [STDOUT/]: [com.AdamNew.dynamicwaters.DynamicWaters:disableTectonicUndergroundRivers:280]: [Dynamic Waters] Successfully disabled Tectonic underground rivers for performance.
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 248, -440.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 248, -440 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.111 ms/tick)
The Nether: 20.000 TPS (0.003 ms/tick)
The End: 20.000 TPS (0.002 ms/tick)
Overall: 20.000 TPS (0.122 ms/tick)

```

## Medidas: Pack b, seed 6

- Área medida: 3072 por 3072 blocos, 37249 chunks, centro em 248, -440
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 2476 blocos pelo curso, de 165, -1330 a -967, -1763. Largura mediana 19. Desnível 205. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | não |
| Campo longo | 45% das amostras em campo plano, numa reta de 1500 blocos de 854, -1752 a 280, -366 | 80% em 1.500 blocos | não |
| Travessia | 14% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.0 a cada 1.000 blocos. Com água larga: 82% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 62.3% da área. Mar: 57.9%. Água doce: 3.61% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 2.84% |
| Bioma de rio | 2.92%, maior trecho 1337 blocos |
| Terra plana | 49.0% da terra |
| Maior área plana contínua | 1245 blocos de ponta a ponta |
| Bioma de campo | 16.1% da terra |
| Maior campo plano contínuo | 714 blocos de ponta a ponta |
| Altura do chão | mínima 45, média 118.4, 95% abaixo de 216, máxima 302 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2476 | 1212 | 19 | 205 | 0 | 49% |
| 2 | 2094 | 1579 | 15 | 144 | 9 | 60% |
| 3 | 910 | 471 | 11 | 34 | 0 | 53% |
| 4 | 747 | 546 | 9 | 126 | 0 | 57% |
| 5 | 652 | 124 | 8 | 49 | 0 | 61% |

### Estruturas

mina abandonada: 140, ruína submersa: 61, naufrágio: 40, câmaras de desafio: 27, portal em ruínas: 21, cidade ancestral: 11, monumento oceânico: 7, ruínas de trilha: 2, fortaleza subterrânea: 1, vila: 1

- Vilas: 1, com 9 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:ocean` | 17.9% | `#2846a0` |
| `minecraft:lukewarm_ocean` | 13.8% | `#3264b4` |
| `minecraft:deep_lukewarm_ocean` | 10.6% | `#244e96` |
| `minecraft:dark_forest` | 8.1% | `#285424` |
| `minecraft:warm_ocean` | 6.2% | `#3c82c8` |
| `minecraft:forest` | 5.4% | `#3c8232` |
| `minecraft:deep_ocean` | 4.8% | `#1c3282` |
| `minecraft:cold_ocean` | 3.6% | `#3c5aaa` |
| `minecraft:old_growth_pine_taiga` | 3.5% | `#3c6046` |
| `minecraft:birch_forest` | 3.1% | `#6ea05a` |
| `minecraft:meadow` | 2.7% | `#82c882` |
| `minecraft:river` | 2.7% | `#5a96e6` |

### Blocos sem cor definida

`minecraft:azalea` (31), `minecraft:flowering_azalea` (10), `minecraft:bee_nest` (2), `minecraft:suspicious_gravel` (2), `minecraft:gold_block` (1)

### Imagens

![mapa](b.mundo-6/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-6/analise.jpg)

![biomas](b.mundo-6/biomas.png)
