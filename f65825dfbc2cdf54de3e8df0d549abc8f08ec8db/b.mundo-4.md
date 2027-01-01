# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 74s
- Linha de carga: Done (23.904s)!
- Erros no log: 0
- Avisos no log: 33
- Seed 4: "-2288175403966151820"
- Pré-geração: ok. Raio de 1536 blocos em volta de [0, 0]
- Chunks novos: 37200, em 2646s. Ritmo: 14.1 chunks por segundo
- Tamanho da pasta de regiões: 425 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 20

```
[01Jan2027 12:58:09.130] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "dynamicwaters-15.1.0-neoforge+1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:58:09.150] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "lithostitched-1.8.1-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:58:09.159] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "tectonic-3.0.28-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:58:09.327] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "apollib-1.2.0-neoforge-21.1.jar" [parent: lithostitched-1.8.1-neoforge-21.1.jar, locator: jarinjar, reader: mod manifest]
		Dynamic Waters 15.1.0 (dynamicwaters)
		Lithostitched 1.8.1 (lithostitched)
		Tectonic 3.0.28 (tectonic)
[01Jan2027 12:58:17.594] [modloading-sync-worker/INFO] [STDOUT/]: [com.AdamNew.dynamicwaters.DynamicWaters:disableTectonicUndergroundRivers:280]: [Dynamic Waters] Successfully disabled Tectonic underground rivers for performance.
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
Overworld: 20.000 TPS (0.205 ms/tick)
The End: 20.000 TPS (0.005 ms/tick)
The Nether: 20.000 TPS (0.004 ms/tick)
Overall: 20.000 TPS (0.223 ms/tick)

```

## Medidas: Pack b, seed 4

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 0, 0
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 5300 blocos pelo curso, de 552, -892 a -1256, 1534, segue para fora da área. Largura mediana 52. Desnível 30. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | sim |
| Campo longo | 74% das amostras em campo plano, numa reta de 1500 blocos de -543, -80 a -1376, 1167 | 80% em 1.500 blocos | não |
| Travessia | 19% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.0 a cada 1.000 blocos. Com água larga: 81% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 60.7% da área. Mar: 52.9%. Água doce: 5.82% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 0.97% |
| Bioma de rio | 5.9%, maior trecho 3340 blocos |
| Terra plana | 60.1% da terra |
| Maior área plana contínua | 1500 blocos de ponta a ponta |
| Bioma de campo | 27.2% da terra |
| Maior campo plano contínuo | 597 blocos de ponta a ponta |
| Altura do chão | mínima 12, média 85.2, 95% abaixo de 134, máxima 201 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 5300 | 3026 | 52 | 30 | 0 | 90% |
| 2 | 1186 | 475 | 17 | 0 | 0 | 100% |
| 3 | 923 | 664 | 10 | 59 | 0 | 70% |
| 4 | 838 | 389 | 7 | 37 | 0 | 59% |
| 5 | 715 | 168 | 10 | 21 | 0 | 53% |

### Estruturas

mina abandonada: 122, ruína submersa: 50, naufrágio: 35, câmaras de desafio: 26, portal em ruínas: 17, monumento oceânico: 7, tesouro enterrado: 5, cidade ancestral: 1, fortaleza subterrânea: 1, ruínas de trilha: 1, vila: 1

- Vilas: 1, com 20 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:ocean` | 18.6% | `#2846a0` |
| `minecraft:deep_ocean` | 16.5% | `#1c3282` |
| `minecraft:cold_ocean` | 12.4% | `#3c5aaa` |
| `minecraft:forest` | 10.8% | `#3c8232` |
| `minecraft:dark_forest` | 6.0% | `#285424` |
| `minecraft:river` | 5.9% | `#5a96e6` |
| `minecraft:plains` | 5.2% | `#96c85a` |
| `minecraft:birch_forest` | 4.1% | `#6ea05a` |
| `minecraft:sunflower_plains` | 4.0% | `#b0d25a` |
| `minecraft:deep_cold_ocean` | 3.5% | `#28408c` |
| `minecraft:stony_shore` | 3.3% | `#8c8c8c` |
| `minecraft:old_growth_birch_forest` | 1.8% | `#78aa64` |

### Blocos sem cor definida

`minecraft:azalea` (5)

### Imagens

![mapa](b.mundo-4/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-4/analise.jpg)

![biomas](b.mundo-4/biomas.png)
