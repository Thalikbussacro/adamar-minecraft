# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 60s
- Linha de carga: Done (25.305s)!
- Erros no log: 0
- Avisos no log: 23
- Seed 4: "-2288175403966151820"
- Pré-geração: ok. Raio de 1536 blocos em volta de [1408, 3984]
- Chunks novos: 37200, em 1768s. Ritmo: 21.0 chunks por segundo
- Tamanho da pasta de regiões: 375 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 12:58:01.044] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 12:58:01.817] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 12:58:01.817] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 12:58:01.818] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 12:58:01.818] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 12:58:01.824] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 12:58:01.824] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 1408, 3984.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 1408, 3984 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.152 ms/tick)
The Nether: 20.000 TPS (0.004 ms/tick)
The End: 20.000 TPS (0.004 ms/tick)
Overall: 20.000 TPS (0.170 ms/tick)

```

## Medidas: Pack a, seed 4

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 1408, 3984
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 3287 blocos pelo curso, de 2494, 2925 a 999, 3946. Largura mediana 12. Desnível 30. Subida no meio do curso: 9 | 3.000 blocos, sem subir morro | não |
| Campo longo | 84% das amostras em campo plano, numa reta de 1500 blocos de 2193, 2464 a 1360, 3711 | 80% em 1.500 blocos | sim |
| Travessia | 66% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.5 a cada 1.000 blocos. Com água larga: 15% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 2.3% da área. Mar: 0.0%. Água doce: 2.35% |
| Cursos de água doce com mais de 1.000 blocos | 3 |
| Água acima do nível do mar | 2.35% |
| Bioma de rio | 0.68%, maior trecho 1848 blocos |
| Terra plana | 55.4% da terra |
| Maior área plana contínua | 3547 blocos de ponta a ponta |
| Bioma de campo | 45.4% da terra |
| Maior campo plano contínuo | 1147 blocos de ponta a ponta |
| Altura do chão | mínima 27, média 98.3, 95% abaixo de 137, máxima 183 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 3287 | 1810 | 12 | 30 | 9 | 60% |
| 2 | 1157 | 903 | 9 | 21 | 0 | 56% |
| 3 | 1038 | 713 | 5 | 3 | 3 | 46% |
| 4 | 944 | 674 | 3 | 27 | 0 | 43% |
| 5 | 647 | 520 | 2 | 3 | 3 | 37% |

### Estruturas

mina abandonada: 136, câmaras de desafio: 27, portal em ruínas: 25, vila: 14, cidade ancestral: 5, pirâmide do deserto: 2, fortaleza subterrânea: 1, iglu: 1, posto de saqueadores: 1, ruínas de trilha: 1

- Vilas: 14, com 152 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 1%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:savanna` | 24.1% | `#b4aa50` |
| `minecraft:forest` | 22.5% | `#3c8232` |
| `minecraft:plains` | 15.9% | `#96c85a` |
| `minecraft:birch_forest` | 6.2% | `#6ea05a` |
| `minecraft:taiga` | 5.3% | `#326450` |
| `minecraft:flower_forest` | 3.9% | `#5a9650` |
| `minecraft:old_growth_birch_forest` | 3.5% | `#78aa64` |
| `minecraft:savanna_plateau` | 2.2% | `#aaa05a` |
| `minecraft:old_growth_pine_taiga` | 2.1% | `#3c6046` |
| `minecraft:badlands` | 1.5% | `#c86e32` |
| `minecraft:wooded_badlands` | 1.5% | `#b48246` |
| `minecraft:sunflower_plains` | 1.5% | `#b0d25a` |

### Blocos sem cor definida

`minecraft:rail` (415), `minecraft:azalea` (18), `minecraft:flowering_azalea` (17), `minecraft:crying_obsidian` (10), `minecraft:gold_block` (7), `minecraft:carved_pumpkin` (6), `minecraft:ladder` (2), `minecraft:spawner` (2), `minecraft:iron_bars` (1)

### Imagens

![mapa](a.mundo-4/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-4/analise.jpg)

![biomas](a.mundo-4/biomas.png)
