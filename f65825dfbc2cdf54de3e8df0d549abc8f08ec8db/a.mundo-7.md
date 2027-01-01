# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 60s
- Linha de carga: Done (22.901s)!
- Erros no log: 0
- Avisos no log: 23
- Seed 7: "3175520986447038219"
- Pré-geração: ok. Raio de 1536 blocos em volta de [640, 2832]
- Chunks novos: 37200, em 1675s. Ritmo: 22.2 chunks por segundo
- Tamanho da pasta de regiões: 392 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 12:57:53.069] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 12:57:53.731] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 12:57:53.732] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 12:57:53.732] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 12:57:53.733] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 12:57:53.735] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 12:57:53.739] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 640, 2832.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 640, 2832 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.061 ms/tick)
The End: 20.000 TPS (0.002 ms/tick)
The Nether: 20.000 TPS (0.001 ms/tick)
Overall: 20.000 TPS (0.069 ms/tick)

```

## Medidas: Pack a, seed 7

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 640, 2832
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 6028 blocos pelo curso, de 1986, 4288 a 368, 4366, segue para fora da área. Largura mediana 15. Desnível 32. Subida no meio do curso: 54 | 3.000 blocos, sem subir morro | não |
| Campo longo | 97% das amostras em campo plano, numa reta de 1500 blocos de 655, 2160 a -816, 2453 | 80% em 1.500 blocos | sim |
| Travessia | 76% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.5 a cada 1.000 blocos. Com água larga: 22% | 75% em 2.000 blocos | sim |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 16.7% da área. Mar: 14.3%. Água doce: 1.53% |
| Cursos de água doce com mais de 1.000 blocos | 1 |
| Água acima do nível do mar | 1.32% |
| Bioma de rio | 1.32%, maior trecho 1970 blocos |
| Terra plana | 44.1% da terra |
| Maior área plana contínua | 1956 blocos de ponta a ponta |
| Bioma de campo | 46.7% da terra |
| Maior campo plano contínuo | 1480 blocos de ponta a ponta |
| Altura do chão | mínima 21, média 102.7, 95% abaixo de 149, máxima 211 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 6028 | 1620 | 15 | 32 | 54 | 71% |
| 2 | 83 | 78 | 112 | 0 | 0 | 0% |
| 3 | 82 | 78 | 85 | 0 | 0 | 0% |
| 4 | 71 | 67 | 119 | 0 | 0 | 0% |

### Estruturas

mina abandonada: 138, câmaras de desafio: 24, portal em ruínas: 23, ruína submersa: 16, cidade ancestral: 14, naufrágio: 12, vila: 10, tesouro enterrado: 6, posto de saqueadores: 3, pirâmide do deserto: 2, fortaleza subterrânea: 1, monumento oceânico: 1, ruínas de trilha: 1, templo da selva: 1

- Vilas: 10, com 100 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 1%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:savanna` | 30.9% | `#b4aa50` |
| `minecraft:ocean` | 10.7% | `#2846a0` |
| `minecraft:forest` | 7.6% | `#3c8232` |
| `minecraft:wooded_badlands` | 5.8% | `#b48246` |
| `minecraft:plains` | 5.7% | `#96c85a` |
| `minecraft:dark_forest` | 5.5% | `#285424` |
| `minecraft:badlands` | 4.7% | `#c86e32` |
| `minecraft:birch_forest` | 3.8% | `#6ea05a` |
| `minecraft:desert` | 3.8% | `#e6d28c` |
| `minecraft:lukewarm_ocean` | 3.5% | `#3264b4` |
| `minecraft:old_growth_birch_forest` | 2.9% | `#78aa64` |
| `minecraft:eroded_badlands` | 1.9% | `#d2783c` |

### Blocos sem cor definida

`minecraft:rail` (353), `minecraft:azalea` (73), `minecraft:flowering_azalea` (41), `minecraft:crying_obsidian` (9), `minecraft:potted_cactus` (6), `minecraft:polished_granite` (3), `minecraft:gold_block` (2), `minecraft:carved_pumpkin` (2), `minecraft:suspicious_gravel` (1), `minecraft:spawner` (1), `minecraft:iron_bars` (1)

### Imagens

![mapa](a.mundo-7/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-7/analise.jpg)

![biomas](a.mundo-7/biomas.png)
