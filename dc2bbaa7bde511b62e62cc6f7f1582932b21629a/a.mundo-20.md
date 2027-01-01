# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 81s
- Linha de carga: Done (34.553s)!
- Erros no log: 0
- Avisos no log: 21
- Arquivos .jar na pasta mods do servidor: 10. Mods de servidor no pack: 10
- Seed 20: "7276002827263708946"
- Pré-geração: ok. Raio de 1536 blocos em volta de [-3840, 2976]
- Chunks novos: 37200, em 1506s. Ritmo: 24.7 chunks por segundo
- Tamanho da pasta de regiões: 396 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 17:01:52.763] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 17:01:53.709] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 17:01:53.710] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 17:01:53.710] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 17:01:53.713] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 17:01:53.714] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 17:01:53.714] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to -3840, 2976.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at -3840, 2976 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.132 ms/tick)
The End: 20.000 TPS (0.005 ms/tick)
The Nether: 20.000 TPS (0.003 ms/tick)
Overall: 20.000 TPS (0.150 ms/tick)

```

## Medidas: Pack a, seed 20

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em -3840, 2976
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 4844 blocos pelo leito sem a água subir, da nascente em -5375, 3940 à foz em -3534, 1441, segue para fora da área. Largura mediana 42. Desce 10 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 84% das amostras em campo plano, numa reta de 1500 blocos de -4816, 2432 a -4816, 3932 | 80% em 1.500 blocos | sim |
| Travessia | 55% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.5 a cada 1.000 blocos. Com água larga: 21% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 7.3% da área. Mar: 0.0%. Água doce: 7.28% |
| Cursos de água doce com mais de 1.000 blocos | 1 |
| Água acima do nível do mar | 5.05% |
| Bioma de rio | 5.65%, maior trecho 3073 blocos |
| Terra plana | 49.7% da terra |
| Maior área plana contínua | 2596 blocos de ponta a ponta |
| Bioma de campo | 42.2% da terra |
| Maior campo plano contínuo | 1331 blocos de ponta a ponta |
| Altura do chão | mínima 35, média 98.0, 95% abaixo de 141, máxima 223 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 4844 | 3104 | 42 | 10 | 85% |
| 2 | 479 | 423 | 6 | 4 | 54% |

### Estruturas

mina abandonada: 142, câmaras de desafio: 25, portal em ruínas: 21, vila: 13, cidade ancestral: 11, ruínas de trilha: 5, posto de saqueadores: 4, fortaleza subterrânea: 1

- Vilas: 13, com 182 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:forest` | 21.6% | `#3c8232` |
| `minecraft:plains` | 18.6% | `#96c85a` |
| `minecraft:savanna` | 15.2% | `#b4aa50` |
| `minecraft:taiga` | 6.4% | `#326450` |
| `minecraft:dark_forest` | 6.1% | `#285424` |
| `minecraft:river` | 5.6% | `#5a96e6` |
| `minecraft:old_growth_birch_forest` | 4.9% | `#78aa64` |
| `minecraft:birch_forest` | 3.6% | `#6ea05a` |
| `minecraft:sunflower_plains` | 3.1% | `#b0d25a` |
| `minecraft:stony_peaks` | 2.6% | `#a0a0a0` |
| `minecraft:flower_forest` | 2.3% | `#5a9650` |
| `minecraft:savanna_plateau` | 2.2% | `#aaa05a` |

### Blocos sem cor definida

`minecraft:azalea` (74), `minecraft:flowering_azalea` (40), `minecraft:carved_pumpkin` (18), `minecraft:suspicious_gravel` (16), `minecraft:ladder` (9), `minecraft:crying_obsidian` (5), `minecraft:gold_block` (5), `minecraft:bee_nest` (1)

### Imagens

![mapa](a.mundo-20/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-20/analise.jpg)

![biomas](a.mundo-20/biomas.png)
