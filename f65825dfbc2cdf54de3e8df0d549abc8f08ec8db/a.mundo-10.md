# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 61s
- Linha de carga: Done (22.384s)!
- Erros no log: 0
- Avisos no log: 21
- Seed 10: "-3693318120657449058"
- Pré-geração: ok. Raio de 1536 blocos em volta de [976, 3488]
- Chunks novos: 37200, em 1739s. Ritmo: 21.4 chunks por segundo
- Tamanho da pasta de regiões: 381 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 12:57:53.100] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 12:57:53.661] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 12:57:53.662] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 12:57:53.662] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 12:57:53.663] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 12:57:53.666] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 12:57:53.666] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 976, 3488.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 976, 3488 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.065 ms/tick)
The Nether: 20.000 TPS (0.002 ms/tick)
The End: 20.000 TPS (0.001 ms/tick)
Overall: 20.000 TPS (0.074 ms/tick)

```

## Medidas: Pack a, seed 10

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 976, 3488
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 5196 blocos pelo curso, de 1135, 1953 a -559, 3926, segue para fora da área. Largura mediana 15. Desnível 12. Subida no meio do curso: 9 | 3.000 blocos, sem subir morro | não |
| Campo longo | 84% das amostras em campo plano, numa reta de 1500 blocos de 2005, 3424 a 944, 4485 | 80% em 1.500 blocos | sim |
| Travessia | 25% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 5.2 a cada 1.000 blocos. Com água larga: 7% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 1.9% da área. Mar: 0.0%. Água doce: 1.94% |
| Cursos de água doce com mais de 1.000 blocos | 3 |
| Água acima do nível do mar | 1.93% |
| Bioma de rio | 1.08%, maior trecho 3572 blocos |
| Terra plana | 57.6% da terra |
| Maior área plana contínua | 3431 blocos de ponta a ponta |
| Bioma de campo | 31.4% da terra |
| Maior campo plano contínuo | 1563 blocos de ponta a ponta |
| Altura do chão | mínima 33, média 101.9, 95% abaixo de 143, máxima 218 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 5196 | 2600 | 15 | 12 | 9 | 65% |
| 2 | 1616 | 1325 | 8 | 39 | 1 | 72% |
| 3 | 1309 | 1048 | 3 | 9 | 0 | 49% |
| 4 | 414 | 375 | 5 | 0 | 0 | 63% |
| 5 | 344 | 311 | 13 | 0 | 0 | 60% |

### Estruturas

mina abandonada: 141, câmaras de desafio: 29, portal em ruínas: 23, vila: 16, pirâmide do deserto: 6, posto de saqueadores: 5, cidade ancestral: 4, iglu: 2

- Vilas: 16, com 215 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 1%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:plains` | 23.5% | `#96c85a` |
| `minecraft:desert` | 18.1% | `#e6d28c` |
| `minecraft:forest` | 15.3% | `#3c8232` |
| `minecraft:taiga` | 10.6% | `#326450` |
| `minecraft:flower_forest` | 4.0% | `#5a9650` |
| `minecraft:badlands` | 3.3% | `#c86e32` |
| `minecraft:snowy_plains` | 3.2% | `#f0f6f6` |
| `minecraft:old_growth_birch_forest` | 3.1% | `#78aa64` |
| `minecraft:birch_forest` | 2.7% | `#6ea05a` |
| `minecraft:snowy_taiga` | 2.5% | `#96b4aa` |
| `minecraft:old_growth_spruce_taiga` | 2.5% | `#365a4c` |
| `minecraft:sunflower_plains` | 2.5% | `#b0d25a` |

### Blocos sem cor definida

`minecraft:rail` (150), `minecraft:azalea` (105), `minecraft:flowering_azalea` (69), `minecraft:potted_cactus` (24), `minecraft:crying_obsidian` (12), `minecraft:gold_block` (10), `minecraft:carved_pumpkin` (10), `minecraft:iron_bars` (8), `minecraft:bee_nest` (2), `minecraft:jack_o_lantern` (2), `minecraft:diorite_wall` (2), `minecraft:ladder` (1), `minecraft:granite_wall` (1)

### Imagens

![mapa](a.mundo-10/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-10/analise.jpg)

![biomas](a.mundo-10/biomas.png)
