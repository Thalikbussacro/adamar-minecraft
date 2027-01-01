# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 71s
- Linha de carga: Done (18.621s)!
- Erros no log: 0
- Avisos no log: 22
- Arquivos .jar na pasta mods do servidor: 10. Mods de servidor no pack: 10
- Seed 15: "7099970593347402312"
- Pré-geração: ok. Raio de 1536 blocos em volta de [544, 288]
- Chunks novos: 37200, em 1792s. Ritmo: 20.8 chunks por segundo
- Tamanho da pasta de regiões: 371 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 17:01:51.176] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 17:01:52.241] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 17:01:52.242] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 17:01:52.244] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 17:01:52.248] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 17:01:52.249] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 17:01:52.250] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 544, 288.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 544, 288 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.090 ms/tick)
The End: 20.000 TPS (0.002 ms/tick)
The Nether: 20.000 TPS (0.002 ms/tick)
Overall: 20.000 TPS (0.102 ms/tick)

```

## Medidas: Pack a, seed 15

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 544, 288
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 3648 blocos pelo leito sem a água subir, da nascente em 2062, 1685 à foz em -991, 1042, segue para fora da área. Largura mediana 29. Desce 3 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 81% das amostras em campo plano, numa reta de 1500 blocos de 672, 560 a 1733, 1621 | 80% em 1.500 blocos | sim |
| Travessia | 66% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.5 a cada 1.000 blocos. Com água larga: 11% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 4.3% da área. Mar: 0.0%. Água doce: 4.24% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 3.48% |
| Bioma de rio | 3.33%, maior trecho 3043 blocos |
| Terra plana | 58.5% da terra |
| Maior área plana contínua | 2785 blocos de ponta a ponta |
| Bioma de campo | 23.4% da terra |
| Maior campo plano contínuo | 1306 blocos de ponta a ponta |
| Altura do chão | mínima 23, média 96.4, 95% abaixo de 136, máxima 199 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 3648 | 3120 | 29 | 3 | 77% |
| 2 | 3564 | 1395 | 33 | 31 | 78% |
| 3 | 445 | 420 | 40 | 3 | 16% |
| 4 | 248 | 220 | 13 | 4 | 72% |
| 5 | 168 | 155 | 11 | 0 | 60% |

### Estruturas

mina abandonada: 129, câmaras de desafio: 33, portal em ruínas: 22, vila: 11, pirâmide do deserto: 4, ruínas de trilha: 3, cidade ancestral: 2, posto de saqueadores: 1

- Vilas: 11, com 173 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:forest` | 28.0% | `#3c8232` |
| `minecraft:desert` | 15.4% | `#e6d28c` |
| `minecraft:plains` | 14.3% | `#96c85a` |
| `minecraft:old_growth_birch_forest` | 7.0% | `#78aa64` |
| `minecraft:birch_forest` | 7.0% | `#6ea05a` |
| `minecraft:savanna` | 5.2% | `#b4aa50` |
| `minecraft:river` | 3.3% | `#5a96e6` |
| `minecraft:taiga` | 2.9% | `#326450` |
| `minecraft:sunflower_plains` | 2.4% | `#b0d25a` |
| `minecraft:windswept_gravelly_hills` | 2.0% | `#8c8c8c` |
| `minecraft:old_growth_spruce_taiga` | 2.0% | `#365a4c` |
| `minecraft:flower_forest` | 1.9% | `#5a9650` |

### Blocos sem cor definida

`minecraft:azalea` (66), `minecraft:flowering_azalea` (36), `minecraft:potted_cactus` (11), `minecraft:crying_obsidian` (8), `minecraft:gold_block` (4), `minecraft:ladder` (2), `minecraft:rail` (2), `minecraft:carved_pumpkin` (2), `minecraft:suspicious_gravel` (1), `minecraft:iron_bars` (1)

### Imagens

![mapa](a.mundo-15/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-15/analise.jpg)

![biomas](a.mundo-15/biomas.png)
