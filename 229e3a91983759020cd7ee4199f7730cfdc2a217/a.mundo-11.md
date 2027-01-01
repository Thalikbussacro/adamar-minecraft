# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 384s
- Linha de carga: Done (337.956s)!
- Erros no log: 2
- Avisos no log: 68
- Arquivos .jar na pasta mods do servidor: 31. Mods de servidor no pack: 31
- Seed 11: "-1032081847764844335"
- Pré-geração: ok. Raio de 1536 blocos em volta de [2256, 4512]
- Chunks novos: 37200, em 2171s. Ritmo: 17.1 chunks por segundo
- Tamanho da pasta de regiões: 394 MB
- Mapa: ok

## Primeiros erros

```
173:[01Jan2027 21:24:50.739] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
1140:[01Jan2027 21:46:42.050] [Worker-Main-2/ERROR] [net.minecraft.world.level.levelgen.feature.MonsterRoomFeature/]: Failed to fetch mob spawner entity at (1090, 22, 3500)
```

## Linhas observadas

Total: 311

```
[01Jan2027 21:24:42.702] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:24:42.716] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "FarmersDelight-1.21.1-1.3.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:24:42.729] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "firstaid-1.3.8+neoforge1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:24:42.741] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "particlerain-4.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:24:42.745] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "SereneSeasons-neoforge-1.21.1-10.1.0.9.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:24:42.755] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "sound-physics-remastered-neoforge-1.21.1-1.5.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:24:42.759] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "Spoiled-neoforge-1.21.1-6.3.0.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:24:42.761] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "StreamsReflowing-1.21.1-neoforge-2.17.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 2256, 4512.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 2256, 4512 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.213 ms/tick)
The End: 20.000 TPS (0.011 ms/tick)
The Nether: 20.000 TPS (0.005 ms/tick)
Overall: 20.000 TPS (0.241 ms/tick)

```

## Medidas: Pack a, seed 11

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 2256, 4512
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 3046 blocos pelo leito sem a água subir, da nascente em 3335, 5721 à foz em 3324, 2977, segue para fora da área. Largura mediana 42. Desce 18 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 87% das amostras em campo plano, numa reta de 1500 blocos de 2112, 2976 a 3612, 2976 | 80% em 1.500 blocos | sim |
| Travessia | 76% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.0 a cada 1.000 blocos. Com água larga: 3% | 75% em 2.000 blocos | sim |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 4.8% da área. Mar: 0.0%. Água doce: 4.76% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 4.36% |
| Bioma de rio | 6.69%, maior trecho 2543 blocos |
| Terra plana | 51.2% da terra |
| Maior área plana contínua | 2660 blocos de ponta a ponta |
| Bioma de campo | 20.6% da terra |
| Maior campo plano contínuo | 1144 blocos de ponta a ponta |
| Altura do chão | mínima 27, média 102.4, 95% abaixo de 152, máxima 213 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 3046 | 2744 | 42 | 18 | 82% |
| 2 | 3038 | 1953 | 23 | 16 | 88% |
| 3 | 553 | 375 | 15 | 64 | 97% |
| 4 | 513 | 320 | 12 | 13 | 99% |
| 5 | 401 | 326 | 38 | 30 | 100% |

### Estruturas

mina abandonada: 140, câmaras de desafio: 24, portal em ruínas: 20, cidade ancestral: 11, vila: 7, ruínas de trilha: 6, posto de saqueadores: 2, fortaleza subterrânea: 1

- Vilas: 7, com 102 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:forest` | 21.4% | `#3c8232` |
| `minecraft:plains` | 14.2% | `#96c85a` |
| `minecraft:taiga` | 10.6% | `#326450` |
| `minecraft:birch_forest` | 10.1% | `#6ea05a` |
| `minecraft:old_growth_birch_forest` | 8.0% | `#78aa64` |
| `minecraft:river` | 6.2% | `#5a96e6` |
| `minecraft:old_growth_spruce_taiga` | 5.0% | `#365a4c` |
| `minecraft:flower_forest` | 3.6% | `#5a9650` |
| `minecraft:eroded_badlands` | 3.2% | `#d2783c` |
| `minecraft:savanna` | 3.2% | `#b4aa50` |
| `minecraft:badlands` | 2.5% | `#c86e32` |
| `minecraft:old_growth_pine_taiga` | 2.2% | `#3c6046` |

### Blocos sem cor definida

`survivalistessentials:diorite_loose_rock` (9054), `survivalistessentials:granite_loose_rock` (8260), `survivalistessentials:andesite_loose_rock` (6709), `farmersdelight:wild_onions` (1288), `farmersdelight:wild_carrots` (1144), `farmersdelight:wild_potatoes` (266), `farmersdelight:wild_tomatoes` (157), `minecraft:azalea` (67), `farmersdelight:onions` (29), `minecraft:flowering_azalea` (27), `farmersdelight:tomatoes` (23), `minecraft:rail` (17), `farmersdelight:organic_compost` (6), `minecraft:crying_obsidian` (6), `minecraft:gold_block` (4)

### Imagens

![mapa](a.mundo-11/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-11/analise.jpg)

![biomas](a.mundo-11/biomas.png)
