# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 80s
- Linha de carga: Done (41.175s)!
- Erros no log: 0
- Avisos no log: 23
- Arquivos .jar na pasta mods do servidor: 10. Mods de servidor no pack: 10
- Seed 14: "-2156151882081533966"
- Pré-geração: ok. Raio de 1536 blocos em volta de [1024, 1147]
- Chunks novos: 37200, em 1654s. Ritmo: 22.5 chunks por segundo
- Tamanho da pasta de regiões: 387 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 17:01:44.314] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 17:01:45.067] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 17:01:45.071] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 17:01:45.071] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 17:01:45.073] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 17:01:45.074] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 17:01:45.075] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 1024, 1147.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 1024, 1147 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.068 ms/tick)
The Nether: 20.000 TPS (0.002 ms/tick)
The End: 20.000 TPS (0.001 ms/tick)
Overall: 20.000 TPS (0.078 ms/tick)

```

## Medidas: Pack a, seed 14

- Área medida: 3072 por 3072 blocos, 37056 chunks, centro em 1024, 1147
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 4888 blocos pelo leito sem a água subir, da nascente em 2416, 2582 à foz em -511, -388, segue para fora da área. Largura mediana 40. Desce 21 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 97% das amostras em campo plano, numa reta de 1500 blocos de -32, 843 a 1354, 1417 | 80% em 1.500 blocos | sim |
| Travessia | 90% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.0 a cada 1.000 blocos. Com água larga: 10% | 75% em 2.000 blocos | sim |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 5.4% da área. Mar: 0.0%. Água doce: 5.39% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 5.39% |
| Bioma de rio | 4.85%, maior trecho 3106 blocos |
| Terra plana | 56.1% da terra |
| Maior área plana contínua | 2793 blocos de ponta a ponta |
| Bioma de campo | 40.1% da terra |
| Maior campo plano contínuo | 1944 blocos de ponta a ponta |
| Altura do chão | mínima 23, média 106.6, 95% abaixo de 150, máxima 216 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 4888 | 4170 | 40 | 21 | 85% |
| 2 | 1397 | 1168 | 46 | 0 | 92% |
| 3 | 77 | 68 | 6 | 0 | 0% |
| 4 | 69 | 64 | 9 | 0 | 0% |

### Estruturas

mina abandonada: 140, câmaras de desafio: 29, portal em ruínas: 19, vila: 15, cidade ancestral: 8, pirâmide do deserto: 8, posto de saqueadores: 4, fortaleza subterrânea: 1

- Vilas: 15, com 262 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 2%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:savanna` | 23.6% | `#b4aa50` |
| `minecraft:desert` | 20.6% | `#e6d28c` |
| `minecraft:forest` | 12.0% | `#3c8232` |
| `minecraft:plains` | 10.3% | `#96c85a` |
| `minecraft:badlands` | 6.8% | `#c86e32` |
| `minecraft:river` | 4.9% | `#5a96e6` |
| `minecraft:wooded_badlands` | 4.5% | `#b48246` |
| `minecraft:birch_forest` | 2.9% | `#6ea05a` |
| `minecraft:old_growth_birch_forest` | 2.3% | `#78aa64` |
| `minecraft:meadow` | 2.1% | `#82c882` |
| `minecraft:eroded_badlands` | 1.9% | `#d2783c` |
| `minecraft:flower_forest` | 1.5% | `#5a9650` |

### Blocos sem cor definida

`minecraft:rail` (266), `minecraft:potted_cactus` (9), `minecraft:gold_block` (6), `minecraft:carved_pumpkin` (6), `minecraft:azalea` (5), `minecraft:crying_obsidian` (4), `minecraft:ladder` (4), `minecraft:flowering_azalea` (3), `minecraft:spawner` (1), `minecraft:iron_bars` (1), `minecraft:granite_wall` (1)

### Imagens

![mapa](a.mundo-14/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-14/analise.jpg)

![biomas](a.mundo-14/biomas.png)
