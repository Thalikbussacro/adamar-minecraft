# Teste de mundo

- Resultado: OK
- Pack worldgenesis, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 312s
- Linha de carga: Done (263.502s)!
- Erros no log: 1
- Avisos no log: 63
- Arquivos .jar na pasta mods do servidor: 32. Mods de servidor no pack: 31
- Seed 1001: "11"
- Pré-geração: ok. Raio de 768 blocos em volta de [0, 0]
- Chunks novos: 9360, em 474s. Ritmo: 19.7 chunks por segundo
- Tamanho da pasta de regiões: 103 MB
- Mapa: ok

## Primeiros erros

```
175:[02Jan2027 15:37:00.928] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
```

## Linhas observadas

Total: 195

```
[02Jan2027 15:36:54.092] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 15:36:54.106] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "FarmersDelight-1.21.1-1.3.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 15:36:54.116] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "firstaid-1.3.8+neoforge1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 15:36:54.126] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "particlerain-4.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 15:36:54.130] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "SereneSeasons-neoforge-1.21.1-10.1.0.9.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 15:36:54.140] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "sound-physics-remastered-neoforge-1.21.1-1.5.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 15:36:54.144] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "Spoiled-neoforge-1.21.1-6.3.0.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 15:36:54.146] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "StreamsReflowing-1.21.1-neoforge-2.17.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 0, 0.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 768
[Chunksmith] Radius changed to 768.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 0, 0 with radius 768.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.166 ms/tick)
The End: 20.000 TPS (0.006 ms/tick)
The Nether: 20.000 TPS (0.003 ms/tick)
Overall: 20.000 TPS (0.183 ms/tick)

```

## Medidas: Pack worldgenesis, seed 1001

- Área medida: 1536 por 1536 blocos, 9216 chunks, centro em 0, 0
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 550 blocos pelo leito sem a água subir, da nascente em -619, 217 à foz em -600, -48. Largura mediana 29. Desce 0 blocos | 3.000 blocos, sem subir morro | não |
| Campo longo | 83% das amostras em campo plano, numa reta de 1450 blocos de 32, -704 a 32, 746 | 80% em 1.500 blocos | não |
| Travessia | 69% de 96 caminhadas retas de 1024 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.4 a cada 1.000 blocos. Com água larga: 5% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 9.9% da área. Mar: 7.3%. Água doce: 2.22% |
| Cursos de água doce com mais de 1.000 blocos | 0 |
| Água acima do nível do mar | 1.41% |
| Bioma de rio | 3.5%, maior trecho 454 blocos |
| Terra plana | 69.1% da terra |
| Maior área plana contínua | 2172 blocos de ponta a ponta |
| Bioma de campo | 53.0% da terra |
| Maior campo plano contínuo | 1425 blocos de ponta a ponta |
| Altura do chão | mínima 8, média 83.3, 95% abaixo de 117, máxima 145 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 550 | 266 | 29 | 0 | 100% |
| 2 | 415 | 272 | 12 | 22 | 100% |
| 3 | 291 | 276 | 49 | 0 | 0% |
| 4 | 258 | 181 | 5 | 6 | 100% |
| 5 | 235 | 145 | 8 | 10 | 100% |

### Estruturas

mina abandonada: 29, câmaras de desafio: 8, portal em ruínas: 5, naufrágio: 2, tesouro enterrado: 2, vila: 1

- Vilas: 1, com 11 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:forest` | 31.1% | `#3c8232` |
| `minecraft:plains` | 25.6% | `#96c85a` |
| `minecraft:sunflower_plains` | 11.7% | `#b0d25a` |
| `minecraft:savanna` | 10.4% | `#b4aa50` |
| `minecraft:ocean` | 6.2% | `#2846a0` |
| `minecraft:birch_forest` | 5.0% | `#6ea05a` |
| `minecraft:river` | 3.5% | `#5a96e6` |
| `minecraft:flower_forest` | 2.1% | `#5a9650` |
| `minecraft:old_growth_birch_forest` | 2.0% | `#78aa64` |
| `minecraft:beach` | 1.8% | `#ece0aa` |
| `minecraft:cold_ocean` | 0.5% | `#3c5aaa` |

### Blocos sem cor definida

`survivalistessentials:diorite_loose_rock` (2780), `survivalistessentials:andesite_loose_rock` (2268), `survivalistessentials:granite_loose_rock` (1885), `farmersdelight:wild_carrots` (409), `farmersdelight:wild_onions` (335), `farmersdelight:wild_tomatoes` (102), `farmersdelight:organic_compost` (2), `minecraft:crying_obsidian` (1), `farmersdelight:tomatoes` (1), `farmersdelight:onions` (1)

### Imagens

![mapa](worldgenesis.mundo-1001/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](worldgenesis.mundo-1001/analise.jpg)

![biomas](worldgenesis.mundo-1001/biomas.png)
