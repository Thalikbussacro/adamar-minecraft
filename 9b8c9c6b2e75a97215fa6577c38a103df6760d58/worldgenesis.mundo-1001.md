# Teste de mundo

- Resultado: OK
- Pack worldgenesis, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 312s
- Linha de carga: Done (266.554s)!
- Erros no log: 1
- Avisos no log: 62
- Arquivos .jar na pasta mods do servidor: 32. Mods de servidor no pack: 31
- Seed 1001: "11"
- Pré-geração: ok. Raio de 768 blocos em volta de [0, 0]
- Chunks novos: 9360, em 523s. Ritmo: 17.9 chunks por segundo
- Tamanho da pasta de regiões: 99 MB
- Mapa: ok

## Primeiros erros

```
175:[02Jan2027 14:45:36.663] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
```

## Linhas observadas

Total: 195

```
[02Jan2027 14:45:29.059] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 14:45:29.072] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "FarmersDelight-1.21.1-1.3.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 14:45:29.084] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "firstaid-1.3.8+neoforge1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 14:45:29.095] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "particlerain-4.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 14:45:29.100] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "SereneSeasons-neoforge-1.21.1-10.1.0.9.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 14:45:29.110] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "sound-physics-remastered-neoforge-1.21.1-1.5.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 14:45:29.115] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "Spoiled-neoforge-1.21.1-6.3.0.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 14:45:29.117] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "StreamsReflowing-1.21.1-neoforge-2.17.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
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
Overworld: 20.000 TPS (0.219 ms/tick)
The Nether: 20.000 TPS (0.009 ms/tick)
The End: 20.000 TPS (0.005 ms/tick)
Overall: 20.000 TPS (0.246 ms/tick)

```

## Medidas: Pack worldgenesis, seed 1001

- Área medida: 1536 por 1536 blocos, 9216 chunks, centro em 0, 0
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 567 blocos pelo leito sem a água subir, da nascente em -608, 40 à foz em -619, 217. Largura mediana 30. Desce 8 blocos | 3.000 blocos, sem subir morro | não |
| Campo longo | 87% das amostras em campo plano, numa reta de 1450 blocos de 654, 224 a -768, 507 | 80% em 1.500 blocos | não |
| Travessia | 72% de 96 caminhadas retas de 1024 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.0 a cada 1.000 blocos. Com água larga: 1% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 3.1% da área. Mar: 1.6%. Água doce: 1.27% |
| Cursos de água doce com mais de 1.000 blocos | 0 |
| Água acima do nível do mar | 1.24% |
| Bioma de rio | 2.77%, maior trecho 468 blocos |
| Terra plana | 69.4% da terra |
| Maior área plana contínua | 2172 blocos de ponta a ponta |
| Bioma de campo | 64.4% da terra |
| Maior campo plano contínuo | 1373 blocos de ponta a ponta |
| Altura do chão | mínima 8, média 83.8, 95% abaixo de 118, máxima 152 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 567 | 177 | 30 | 8 | 100% |
| 2 | 491 | 224 | 10 | 18 | 98% |
| 3 | 204 | 133 | 6 | 14 | 98% |
| 4 | 128 | 120 | 3 | 9 | 100% |
| 5 | 95 | 83 | 3 | 18 | 99% |

### Estruturas

mina abandonada: 29, câmaras de desafio: 8, portal em ruínas: 5, vila: 5, ruína submersa: 1

- Vilas: 5, com 62 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 2%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:plains` | 30.1% | `#96c85a` |
| `minecraft:forest` | 28.0% | `#3c8232` |
| `minecraft:savanna` | 21.1% | `#b4aa50` |
| `minecraft:sunflower_plains` | 11.3% | `#b0d25a` |
| `minecraft:flower_forest` | 3.7% | `#5a9650` |
| `minecraft:river` | 2.8% | `#5a96e6` |
| `minecraft:cold_ocean` | 1.2% | `#3c5aaa` |
| `minecraft:old_growth_birch_forest` | 0.8% | `#78aa64` |
| `minecraft:beach` | 0.4% | `#ece0aa` |
| `minecraft:ocean` | 0.3% | `#2846a0` |
| `minecraft:desert` | 0.2% | `#e6d28c` |
| `minecraft:birch_forest` | 0.1% | `#6ea05a` |

### Blocos sem cor definida

`survivalistessentials:diorite_loose_rock` (3031), `survivalistessentials:andesite_loose_rock` (2410), `survivalistessentials:granite_loose_rock` (2248), `farmersdelight:wild_carrots` (416), `farmersdelight:wild_onions` (321), `farmersdelight:wild_tomatoes` (156), `farmersdelight:wild_beetroots` (14), `farmersdelight:tomatoes` (13), `farmersdelight:onions` (11), `farmersdelight:cabbages` (5), `minecraft:ladder` (1), `minecraft:crying_obsidian` (1)

### Imagens

![mapa](worldgenesis.mundo-1001/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](worldgenesis.mundo-1001/analise.jpg)

![biomas](worldgenesis.mundo-1001/biomas.png)
