# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 18: "4679839033153003712"
- Pré-geração: ok. Raio de 1536 blocos em volta de [640, 1536]
- Chunks novos: 37200, em 1900s. Ritmo: 19.6 chunks por segundo
- Tamanho da pasta de regiões: 388 MB
- Mapa: ok

## Medidas: Pack a, seed 18

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 640, 1536
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 4342 blocos pelo leito sem a água subir, da nascente em 1365, 2212 à foz em 471, 2923. Largura mediana 39. Desce 58 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 100% das amostras em campo plano, numa reta de 1500 blocos de 192, 1072 a 1692, 1072 | 80% em 1.500 blocos | sim |
| Travessia | 66% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 0.5 a cada 1.000 blocos. Com água larga: 34% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 19.4% da área. Mar: 12.3%. Água doce: 6.55% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 0.75% |
| Bioma de rio | 6.56%, maior trecho 3651 blocos |
| Terra plana | 53.7% da terra |
| Maior área plana contínua | 2951 blocos de ponta a ponta |
| Bioma de campo | 57.5% da terra |
| Maior campo plano contínuo | 2038 blocos de ponta a ponta |
| Altura do chão | mínima -9, média 92.8, 95% abaixo de 133, máxima 186 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 4342 | 1142 | 39 | 58 | 70% |
| 2 | 1755 | 1425 | 41 | 7 | 89% |
| 3 | 99 | 90 | 48 | 0 | 0% |
| 4 | 68 | 63 | 51 | 0 | 0% |

### Estruturas

mina abandonada: 136, câmaras de desafio: 29, portal em ruínas: 23, ruína submersa: 15, vila: 14, naufrágio: 7, cidade ancestral: 4, posto de saqueadores: 4, ruínas de trilha: 2, templo da selva: 2, fortaleza subterrânea: 1, monumento oceânico: 1, pirâmide do deserto: 1

- Vilas: 14, com 171 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 1%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:savanna` | 43.2% | `#b4aa50` |
| `minecraft:river` | 6.6% | `#5a96e6` |
| `minecraft:desert` | 5.3% | `#e6d28c` |
| `minecraft:jungle` | 5.1% | `#3ca01e` |
| `minecraft:forest` | 5.0% | `#3c8232` |
| `minecraft:sparse_jungle` | 4.9% | `#64aa32` |
| `minecraft:ocean` | 3.7% | `#2846a0` |
| `minecraft:dark_forest` | 3.6% | `#285424` |
| `minecraft:birch_forest` | 2.9% | `#6ea05a` |
| `minecraft:bamboo_jungle` | 2.2% | `#6eb428` |
| `minecraft:plains` | 2.2% | `#96c85a` |
| `minecraft:warm_ocean` | 2.1% | `#3c82c8` |

### Blocos sem cor definida

`minecraft:sea_pickle` (148), `minecraft:azalea` (67), `minecraft:flowering_azalea` (47), `minecraft:carved_pumpkin` (16), `minecraft:polished_granite` (11), `minecraft:potted_cactus` (8), `minecraft:gold_block` (7), `minecraft:crying_obsidian` (5), `minecraft:iron_bars` (1)

### Imagens

![mapa](a.mundo-18/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-18/analise.jpg)

![biomas](a.mundo-18/biomas.png)
