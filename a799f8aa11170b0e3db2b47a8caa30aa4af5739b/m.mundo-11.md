# Teste de mundo

- Resultado: OK
- Pack m, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 363s
- Linha de carga: Done (317.217s)!
- Erros no log: 1
- Avisos no log: 79
- Arquivos .jar na pasta mods do servidor: 32. Mods de servidor no pack: 32
- Seed 11: "-1032081847764844335"
- Pré-geração: ok. Raio de 1536 blocos em volta de [0, 0]
- Chunks novos: 36990, em 2963s. Ritmo: 12.5 chunks por segundo
- Tamanho da pasta de regiões: 376 MB
- Mapa: ok

## Primeiros erros

```
255:[01Jan2027 21:07:10.508] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
```

## Linhas observadas

Total: 483

```
[01Jan2027 21:07:01.010] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:07:01.021] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "exotic_worlds-1.7.9+mc1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:07:01.025] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "FarmersDelight-1.21.1-1.3.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:07:01.035] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "firstaid-1.3.8+neoforge1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:07:01.046] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "particlerain-4.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:07:01.051] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "SereneSeasons-neoforge-1.21.1-10.1.0.9.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:07:01.061] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "sound-physics-remastered-neoforge-1.21.1-1.5.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:07:01.065] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "Spoiled-neoforge-1.21.1-6.3.0.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
```

## Comandos no servidor

```
> cs center 0 0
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
Overworld: 20.000 TPS (0.174 ms/tick)
The Nether: 20.000 TPS (0.007 ms/tick)
The End: 20.000 TPS (0.004 ms/tick)
Overall: 20.000 TPS (0.194 ms/tick)

```

## Medidas: Pack m, seed 11

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 0, 0
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 793 blocos pelo leito sem a água subir, da nascente em -1393, -1127 à foz em -885, -1167. Largura mediana 13. Desce 42 blocos | 3.000 blocos, sem subir morro | não |
| Campo longo | 55% das amostras em campo plano, numa reta de 1500 blocos de -459, -416 a -1520, 645 | 80% em 1.500 blocos | não |
| Travessia | 1% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 3.0 a cada 1.000 blocos. Com água larga: 99% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 45.9% da área. Mar: 42.4%. Água doce: 2.37% |
| Cursos de água doce com mais de 1.000 blocos | 0 |
| Água acima do nível do mar | 2.14% |
| Bioma de rio | 4.58%, maior trecho 759 blocos |
| Terra plana | 41.6% da terra |
| Maior área plana contínua | 1054 blocos de ponta a ponta |
| Bioma de campo | 19.0% da terra |
| Maior campo plano contínuo | 773 blocos de ponta a ponta |
| Altura do chão | mínima 11, média 94.9, 95% abaixo de 139, máxima 199 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 793 | 510 | 13 | 42 | 99% |
| 2 | 662 | 462 | 15 | 14 | 100% |
| 3 | 541 | 457 | 48 | 49 | 85% |
| 4 | 500 | 341 | 10 | 43 | 100% |
| 5 | 477 | 289 | 11 | 66 | 100% |

### Estruturas

mina abandonada: 144, ruína submersa: 35, câmaras de desafio: 28, naufrágio: 24, portal em ruínas: 20, monumento oceânico: 8, cidade ancestral: 7, vila: 6, ruínas de trilha: 4, iglu: 2, tesouro enterrado: 2, fortaleza subterrânea: 1, pirâmide do deserto: 1, templo da selva: 1

- Vilas: 6, com 81 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 4%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:deep_ocean` | 14.2% | `#1c3282` |
| `minecraft:forest` | 9.4% | `#3c8232` |
| `minecraft:ocean` | 6.8% | `#2846a0` |
| `minecraft:deep_frozen_ocean` | 5.6% | `#788cc8` |
| `minecraft:savanna` | 4.6% | `#b4aa50` |
| `minecraft:dark_forest` | 4.2% | `#285424` |
| `minecraft:deep_cold_ocean` | 4.0% | `#28408c` |
| `minecraft:river` | 3.9% | `#5a96e6` |
| `minecraft:old_growth_birch_forest` | 3.7% | `#78aa64` |
| `minecraft:mushroom_fields` | 3.6% | `#a06e96` |
| `minecraft:desert` | 3.5% | `#e6d28c` |
| `minecraft:cold_ocean` | 3.3% | `#3c5aaa` |

### Blocos sem cor definida

`survivalistessentials:andesite_loose_rock` (4114), `survivalistessentials:diorite_loose_rock` (3822), `survivalistessentials:granite_loose_rock` (3639), `farmersdelight:wild_carrots` (368), `farmersdelight:wild_onions` (281), `farmersdelight:wild_tomatoes` (269), `farmersdelight:wild_potatoes` (154), `minecraft:azalea` (122), `minecraft:flowering_azalea` (63), `farmersdelight:onions` (22), `farmersdelight:wild_cabbages` (15), `minecraft:sea_pickle` (11), `minecraft:polished_granite` (8), `farmersdelight:tomatoes` (8), `farmersdelight:wild_rice` (5)

### Imagens

![mapa](m.mundo-11/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](m.mundo-11/analise.jpg)

![biomas](m.mundo-11/biomas.png)
