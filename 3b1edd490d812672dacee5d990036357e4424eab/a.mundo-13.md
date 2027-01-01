# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 374s
- Linha de carga: Done (330.844s)!
- Erros no log: 1
- Avisos no log: 70
- Arquivos .jar na pasta mods do servidor: 32. Mods de servidor no pack: 32
- Seed 13: "3594120199741451213"
- Pré-geração: ok. Raio de 1536 blocos em volta de [1472, -2960]
- Chunks novos: 37201, em 2254s. Ritmo: 16.5 chunks por segundo
- Tamanho da pasta de regiões: 409 MB
- Mapa: ok

## Primeiros erros

```
177:[01Jan2027 23:07:11.355] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
```

## Linhas observadas

Total: 315

```
[01Jan2027 23:07:03.647] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:07:03.662] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "FarmersDelight-1.21.1-1.3.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:07:03.674] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "firstaid-1.3.8+neoforge1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:07:03.682] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "localweather-1.4.3+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:07:03.687] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "particlerain-4.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:07:03.691] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "SereneSeasons-neoforge-1.21.1-10.1.0.9.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:07:03.703] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "sound-physics-remastered-neoforge-1.21.1-1.5.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:07:03.708] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "Spoiled-neoforge-1.21.1-6.3.0.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 1472, -2960.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 1472, -2960 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.145 ms/tick)
The Nether: 20.000 TPS (0.006 ms/tick)
The End: 20.000 TPS (0.003 ms/tick)
Overall: 20.000 TPS (0.163 ms/tick)

```

## Medidas: Pack a, seed 13

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 1472, -2960
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 4122 blocos pelo leito sem a água subir, da nascente em 2299, -4495 à foz em 537, -1426, segue para fora da área. Largura mediana 46. Desce 19 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 90% das amostras em campo plano, numa reta de 1500 blocos de 736, -3504 a 1983, -2671 | 80% em 1.500 blocos | sim |
| Travessia | 84% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.5 a cada 1.000 blocos. Com água larga: 7% | 75% em 2.000 blocos | sim |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 5.6% da área. Mar: 0.0%. Água doce: 5.64% |
| Cursos de água doce com mais de 1.000 blocos | 3 |
| Água acima do nível do mar | 5.55% |
| Bioma de rio | 6.57%, maior trecho 3948 blocos |
| Terra plana | 56.2% da terra |
| Maior área plana contínua | 3713 blocos de ponta a ponta |
| Bioma de campo | 33.4% da terra |
| Maior campo plano contínuo | 1750 blocos de ponta a ponta |
| Altura do chão | mínima 20, média 101.6, 95% abaixo de 142, máxima 215 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 4122 | 3539 | 46 | 19 | 86% |
| 2 | 1350 | 1048 | 15 | 81 | 54% |
| 3 | 1113 | 961 | 15 | 12 | 83% |
| 4 | 869 | 731 | 7 | 42 | 42% |
| 5 | 609 | 548 | 49 | 0 | 38% |

### Estruturas

mina abandonada: 134, câmaras de desafio: 27, portal em ruínas: 24, iglu: 16, vila: 9, ruínas de trilha: 8, cidade ancestral: 7, posto de saqueadores: 4

- Vilas: 9, com 170 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:snowy_plains` | 29.0% | `#f0f6f6` |
| `minecraft:taiga` | 17.8% | `#326450` |
| `minecraft:snowy_taiga` | 16.3% | `#96b4aa` |
| `minecraft:grove` | 8.5% | `#bed2c8` |
| `minecraft:frozen_river` | 4.8% | `#aac8f0` |
| `minecraft:forest` | 4.0% | `#3c8232` |
| `minecraft:ice_spikes` | 3.9% | `#c8dcfa` |
| `minecraft:old_growth_spruce_taiga` | 2.8% | `#365a4c` |
| `minecraft:old_growth_pine_taiga` | 2.6% | `#3c6046` |
| `minecraft:plains` | 1.9% | `#96c85a` |
| `minecraft:river` | 1.8% | `#5a96e6` |
| `minecraft:snowy_slopes` | 1.8% | `#e1ebf0` |

### Blocos sem cor definida

`survivalistessentials:andesite_loose_rock` (9242), `survivalistessentials:granite_loose_rock` (8174), `survivalistessentials:diorite_loose_rock` (6641), `farmersdelight:wild_potatoes` (440), `farmersdelight:wild_carrots` (176), `minecraft:azalea` (137), `farmersdelight:wild_onions` (134), `minecraft:flowering_azalea` (102), `farmersdelight:onions` (98), `farmersdelight:cabbages` (25), `farmersdelight:organic_compost` (11), `minecraft:diorite_wall` (11), `farmersdelight:tomatoes` (9), `minecraft:crying_obsidian` (3), `minecraft:iron_bars` (3)

### Imagens

![mapa](a.mundo-13/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-13/analise.jpg)

![biomas](a.mundo-13/biomas.png)
