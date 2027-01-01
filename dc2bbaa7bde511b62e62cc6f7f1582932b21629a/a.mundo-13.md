# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 81s
- Linha de carga: Done (36.508s)!
- Erros no log: 0
- Avisos no log: 28
- Arquivos .jar na pasta mods do servidor: 10. Mods de servidor no pack: 10
- Seed 13: "3594120199741451213"
- Pré-geração: ok. Raio de 1536 blocos em volta de [1472, -2960]
- Chunks novos: 37200, em 1602s. Ritmo: 23.2 chunks por segundo
- Tamanho da pasta de regiões: 407 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 17:01:42.077] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 17:01:42.795] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 17:01:42.795] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 17:01:42.796] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 17:01:42.798] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 17:01:42.799] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 17:01:42.800] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 1472, -2960.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 1472, -2960 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.069 ms/tick)
The Nether: 20.000 TPS (0.002 ms/tick)
The End: 20.000 TPS (0.001 ms/tick)
Overall: 20.000 TPS (0.076 ms/tick)

```

## Medidas: Pack a, seed 13

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 1472, -2960
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 4123 blocos pelo leito sem a água subir, da nascente em 2299, -4495 à foz em 537, -1426, segue para fora da área. Largura mediana 46. Desce 19 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 90% das amostras em campo plano, numa reta de 1500 blocos de 736, -3504 a 1983, -2671 | 80% em 1.500 blocos | sim |
| Travessia | 83% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.5 a cada 1.000 blocos. Com água larga: 7% | 75% em 2.000 blocos | sim |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 4.5% da área. Mar: 0.0%. Água doce: 4.53% |
| Cursos de água doce com mais de 1.000 blocos | 3 |
| Água acima do nível do mar | 4.44% |
| Bioma de rio | 4.04%, maior trecho 3940 blocos |
| Terra plana | 56.5% da terra |
| Maior área plana contínua | 3713 blocos de ponta a ponta |
| Bioma de campo | 33.3% da terra |
| Maior campo plano contínuo | 1750 blocos de ponta a ponta |
| Altura do chão | mínima 20, média 101.5, 95% abaixo de 142, máxima 215 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 4123 | 3539 | 46 | 19 | 86% |
| 2 | 1351 | 1048 | 15 | 81 | 54% |
| 3 | 1113 | 961 | 15 | 12 | 83% |
| 4 | 869 | 731 | 7 | 42 | 43% |
| 5 | 609 | 548 | 48 | 0 | 58% |

### Estruturas

mina abandonada: 134, câmaras de desafio: 27, portal em ruínas: 25, iglu: 17, vila: 10, ruínas de trilha: 8, cidade ancestral: 7, posto de saqueadores: 4

- Vilas: 10, com 166 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 1%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:snowy_plains` | 29.2% | `#f0f6f6` |
| `minecraft:taiga` | 18.3% | `#326450` |
| `minecraft:snowy_taiga` | 16.6% | `#96b4aa` |
| `minecraft:grove` | 9.1% | `#bed2c8` |
| `minecraft:forest` | 4.4% | `#3c8232` |
| `minecraft:ice_spikes` | 3.9% | `#c8dcfa` |
| `minecraft:frozen_river` | 3.3% | `#aac8f0` |
| `minecraft:old_growth_spruce_taiga` | 2.9% | `#365a4c` |
| `minecraft:old_growth_pine_taiga` | 2.7% | `#3c6046` |
| `minecraft:plains` | 1.9% | `#96c85a` |
| `minecraft:snowy_slopes` | 1.8% | `#e1ebf0` |
| `minecraft:frozen_peaks` | 1.1% | `#c8d7f0` |

### Blocos sem cor definida

`minecraft:azalea` (113), `minecraft:flowering_azalea` (80), `minecraft:diorite_wall` (11), `minecraft:iron_bars` (9), `minecraft:crying_obsidian` (3), `minecraft:jack_o_lantern` (2), `minecraft:gold_block` (1), `minecraft:suspicious_gravel` (1)

### Imagens

![mapa](a.mundo-13/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-13/analise.jpg)

![biomas](a.mundo-13/biomas.png)
