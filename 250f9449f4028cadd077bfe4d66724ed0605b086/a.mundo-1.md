# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 60s
- Linha de carga: Done (17.858s)!
- Erros no log: 0
- Avisos no log: 21
- Seed 1: "4810263957118342176"
- Pré-geração: ok. Raio de 768 blocos em volta de [-3424, 1888]
- Chunks novos: 9360, em 336s. Ritmo: 27.9 chunks por segundo
- Tamanho da pasta de regiões: 111 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 12:39:12.996] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 12:39:13.657] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 12:39:13.657] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 12:39:13.658] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 12:39:13.661] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 12:39:13.664] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 12:39:13.665] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to -3424, 1888.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 768
[Chunksmith] Radius changed to 768.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at -3424, 1888 with radius 768.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.140 ms/tick)
The End: 20.000 TPS (0.004 ms/tick)
The Nether: 20.000 TPS (0.004 ms/tick)
Overall: 20.000 TPS (0.162 ms/tick)

```

## Medidas: Pack a, seed 1

- Área medida: 1536 por 1536 blocos, 9216 chunks, centro em -3424, 1888
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 3022 blocos pelo curso, de -2657, 1734 a -3758, 2548, segue para fora da área. Largura mediana 9. Desnível 9. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | sim |
| Campo longo | 93% das amostras em campo plano, numa reta de 1450 blocos de -4112, 1120 a -2662, 1120 | 80% em 1.500 blocos | não |
| Travessia | 70% de 64 caminhadas retas de 1024 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.9 a cada 1.000 blocos. Com água larga: 5% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 1.8% da área. Mar: 0.0%. Água doce: 1.84% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 1.84% |
| Bioma de rio | 1.83%, maior trecho 1822 blocos |
| Terra plana | 65.1% da terra |
| Maior área plana contínua | 1923 blocos de ponta a ponta |
| Bioma de campo | 50.7% da terra |
| Maior campo plano contínuo | 1079 blocos de ponta a ponta |
| Altura do chão | mínima 34, média 96.6, 95% abaixo de 129, máxima 160 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 3022 | 1369 | 9 | 9 | 0 | 74% |
| 2 | 1879 | 1488 | 7 | 0 | 0 | 60% |
| 3 | 212 | 196 | 1 | 0 | 0 | 62% |

### Estruturas

mina abandonada: 31, câmaras de desafio: 9, portal em ruínas: 5, pirâmide do deserto: 4, vila: 3, posto de saqueadores: 1

- Vilas: 3, com 45 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:savanna` | 49.7% | `#b4aa50` |
| `minecraft:desert` | 44.0% | `#e6d28c` |
| `minecraft:river` | 1.8% | `#5a96e6` |
| `minecraft:wooded_badlands` | 1.5% | `#b48246` |
| `minecraft:badlands` | 1.4% | `#c86e32` |
| `minecraft:eroded_badlands` | 1.1% | `#d2783c` |
| `minecraft:plains` | 0.2% | `#96c85a` |
| `minecraft:dripstone_caves` | 0.0% | `#60c42b` |
| `minecraft:lush_caves` | 0.0% | `#9138b5` |

### Blocos sem cor definida

`minecraft:carved_pumpkin` (4), `minecraft:potted_cactus` (3)

### Imagens

![mapa](a.mundo-1/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-1/analise.jpg)

![biomas](a.mundo-1/biomas.png)
