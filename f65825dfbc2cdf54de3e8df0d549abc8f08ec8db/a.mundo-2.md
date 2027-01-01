# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 61s
- Linha de carga: Done (24.023s)!
- Erros no log: 0
- Avisos no log: 24
- Seed 2: "-7350919208744210583"
- Pré-geração: ok. Raio de 1536 blocos em volta de [496, 1632]
- Chunks novos: 37200, em 2089s. Ritmo: 17.8 chunks por segundo
- Tamanho da pasta de regiões: 455 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 12:57:56.480] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 12:57:57.294] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 12:57:57.294] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 12:57:57.294] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 12:57:57.295] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 12:57:57.302] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 12:57:57.303] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 496, 1632.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 496, 1632 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.149 ms/tick)
The Nether: 20.000 TPS (0.004 ms/tick)
The End: 20.000 TPS (0.003 ms/tick)
Overall: 20.000 TPS (0.167 ms/tick)

```

## Medidas: Pack a, seed 2

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 496, 1632
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 2401 blocos pelo curso, de 1900, 917 a 703, 2135. Largura mediana 17. Desnível 16. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | não |
| Campo longo | 74% das amostras em campo plano, numa reta de 1500 blocos de -1024, 3104 a 476, 3104 | 80% em 1.500 blocos | não |
| Travessia | 49% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 3.0 a cada 1.000 blocos. Com água larga: 20% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 13.8% da área. Mar: 10.7%. Água doce: 2.09% |
| Cursos de água doce com mais de 1.000 blocos | 1 |
| Água acima do nível do mar | 0.8% |
| Bioma de rio | 0.66%, maior trecho 2077 blocos |
| Terra plana | 52.2% da terra |
| Maior área plana contínua | 3625 blocos de ponta a ponta |
| Bioma de campo | 10.7% da terra |
| Maior campo plano contínuo | 1136 blocos de ponta a ponta |
| Altura do chão | mínima 42, média 99.5, 95% abaixo de 147, máxima 219 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2401 | 1708 | 17 | 16 | 0 | 48% |
| 2 | 832 | 619 | 85 | 0 | 0 | 0% |
| 3 | 814 | 743 | 3 | 3 | 0 | 22% |
| 4 | 494 | 457 | 5 | 30 | 0 | 29% |
| 5 | 459 | 433 | 52 | 0 | 0 | 0% |

### Estruturas

mina abandonada: 128, câmaras de desafio: 32, portal em ruínas: 24, templo da selva: 15, cidade ancestral: 11, ruína submersa: 11, naufrágio: 10, tesouro enterrado: 7, ruínas de trilha: 6, monumento oceânico: 2, vila: 2, fortaleza subterrânea: 1, mansão da floresta: 1

- Vilas: 2, com 18 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:jungle` | 34.6% | `#3ca01e` |
| `minecraft:bamboo_jungle` | 14.2% | `#6eb428` |
| `minecraft:sparse_jungle` | 12.6% | `#64aa32` |
| `minecraft:dark_forest` | 11.9% | `#285424` |
| `minecraft:savanna` | 8.7% | `#b4aa50` |
| `minecraft:deep_ocean` | 5.4% | `#1c3282` |
| `minecraft:ocean` | 4.9% | `#2846a0` |
| `minecraft:beach` | 2.2% | `#ece0aa` |
| `minecraft:old_growth_birch_forest` | 1.6% | `#78aa64` |
| `minecraft:forest` | 1.0% | `#3c8232` |
| `minecraft:birch_forest` | 0.7% | `#6ea05a` |
| `minecraft:river` | 0.7% | `#5a96e6` |

### Blocos sem cor definida

`minecraft:azalea` (299), `minecraft:flowering_azalea` (168), `minecraft:polished_granite` (14), `minecraft:crying_obsidian` (10), `minecraft:gold_block` (7), `minecraft:iron_bars` (1)

### Imagens

![mapa](a.mundo-2/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-2/analise.jpg)

![biomas](a.mundo-2/biomas.png)
