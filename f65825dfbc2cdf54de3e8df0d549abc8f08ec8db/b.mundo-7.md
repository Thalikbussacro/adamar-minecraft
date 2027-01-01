# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 51s
- Linha de carga: Done (11.869s)!
- Erros no log: 0
- Avisos no log: 34
- Seed 7: "3175520986447038219"
- Pré-geração: ok. Raio de 1536 blocos em volta de [96, -528]
- Chunks novos: 37200, em 2824s. Ritmo: 13.2 chunks por segundo
- Tamanho da pasta de regiões: 428 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 12:57:58.855] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "dynamicwaters-15.1.0-neoforge+1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:57:58.873] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "lithostitched-1.8.1-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:57:58.880] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "tectonic-3.0.28-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:57:58.994] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "apollib-1.2.0-neoforge-21.1.jar" [parent: lithostitched-1.8.1-neoforge-21.1.jar, locator: jarinjar, reader: mod manifest]
		Dynamic Waters 15.1.0 (dynamicwaters)
		Lithostitched 1.8.1 (lithostitched)
		Tectonic 3.0.28 (tectonic)
[01Jan2027 12:58:05.198] [modloading-sync-worker/INFO] [STDOUT/]: [com.AdamNew.dynamicwaters.DynamicWaters:disableTectonicUndergroundRivers:280]: [Dynamic Waters] Successfully disabled Tectonic underground rivers for performance.
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 96, -528.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 96, -528 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.157 ms/tick)
The End: 20.000 TPS (0.004 ms/tick)
The Nether: 20.000 TPS (0.003 ms/tick)
Overall: 20.000 TPS (0.173 ms/tick)

```

## Medidas: Pack b, seed 7

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 96, -528
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 1416 blocos pelo curso, de 1191, -2063 a 1532, -1373, segue para fora da área. Largura mediana 7. Desnível 21. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | não |
| Campo longo | 84% das amostras em campo plano, numa reta de 1500 blocos de 1301, -1984 a 1008, -513 | 80% em 1.500 blocos | sim |
| Travessia | 0% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 0.0 a cada 1.000 blocos. Com água larga: 100% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 70.0% da área. Mar: 64.3%. Água doce: 3.03% |
| Cursos de água doce com mais de 1.000 blocos | 4 |
| Água acima do nível do mar | 0.58% |
| Bioma de rio | 2.17%, maior trecho 959 blocos |
| Terra plana | 79.4% da terra |
| Maior área plana contínua | 1727 blocos de ponta a ponta |
| Bioma de campo | 25.5% da terra |
| Maior campo plano contínuo | 1063 blocos de ponta a ponta |
| Altura do chão | mínima 34, média 71.1, 95% abaixo de 103, máxima 150 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1416 | 770 | 7 | 21 | 0 | 47% |
| 2 | 1285 | 629 | 21 | 6 | 0 | 75% |
| 3 | 1131 | 748 | 8 | 10 | 0 | 52% |
| 4 | 1048 | 534 | 11 | 8 | 0 | 31% |
| 5 | 875 | 650 | 25 | 0 | 0 | 94% |

### Estruturas

mina abandonada: 136, ruína submersa: 50, naufrágio: 46, câmaras de desafio: 31, portal em ruínas: 23, tesouro enterrado: 22, monumento oceânico: 7, vila: 2, cabana do pântano: 1, fortaleza subterrânea: 1

- Vilas: 2, com 29 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:ocean` | 30.8% | `#2846a0` |
| `minecraft:deep_lukewarm_ocean` | 11.3% | `#244e96` |
| `minecraft:lukewarm_ocean` | 9.2% | `#3264b4` |
| `minecraft:deep_ocean` | 7.9% | `#1c3282` |
| `minecraft:plains` | 5.8% | `#96c85a` |
| `minecraft:dark_forest` | 5.7% | `#285424` |
| `minecraft:beach` | 5.6% | `#ece0aa` |
| `minecraft:forest` | 3.7% | `#3c8232` |
| `minecraft:cold_ocean` | 3.1% | `#3c5aaa` |
| `minecraft:birch_forest` | 2.6% | `#6ea05a` |
| `minecraft:old_growth_birch_forest` | 2.3% | `#78aa64` |
| `minecraft:river` | 2.2% | `#5a96e6` |

### Blocos sem cor definida

`minecraft:crying_obsidian` (5), `minecraft:gold_block` (3), `minecraft:bee_nest` (2), `minecraft:iron_bars` (1)

### Imagens

![mapa](b.mundo-7/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-7/analise.jpg)

![biomas](b.mundo-7/biomas.png)
