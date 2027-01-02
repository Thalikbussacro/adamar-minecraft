# Teste de mundo

- Resultado: OK
- Pack bt, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 51s
- Linha de carga: Done (14.333s)!
- Erros no log: 1
- Avisos no log: 73
- Arquivos .jar na pasta mods do servidor: 33. Mods de servidor no pack: 33
- Seed 11: "-1032081847764844335"
- Pré-geração: ok. Raio de 1536 blocos em volta de [0, 0]
- Chunks novos: 36757, em 2963s. Ritmo: 12.4 chunks por segundo
- Tamanho da pasta de regiões: 375 MB
- Mapa: ok

## Primeiros erros

```
262:[02Jan2027 13:56:27.659] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
```

## Linhas observadas

Total: 20

```
[02Jan2027 13:56:19.119] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "dynamicwaters-15.1.0-neoforge+1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 13:56:19.141] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "lithostitched-1.8.1-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 13:56:19.170] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "tectonic-3.0.28-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 13:56:19.376] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "apollib-1.2.0-neoforge-21.1.jar" [parent: lithostitched-1.8.1-neoforge-21.1.jar, locator: jarinjar, reader: mod manifest]
		Dynamic Waters 15.1.0 (dynamicwaters)
		Lithostitched 1.8.1 (lithostitched)
		Tectonic 3.0.28 (tectonic)
[02Jan2027 13:56:20.798] [main/INFO] [com.exoticworlds.compat.lithostitched.LithostitchedMixinPlugin/]: [ew/lithostitched-compat] gate lithostitched_present=true admitted=true mixins=6 classes=19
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
Overworld: 20.000 TPS (0.226 ms/tick)
The Nether: 20.000 TPS (0.007 ms/tick)
The End: 20.000 TPS (0.003 ms/tick)
Overall: 20.000 TPS (0.254 ms/tick)

```

## Medidas: Pack bt, seed 11

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 0, 0
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 179 blocos pelo leito sem a água subir, da nascente em 806, -1328 à foz em 892, -1254. Largura mediana 65. Desce 2 blocos | 3.000 blocos, sem subir morro | não |
| Campo longo | 42% das amostras em campo plano, numa reta de 1500 blocos de 1487, -800 a 16, -507 | 80% em 1.500 blocos | não |
| Travessia | 0% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.5 a cada 1.000 blocos. Com água larga: 100% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 82.0% da área. Mar: 81.4%. Água doce: 0.08% |
| Cursos de água doce com mais de 1.000 blocos | 0 |
| Água acima do nível do mar | 0.91% |
| Bioma de rio | 0.01%, maior trecho 105 blocos |
| Terra plana | 48.7% da terra |
| Maior área plana contínua | 854 blocos de ponta a ponta |
| Bioma de campo | 21.8% da terra |
| Maior campo plano contínuo | 382 blocos de ponta a ponta |
| Altura do chão | mínima -14, média 102.4, 95% abaixo de 153, máxima 195 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 179 | 113 | 65 | 2 | 0% |
| 2 | 87 | 74 | 7 | 24 | 64% |

### Estruturas

mina abandonada: 142, ruína submersa: 77, naufrágio: 51, câmaras de desafio: 30, portal em ruínas: 21, monumento oceânico: 9, cidade ancestral: 6, fortaleza subterrânea: 1, iglu: 1, posto de saqueadores: 1, vila: 1

- Vilas: 1, com 13 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:deep_lukewarm_ocean` | 17.3% | `#244e96` |
| `minecraft:lukewarm_ocean` | 17.2% | `#3264b4` |
| `minecraft:deep_ocean` | 17.1% | `#1c3282` |
| `minecraft:ocean` | 16.1% | `#2846a0` |
| `minecraft:deep_cold_ocean` | 6.6% | `#28408c` |
| `minecraft:warm_ocean` | 6.5% | `#3c82c8` |
| `minecraft:desert` | 4.1% | `#e6d28c` |
| `minecraft:stony_shore` | 4.0% | `#8c8c8c` |
| `minecraft:cold_ocean` | 3.0% | `#3c5aaa` |
| `minecraft:savanna` | 2.5% | `#b4aa50` |
| `minecraft:forest` | 1.9% | `#3c8232` |
| `minecraft:plains` | 0.9% | `#96c85a` |

### Blocos sem cor definida

`farmersdelight:brown_mushroom_colony` (583), `farmersdelight:red_mushroom_colony` (565), `farmersdelight:wild_tomatoes` (178), `farmersdelight:wild_onions` (106), `farmersdelight:wild_carrots` (77), `survivalistessentials:diorite_loose_rock` (61), `survivalistessentials:granite_loose_rock` (54), `survivalistessentials:andesite_loose_rock` (51), `minecraft:potted_cactus` (7), `minecraft:azalea` (6), `minecraft:crying_obsidian` (5), `farmersdelight:wild_potatoes` (4), `minecraft:sea_pickle` (3), `farmersdelight:cabbages` (3), `minecraft:suspicious_gravel` (2)

### Imagens

![mapa](bt.mundo-11/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](bt.mundo-11/analise.jpg)

![biomas](bt.mundo-11/biomas.png)
