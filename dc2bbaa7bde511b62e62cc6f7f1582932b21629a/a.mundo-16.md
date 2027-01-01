# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 70s
- Linha de carga: Done (29.290s)!
- Erros no log: 0
- Avisos no log: 23
- Arquivos .jar na pasta mods do servidor: 10. Mods de servidor no pack: 10
- Seed 16: "6548885459617145206"
- Pré-geração: ok. Raio de 1536 blocos em volta de [4064, 4400]
- Chunks novos: 37200, em 1435s. Ritmo: 25.9 chunks por segundo
- Tamanho da pasta de regiões: 396 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 17:01:40.236] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 17:01:40.817] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 17:01:40.818] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 17:01:40.818] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 17:01:40.819] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 17:01:40.821] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 17:01:40.823] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 4064, 4400.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 4064, 4400 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.045 ms/tick)
The Nether: 20.000 TPS (0.001 ms/tick)
The End: 20.000 TPS (0.001 ms/tick)
Overall: 20.000 TPS (0.050 ms/tick)

```

## Medidas: Pack a, seed 16

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 4064, 4400
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 4068 blocos pelo leito sem a água subir, da nascente em 3618, 5934 à foz em 4311, 2865, segue para fora da área. Largura mediana 27. Desce 6 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 74% das amostras em campo plano, numa reta de 1500 blocos de 4367, 3296 a 3120, 4129 | 80% em 1.500 blocos | não |
| Travessia | 79% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.0 a cada 1.000 blocos. Com água larga: 2% | 75% em 2.000 blocos | sim |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 3.5% da área. Mar: 0.0%. Água doce: 3.55% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 3.55% |
| Bioma de rio | 2.85%, maior trecho 2993 blocos |
| Terra plana | 54.0% da terra |
| Maior área plana contínua | 3533 blocos de ponta a ponta |
| Bioma de campo | 19.3% da terra |
| Maior campo plano contínuo | 913 blocos de ponta a ponta |
| Altura do chão | mínima 39, média 105.9, 95% abaixo de 153, máxima 225 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 4068 | 3146 | 27 | 6 | 74% |
| 2 | 2262 | 1329 | 19 | 18 | 67% |
| 3 | 314 | 292 | 54 | 0 | 0% |
| 4 | 81 | 77 | 26 | 0 | 0% |

### Estruturas

mina abandonada: 148, câmaras de desafio: 26, portal em ruínas: 23, cidade ancestral: 12, ruínas de trilha: 8, vila: 4, posto de saqueadores: 3, iglu: 2

- Vilas: 4, com 42 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 14%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:forest` | 34.6% | `#3c8232` |
| `minecraft:old_growth_birch_forest` | 10.7% | `#78aa64` |
| `minecraft:plains` | 9.3% | `#96c85a` |
| `minecraft:taiga` | 8.2% | `#326450` |
| `minecraft:birch_forest` | 7.7% | `#6ea05a` |
| `minecraft:meadow` | 4.5% | `#82c882` |
| `minecraft:grove` | 4.2% | `#bed2c8` |
| `minecraft:old_growth_pine_taiga` | 3.6% | `#3c6046` |
| `minecraft:snowy_plains` | 3.1% | `#f0f6f6` |
| `minecraft:snowy_taiga` | 3.0% | `#96b4aa` |
| `minecraft:river` | 2.8% | `#5a96e6` |
| `minecraft:old_growth_spruce_taiga` | 1.7% | `#365a4c` |

### Blocos sem cor definida

`minecraft:azalea` (26), `minecraft:flowering_azalea` (15), `minecraft:gold_block` (8), `minecraft:crying_obsidian` (5), `minecraft:carved_pumpkin` (2)

### Imagens

![mapa](a.mundo-16/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-16/analise.jpg)

![biomas](a.mundo-16/biomas.png)
