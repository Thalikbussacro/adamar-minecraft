# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 71s
- Linha de carga: Done (24.695s)!
- Erros no log: 0
- Avisos no log: 23
- Seed 1: "4810263957118342176"
- Pré-geração: ok. Raio de 1536 blocos em volta de [-3424, 1888]
- Chunks novos: 37200, em 1635s. Ritmo: 22.8 chunks por segundo
- Tamanho da pasta de regiões: 394 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 13:30:09.632] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 13:30:10.468] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 13:30:10.469] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 13:30:10.469] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 13:30:10.470] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 13:30:10.474] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 13:30:10.475] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to -3424, 1888.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at -3424, 1888 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.156 ms/tick)
The End: 20.000 TPS (0.005 ms/tick)
The Nether: 20.000 TPS (0.004 ms/tick)
Overall: 20.000 TPS (0.174 ms/tick)

```

## Medidas: Pack a, seed 1

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em -3424, 1888
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 6260 blocos pelo curso, de -3787, 2541 a -4571, 2651. Largura mediana 9. Desnível 18. Subida no meio do curso: 2 | 3.000 blocos, sem subir morro | sim |
| Campo longo | 100% das amostras em campo plano, numa reta de 1500 blocos de -3424, 1056 a -1924, 1056 | 80% em 1.500 blocos | sim |
| Travessia | 83% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.5 a cada 1.000 blocos. Com água larga: 1% | 75% em 2.000 blocos | sim |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 1.1% da área. Mar: 0.0%. Água doce: 1.12% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 1.12% |
| Bioma de rio | 1.04%, maior trecho 3024 blocos |
| Terra plana | 51.5% da terra |
| Maior área plana contínua | 2354 blocos de ponta a ponta |
| Bioma de campo | 57.9% da terra |
| Maior campo plano contínuo | 1788 blocos de ponta a ponta |
| Altura do chão | mínima 36, média 107.9, 95% abaixo de 149, máxima 231 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 6260 | 792 | 9 | 18 | 2 | 59% |
| 2 | 1038 | 877 | 5 | 30 | 3 | 56% |
| 3 | 289 | 242 | 5 | 3 | 0 | 76% |
| 4 | 212 | 172 | 5 | 36 | 0 | 64% |
| 5 | 197 | 184 | 19 | 6 | 0 | 96% |

### Estruturas

mina abandonada: 148, câmaras de desafio: 28, portal em ruínas: 20, vila: 18, cidade ancestral: 8, pirâmide do deserto: 8, posto de saqueadores: 4, templo da selva: 1

- Vilas: 18, com 239 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 1%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:savanna` | 46.7% | `#b4aa50` |
| `minecraft:desert` | 18.9% | `#e6d28c` |
| `minecraft:plains` | 6.7% | `#96c85a` |
| `minecraft:forest` | 5.1% | `#3c8232` |
| `minecraft:jungle` | 3.4% | `#3ca01e` |
| `minecraft:savanna_plateau` | 2.4% | `#aaa05a` |
| `minecraft:flower_forest` | 2.0% | `#5a9650` |
| `minecraft:birch_forest` | 1.7% | `#6ea05a` |
| `minecraft:grove` | 1.5% | `#bed2c8` |
| `minecraft:old_growth_birch_forest` | 1.4% | `#78aa64` |
| `minecraft:windswept_hills` | 1.3% | `#828c82` |
| `minecraft:bamboo_jungle` | 1.2% | `#6eb428` |

### Blocos sem cor definida

`minecraft:azalea` (32), `minecraft:flowering_azalea` (24), `minecraft:potted_cactus` (10), `minecraft:carved_pumpkin` (8), `minecraft:ladder` (3), `minecraft:bee_nest` (1), `minecraft:gold_block` (1)

### Imagens

![mapa](a.mundo-1/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-1/analise.jpg)

![biomas](a.mundo-1/biomas.png)
