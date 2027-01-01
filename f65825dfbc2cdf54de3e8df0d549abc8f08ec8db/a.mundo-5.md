# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 60s
- Linha de carga: Done (16.991s)!
- Erros no log: 0
- Avisos no log: 24
- Seed 5: "6601428837519920043"
- Pré-geração: ok. Raio de 1536 blocos em volta de [656, 848]
- Chunks novos: 37200, em 1464s. Ritmo: 25.4 chunks por segundo
- Tamanho da pasta de regiões: 381 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 13:29:27.675] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 13:29:28.415] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 13:29:28.416] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 13:29:28.416] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 13:29:28.418] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 13:29:28.419] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 13:29:28.420] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 656, 848.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 656, 848 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.054 ms/tick)
The End: 20.000 TPS (0.002 ms/tick)
The Nether: 20.000 TPS (0.001 ms/tick)
Overall: 20.000 TPS (0.061 ms/tick)

```

## Medidas: Pack a, seed 5

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 656, 848
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 3477 blocos pelo curso, de -813, 1935 a 738, 2132. Largura mediana 13. Desnível 87. Subida no meio do curso: 15 | 3.000 blocos, sem subir morro | não |
| Campo longo | 97% das amostras em campo plano, numa reta de 1500 blocos de -432, 1040 a 401, 2287 | 80% em 1.500 blocos | sim |
| Travessia | 61% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.5 a cada 1.000 blocos. Com água larga: 7% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 8.2% da área. Mar: 6.0%. Água doce: 1.96% |
| Cursos de água doce com mais de 1.000 blocos | 5 |
| Água acima do nível do mar | 1.6% |
| Bioma de rio | 1.18%, maior trecho 2357 blocos |
| Terra plana | 58.3% da terra |
| Maior área plana contínua | 3560 blocos de ponta a ponta |
| Bioma de campo | 48.5% da terra |
| Maior campo plano contínuo | 2448 blocos de ponta a ponta |
| Altura do chão | mínima 31, média 101.1, 95% abaixo de 141, máxima 202 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 3477 | 1563 | 13 | 87 | 15 | 78% |
| 2 | 1724 | 1320 | 11 | 9 | 21 | 33% |
| 3 | 1627 | 645 | 3 | 36 | 12 | 40% |
| 4 | 1484 | 1122 | 10 | 10 | 0 | 87% |
| 5 | 1287 | 455 | 8 | 13 | 0 | 73% |

### Estruturas

mina abandonada: 149, câmaras de desafio: 27, portal em ruínas: 21, vila: 11, cidade ancestral: 5, naufrágio: 5, ruína submersa: 5, ruínas de trilha: 3, tesouro enterrado: 3, pirâmide do deserto: 2, fortaleza subterrânea: 1, monumento oceânico: 1, posto de saqueadores: 1

- Vilas: 11, com 156 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 1%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:savanna` | 27.0% | `#b4aa50` |
| `minecraft:forest` | 20.8% | `#3c8232` |
| `minecraft:plains` | 14.7% | `#96c85a` |
| `minecraft:desert` | 6.2% | `#e6d28c` |
| `minecraft:birch_forest` | 4.2% | `#6ea05a` |
| `minecraft:old_growth_birch_forest` | 3.4% | `#78aa64` |
| `minecraft:badlands` | 2.9% | `#c86e32` |
| `minecraft:sunflower_plains` | 2.7% | `#b0d25a` |
| `minecraft:cold_ocean` | 2.4% | `#3c5aaa` |
| `minecraft:flower_forest` | 2.4% | `#5a9650` |
| `minecraft:jungle` | 2.0% | `#3ca01e` |
| `minecraft:deep_cold_ocean` | 1.9% | `#28408c` |

### Blocos sem cor definida

`minecraft:rail` (97), `minecraft:azalea` (53), `minecraft:flowering_azalea` (28), `minecraft:carved_pumpkin` (4), `minecraft:polished_granite` (3), `minecraft:crying_obsidian` (3), `minecraft:gold_block` (3), `minecraft:ladder` (2), `minecraft:potted_cactus` (2), `minecraft:bee_nest` (1), `minecraft:iron_bars` (1)

### Imagens

![mapa](a.mundo-5/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-5/analise.jpg)

![biomas](a.mundo-5/biomas.png)
