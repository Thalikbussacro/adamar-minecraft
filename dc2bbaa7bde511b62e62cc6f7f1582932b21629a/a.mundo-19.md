# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 71s
- Linha de carga: Done (30.575s)!
- Erros no log: 0
- Avisos no log: 22
- Arquivos .jar na pasta mods do servidor: 10. Mods de servidor no pack: 10
- Seed 19: "886785180574457611"
- Pré-geração: ok. Raio de 1536 blocos em volta de [1392, -3440]
- Chunks novos: 37200, em 1812s. Ritmo: 20.5 chunks por segundo
- Tamanho da pasta de regiões: 383 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 17:01:40.413] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 17:01:41.083] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 17:01:41.084] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 17:01:41.084] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 17:01:41.085] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 17:01:41.086] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 17:01:41.086] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 1392, -3440.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 1392, -3440 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.168 ms/tick)
The Nether: 20.000 TPS (0.005 ms/tick)
The End: 20.000 TPS (0.005 ms/tick)
Overall: 20.000 TPS (0.189 ms/tick)

```

## Medidas: Pack a, seed 19

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 1392, -3440
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 5142 blocos pelo leito sem a água subir, da nascente em 2926, -2723 à foz em 1189, -3737, segue para fora da área. Largura mediana 27. Desce 31 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 87% das amostras em campo plano, numa reta de 1500 blocos de 368, -3232 a 1201, -1985 | 80% em 1.500 blocos | sim |
| Travessia | 73% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.5 a cada 1.000 blocos. Com água larga: 8% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 3.2% da área. Mar: 0.0%. Água doce: 3.21% |
| Cursos de água doce com mais de 1.000 blocos | 1 |
| Água acima do nível do mar | 1.82% |
| Bioma de rio | 2.4%, maior trecho 2240 blocos |
| Terra plana | 58.4% da terra |
| Maior área plana contínua | 3401 blocos de ponta a ponta |
| Bioma de campo | 37.3% da terra |
| Maior campo plano contínuo | 1532 blocos de ponta a ponta |
| Altura do chão | mínima 23, média 95.7, 95% abaixo de 138, máxima 213 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 5142 | 2011 | 27 | 31 | 55% |
| 2 | 483 | 293 | 7 | 40 | 40% |
| 3 | 307 | 281 | 10 | 0 | 65% |
| 4 | 118 | 112 | 37 | 0 | 0% |
| 5 | 113 | 93 | 40 | 0 | 0% |

### Estruturas

mina abandonada: 140, câmaras de desafio: 32, portal em ruínas: 23, iglu: 18, vila: 15, ruínas de trilha: 8, cidade ancestral: 5, posto de saqueadores: 3

- Vilas: 15, com 220 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:snowy_plains` | 27.5% | `#f0f6f6` |
| `minecraft:snowy_taiga` | 24.4% | `#96b4aa` |
| `minecraft:taiga` | 10.4% | `#326450` |
| `minecraft:plains` | 7.8% | `#96c85a` |
| `minecraft:snowy_slopes` | 4.7% | `#e1ebf0` |
| `minecraft:old_growth_spruce_taiga` | 3.9% | `#365a4c` |
| `minecraft:grove` | 3.3% | `#bed2c8` |
| `minecraft:ice_spikes` | 3.2% | `#c8dcfa` |
| `minecraft:forest` | 3.1% | `#3c8232` |
| `minecraft:old_growth_pine_taiga` | 2.6% | `#3c6046` |
| `minecraft:frozen_river` | 2.3% | `#aac8f0` |
| `minecraft:flower_forest` | 1.4% | `#5a9650` |

### Blocos sem cor definida

`minecraft:azalea` (35), `minecraft:flowering_azalea` (24), `minecraft:diorite_wall` (12), `minecraft:iron_bars` (4), `minecraft:ladder` (2), `minecraft:crying_obsidian` (1), `minecraft:suspicious_gravel` (1)

### Imagens

![mapa](a.mundo-19/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-19/analise.jpg)

![biomas](a.mundo-19/biomas.png)
