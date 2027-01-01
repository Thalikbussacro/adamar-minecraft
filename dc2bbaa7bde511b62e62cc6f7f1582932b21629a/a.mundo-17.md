# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 71s
- Linha de carga: Done (33.277s)!
- Erros no log: 0
- Avisos no log: 25
- Arquivos .jar na pasta mods do servidor: 10. Mods de servidor no pack: 10
- Seed 17: "-7957748840289474823"
- Pré-geração: ok. Raio de 1536 blocos em volta de [2352, 3952]
- Chunks novos: 37200, em 1427s. Ritmo: 26.1 chunks por segundo
- Tamanho da pasta de regiões: 416 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 17:01:46.901] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 17:01:47.556] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 17:01:47.556] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 17:01:47.556] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 17:01:47.559] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 17:01:47.560] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 17:01:47.561] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to 2352, 3952.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at 2352, 3952 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.163 ms/tick)
The End: 20.000 TPS (0.005 ms/tick)
The Nether: 20.000 TPS (0.003 ms/tick)
Overall: 20.000 TPS (0.179 ms/tick)

```

## Medidas: Pack a, seed 17

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 2352, 3952
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 3272 blocos pelo leito sem a água subir, da nascente em 3845, 4812 à foz em 2313, 2417, segue para fora da área. Largura mediana 28. Desce 45 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 94% das amostras em campo plano, numa reta de 1500 blocos de 2117, 2688 a 1056, 3749 | 80% em 1.500 blocos | sim |
| Travessia | 85% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.5 a cada 1.000 blocos. Com água larga: 7% | 75% em 2.000 blocos | sim |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 3.9% da área. Mar: 0.0%. Água doce: 3.89% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 3.89% |
| Bioma de rio | 2.46%, maior trecho 2192 blocos |
| Terra plana | 47.5% da terra |
| Maior área plana contínua | 3779 blocos de ponta a ponta |
| Bioma de campo | 31.2% da terra |
| Maior campo plano contínuo | 2065 blocos de ponta a ponta |
| Altura do chão | mínima 26, média 113.4, 95% abaixo de 155, máxima 217 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 3272 | 2843 | 28 | 45 | 61% |
| 2 | 1822 | 1645 | 25 | 36 | 58% |
| 3 | 394 | 328 | 5 | 24 | 0% |
| 4 | 147 | 114 | 8 | 0 | 85% |
| 5 | 107 | 90 | 11 | 0 | 0% |

### Estruturas

mina abandonada: 126, câmaras de desafio: 24, portal em ruínas: 19, cidade ancestral: 18, vila: 11, posto de saqueadores: 3, fortaleza subterrânea: 1, ruínas de trilha: 1

- Vilas: 11, com 143 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:savanna` | 23.4% | `#b4aa50` |
| `minecraft:forest` | 15.3% | `#3c8232` |
| `minecraft:taiga` | 13.3% | `#326450` |
| `minecraft:birch_forest` | 9.0% | `#6ea05a` |
| `minecraft:old_growth_birch_forest` | 8.8% | `#78aa64` |
| `minecraft:old_growth_pine_taiga` | 4.6% | `#3c6046` |
| `minecraft:grove` | 3.9% | `#bed2c8` |
| `minecraft:windswept_forest` | 3.8% | `#5a8264` |
| `minecraft:old_growth_spruce_taiga` | 2.6% | `#365a4c` |
| `minecraft:savanna_plateau` | 2.6% | `#aaa05a` |
| `minecraft:river` | 2.5% | `#5a96e6` |
| `minecraft:plains` | 1.9% | `#96c85a` |

### Blocos sem cor definida

`minecraft:crying_obsidian` (9), `minecraft:gold_block` (7), `minecraft:azalea` (4), `minecraft:carved_pumpkin` (4), `minecraft:flowering_azalea` (2), `minecraft:ladder` (1), `minecraft:jack_o_lantern` (1), `minecraft:suspicious_gravel` (1)

### Imagens

![mapa](a.mundo-17/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-17/analise.jpg)

![biomas](a.mundo-17/biomas.png)
