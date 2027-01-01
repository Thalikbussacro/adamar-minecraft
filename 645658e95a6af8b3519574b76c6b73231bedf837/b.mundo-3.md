# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 3: "1947305586212098431"
- Pré-geração: ok. Raio de 1536 blocos em volta de [16, -16]
- Chunks novos: 37200, em 2944s. Ritmo: 12.6 chunks por segundo
- Tamanho da pasta de regiões: 424 MB
- Mapa: ok

## Medidas: Pack b, seed 3

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 16, -16
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 3057 blocos pelo leito sem a água subir, da nascente em -1441, 1480 à foz em 161, -283. Largura mediana 29. Desce 50 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 81% das amostras em campo plano, numa reta de 1500 blocos de -1440, -1280 a 60, -1280 | 80% em 1.500 blocos | sim |
| Travessia | 66% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.0 a cada 1.000 blocos. Com água larga: 25% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 12.7% da área. Mar: 0.3%. Água doce: 12.24% |
| Cursos de água doce com mais de 1.000 blocos | 6 |
| Água acima do nível do mar | 8.69% |
| Bioma de rio | 9.87%, maior trecho 2509 blocos |
| Terra plana | 52.6% da terra |
| Maior área plana contínua | 1674 blocos de ponta a ponta |
| Bioma de campo | 17.0% da terra |
| Maior campo plano contínuo | 649 blocos de ponta a ponta |
| Altura do chão | mínima 52, média 107.0, 95% abaixo de 219, máxima 301 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 3057 | 2382 | 29 | 50 | 51% |
| 2 | 2522 | 1165 | 43 | 160 | 86% |
| 3 | 1826 | 818 | 20 | 30 | 47% |
| 4 | 1618 | 271 | 13 | 25 | 49% |
| 5 | 1297 | 506 | 19 | 35 | 52% |

### Estruturas

mina abandonada: 100, câmaras de desafio: 22, portal em ruínas: 14, cidade ancestral: 13, pirâmide do deserto: 6, vila: 4, tesouro enterrado: 2, posto de saqueadores: 1

- Vilas: 4, com 49 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 2%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:desert` | 29.6% | `#e6d28c` |
| `minecraft:wooded_badlands` | 12.8% | `#b48246` |
| `minecraft:river` | 9.9% | `#5a96e6` |
| `minecraft:badlands` | 9.3% | `#c86e32` |
| `minecraft:forest` | 5.9% | `#3c8232` |
| `minecraft:plains` | 5.8% | `#96c85a` |
| `minecraft:eroded_badlands` | 5.7% | `#d2783c` |
| `minecraft:savanna_plateau` | 4.9% | `#aaa05a` |
| `minecraft:mangrove_swamp` | 4.9% | `#466e46` |
| `minecraft:savanna` | 4.4% | `#b4aa50` |
| `minecraft:stony_peaks` | 2.9% | `#a0a0a0` |
| `minecraft:sparse_jungle` | 1.2% | `#64aa32` |

### Blocos sem cor definida

`minecraft:sea_pickle` (114), `minecraft:rail` (31), `minecraft:potted_cactus` (20), `minecraft:iron_bars` (13), `minecraft:gold_block` (10), `minecraft:crying_obsidian` (8), `minecraft:carved_pumpkin` (6), `minecraft:azalea` (5), `minecraft:spawner` (1)

### Imagens

![mapa](b.mundo-3/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-3/analise.jpg)

![biomas](b.mundo-3/biomas.png)
