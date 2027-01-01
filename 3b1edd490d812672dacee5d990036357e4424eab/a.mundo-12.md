# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 464s
- Linha de carga: Done (420.611s)!
- Erros no log: 1
- Avisos no log: 66
- Arquivos .jar na pasta mods do servidor: 32. Mods de servidor no pack: 32
- Seed 12: "5724823806532320477"
- Pré-geração: ok. Raio de 1536 blocos em volta de [1168, 1136]
- Chunks novos: 37200, em 2226s. Ritmo: 16.7 chunks por segundo
- Tamanho da pasta de regiões: 387 MB
- Mapa: ok

## Primeiros erros

```
177:[01Jan2027 23:07:07.797] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
```

## Linhas observadas

Total: 271

```
[01Jan2027 23:07:00.292] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:07:00.304] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "FarmersDelight-1.21.1-1.3.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:07:00.314] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "firstaid-1.3.8+neoforge1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:07:00.322] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "localweather-1.4.3+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:07:00.327] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "particlerain-4.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:07:00.330] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "SereneSeasons-neoforge-1.21.1-10.1.0.9.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:07:00.341] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "sound-physics-remastered-neoforge-1.21.1-1.5.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:07:00.345] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "Spoiled-neoforge-1.21.1-6.3.0.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 1168, 1136.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 1168, 1136 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.160 ms/tick)
The End: 20.000 TPS (0.007 ms/tick)
The Nether: 20.000 TPS (0.004 ms/tick)
Overall: 20.000 TPS (0.181 ms/tick)

```

## Medidas: Pack a, seed 12

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 1168, 1136
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 1866 blocos pelo leito sem a água subir, da nascente em 658, 1354 à foz em -367, 941, segue para fora da área. Largura mediana 38. Desce 42 blocos | 3.000 blocos, sem subir morro | não |
| Campo longo | 94% das amostras em campo plano, numa reta de 1500 blocos de 480, 2032 a 1951, 2325 | 80% em 1.500 blocos | sim |
| Travessia | 67% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.0 a cada 1.000 blocos. Com água larga: 4% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 3.7% da área. Mar: 0.0%. Água doce: 3.67% |
| Cursos de água doce com mais de 1.000 blocos | 3 |
| Água acima do nível do mar | 3.67% |
| Bioma de rio | 5.16%, maior trecho 1834 blocos |
| Terra plana | 50.4% da terra |
| Maior área plana contínua | 3837 blocos de ponta a ponta |
| Bioma de campo | 30.4% da terra |
| Maior campo plano contínuo | 2150 blocos de ponta a ponta |
| Altura do chão | mínima -21, média 103.7, 95% abaixo de 149, máxima 198 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 1866 | 1105 | 38 | 42 | 76% |
| 2 | 1758 | 1384 | 16 | 15 | 71% |
| 3 | 1002 | 884 | 19 | 3 | 89% |
| 4 | 593 | 385 | 13 | 18 | 100% |
| 5 | 428 | 383 | 15 | 12 | 85% |

### Estruturas

mina abandonada: 133, portal em ruínas: 23, câmaras de desafio: 21, cidade ancestral: 12, vila: 12, pirâmide do deserto: 5, posto de saqueadores: 5, fortaleza subterrânea: 1, ruínas de trilha: 1, templo da selva: 1

- Vilas: 12, com 168 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 1%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:forest` | 20.7% | `#3c8232` |
| `minecraft:plains` | 17.3% | `#96c85a` |
| `minecraft:desert` | 13.1% | `#e6d28c` |
| `minecraft:savanna` | 11.0% | `#b4aa50` |
| `minecraft:birch_forest` | 7.1% | `#6ea05a` |
| `minecraft:taiga` | 6.2% | `#326450` |
| `minecraft:river` | 4.8% | `#5a96e6` |
| `minecraft:old_growth_birch_forest` | 3.7% | `#78aa64` |
| `minecraft:jungle` | 3.2% | `#3ca01e` |
| `minecraft:grove` | 2.2% | `#bed2c8` |
| `minecraft:snowy_taiga` | 1.6% | `#96b4aa` |
| `minecraft:snowy_slopes` | 1.4% | `#e1ebf0` |

### Blocos sem cor definida

`survivalistessentials:andesite_loose_rock` (8501), `survivalistessentials:diorite_loose_rock` (8472), `survivalistessentials:granite_loose_rock` (6324), `farmersdelight:wild_tomatoes` (834), `farmersdelight:wild_onions` (807), `farmersdelight:wild_carrots` (748), `farmersdelight:wild_potatoes` (176), `minecraft:azalea` (79), `farmersdelight:tomatoes` (64), `farmersdelight:cabbages` (44), `minecraft:flowering_azalea` (39), `farmersdelight:onions` (25), `minecraft:crying_obsidian` (19), `minecraft:potted_cactus` (11), `minecraft:gold_block` (6)

### Imagens

![mapa](a.mundo-12/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-12/analise.jpg)

![biomas](a.mundo-12/biomas.png)
