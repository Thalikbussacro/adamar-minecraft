# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 50s
- Linha de carga: Done (11.432s)!
- Erros no log: 0
- Avisos no log: 29
- Seed 9: "8120046693315577902"
- Pré-geração: ok. Raio de 1536 blocos em volta de [240, 256]
- Chunks novos: 37200, em 1990s. Ritmo: 18.7 chunks por segundo
- Tamanho da pasta de regiões: 381 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 13:44:33.754] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 13:44:34.538] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 13:44:34.539] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 13:44:34.540] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 13:44:34.544] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 13:44:34.545] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 13:44:34.546] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 240, 256.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 240, 256 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.041 ms/tick)
The End: 20.000 TPS (0.001 ms/tick)
The Nether: 20.000 TPS (0.001 ms/tick)
Overall: 20.000 TPS (0.045 ms/tick)

```

## Medidas: Pack a, seed 9

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 240, 256
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 3037 blocos pelo curso, de -1295, -433 a 975, -27, segue para fora da área. Largura mediana 7. Desnível 18. Subida no meio do curso: 2 | 3.000 blocos, sem subir morro | sim |
| Campo longo | 87% das amostras em campo plano, numa reta de 1500 blocos de 1535, 1440 a 64, 1733 | 80% em 1.500 blocos | sim |
| Travessia | 30% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 5.0 a cada 1.000 blocos. Com água larga: 4% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 4.4% da área. Mar: 3.1%. Água doce: 1.04% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 0.95% |
| Bioma de rio | 0.8%, maior trecho 2517 blocos |
| Terra plana | 49.7% da terra |
| Maior área plana contínua | 3314 blocos de ponta a ponta |
| Bioma de campo | 36.2% da terra |
| Maior campo plano contínuo | 1476 blocos de ponta a ponta |
| Altura do chão | mínima 15, média 101.3, 95% abaixo de 150, máxima 207 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 3037 | 2306 | 7 | 18 | 2 | 65% |
| 2 | 1756 | 1427 | 16 | 3 | 6 | 80% |
| 3 | 485 | 372 | 5 | 20 | 3 | 32% |
| 4 | 345 | 311 | 9 | 0 | 0 | 79% |
| 5 | 247 | 231 | 15 | 0 | 0 | 87% |

### Estruturas

mina abandonada: 149, câmaras de desafio: 25, portal em ruínas: 25, vila: 15, cidade ancestral: 10, iglu: 10, pirâmide do deserto: 6, ruína submersa: 5, ruínas de trilha: 4, naufrágio: 3, posto de saqueadores: 2

- Vilas: 15, com 206 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 1%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:desert` | 14.4% | `#e6d28c` |
| `minecraft:snowy_plains` | 12.9% | `#f0f6f6` |
| `minecraft:savanna` | 12.9% | `#b4aa50` |
| `minecraft:badlands` | 8.3% | `#c86e32` |
| `minecraft:forest` | 6.6% | `#3c8232` |
| `minecraft:snowy_taiga` | 5.8% | `#96b4aa` |
| `minecraft:wooded_badlands` | 5.4% | `#b48246` |
| `minecraft:plains` | 5.1% | `#96c85a` |
| `minecraft:frozen_ocean` | 4.1% | `#96aadc` |
| `minecraft:taiga` | 3.8% | `#326450` |
| `minecraft:grove` | 3.2% | `#bed2c8` |
| `minecraft:old_growth_pine_taiga` | 2.5% | `#3c6046` |

### Blocos sem cor definida

`minecraft:rail` (186), `minecraft:azalea` (60), `minecraft:flowering_azalea` (30), `minecraft:iron_bars` (9), `minecraft:potted_cactus` (9), `minecraft:gold_block` (3), `minecraft:diorite_wall` (3), `minecraft:jack_o_lantern` (3), `minecraft:crying_obsidian` (2), `minecraft:ladder` (1), `minecraft:suspicious_gravel` (1)

### Imagens

![mapa](a.mundo-9/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-9/analise.jpg)

![biomas](a.mundo-9/biomas.png)
