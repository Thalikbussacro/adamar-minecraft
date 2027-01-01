# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 71s
- Linha de carga: Done (29.200s)!
- Erros no log: 0
- Avisos no log: 22
- Seed 8: "-5526801173390264477"
- Pré-geração: ok. Raio de 1536 blocos em volta de [976, 1056]
- Chunks novos: 37200, em 1646s. Ritmo: 22.6 chunks por segundo
- Tamanho da pasta de regiões: 400 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 13:30:15.245] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 13:30:15.975] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 13:30:15.976] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 13:30:15.976] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 13:30:15.977] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 13:30:15.986] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 13:30:15.987] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 976, 1056.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 976, 1056 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.062 ms/tick)
The End: 20.000 TPS (0.002 ms/tick)
The Nether: 20.000 TPS (0.001 ms/tick)
Overall: 20.000 TPS (0.069 ms/tick)

```

## Medidas: Pack a, seed 8

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 976, 1056
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 5236 blocos pelo curso, de 1971, -479 a 1257, 1804, segue para fora da área. Largura mediana 24. Desnível 40. Subida no meio do curso: 3 | 3.000 blocos, sem subir morro | não |
| Campo longo | 87% das amostras em campo plano, numa reta de 1500 blocos de 1328, 1344 a 2161, 2591 | 80% em 1.500 blocos | sim |
| Travessia | 25% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.5 a cada 1.000 blocos. Com água larga: 62% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 32.0% da área. Mar: 24.1%. Água doce: 4.62% |
| Cursos de água doce com mais de 1.000 blocos | 1 |
| Água acima do nível do mar | 1.35% |
| Bioma de rio | 1.5%, maior trecho 2944 blocos |
| Terra plana | 54.9% da terra |
| Maior área plana contínua | 2343 blocos de ponta a ponta |
| Bioma de campo | 23.9% da terra |
| Maior campo plano contínuo | 1220 blocos de ponta a ponta |
| Altura do chão | mínima 23, média 88.2, 95% abaixo de 128, máxima 196 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 5236 | 2392 | 24 | 40 | 3 | 65% |
| 2 | 730 | 430 | 97 | 0 | 0 | 0% |
| 3 | 620 | 484 | 149 | 0 | 0 | 0% |
| 4 | 598 | 425 | 101 | 0 | 0 | 0% |
| 5 | 446 | 391 | 3 | 0 | 0 | 62% |

### Estruturas

mina abandonada: 134, câmaras de desafio: 32, ruína submersa: 24, portal em ruínas: 21, tesouro enterrado: 20, naufrágio: 16, templo da selva: 6, ruínas de trilha: 5, vila: 3, cidade ancestral: 2, fortaleza subterrânea: 1

- Vilas: 3, com 36 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:ocean` | 15.9% | `#2846a0` |
| `minecraft:savanna` | 14.0% | `#b4aa50` |
| `minecraft:forest` | 12.9% | `#3c8232` |
| `minecraft:jungle` | 11.0% | `#3ca01e` |
| `minecraft:sparse_jungle` | 8.4% | `#64aa32` |
| `minecraft:lukewarm_ocean` | 7.8% | `#3264b4` |
| `minecraft:beach` | 6.5% | `#ece0aa` |
| `minecraft:dark_forest` | 5.4% | `#285424` |
| `minecraft:bamboo_jungle` | 4.6% | `#6eb428` |
| `minecraft:birch_forest` | 3.1% | `#6ea05a` |
| `minecraft:old_growth_birch_forest` | 3.1% | `#78aa64` |
| `minecraft:plains` | 2.1% | `#96c85a` |

### Blocos sem cor definida

`minecraft:azalea` (92), `minecraft:flowering_azalea` (37), `minecraft:iron_bars` (12), `minecraft:gold_block` (10), `minecraft:polished_granite` (7), `minecraft:suspicious_gravel` (7), `minecraft:crying_obsidian` (4)

### Imagens

![mapa](a.mundo-8/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-8/analise.jpg)

![biomas](a.mundo-8/biomas.png)
