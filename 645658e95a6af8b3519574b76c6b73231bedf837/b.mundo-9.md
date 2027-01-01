# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 9: "8120046693315577902"
- Pré-geração: ok. Raio de 1536 blocos em volta de [24, 15]
- Chunks novos: 37200, em 2772s. Ritmo: 13.4 chunks por segundo
- Tamanho da pasta de regiões: 460 MB
- Mapa: ok

## Medidas: Pack b, seed 9

- Área medida: 3072 por 3072 blocos, 37249 chunks, centro em 24, 15
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 3145 blocos pelo leito sem a água subir, da nascente em 1200, 1296 à foz em 118, 225. Largura mediana 29. Desce 139 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 71% das amostras em campo plano, numa reta de 1500 blocos de -648, 79 a 738, 653 | 80% em 1.500 blocos | não |
| Travessia | 54% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.0 a cada 1.000 blocos. Com água larga: 42% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 29.7% da área. Mar: 16.7%. Água doce: 12.71% |
| Cursos de água doce com mais de 1.000 blocos | 4 |
| Água acima do nível do mar | 8.11% |
| Bioma de rio | 12.55%, maior trecho 2232 blocos |
| Terra plana | 50.4% da terra |
| Maior área plana contínua | 1260 blocos de ponta a ponta |
| Bioma de campo | 34.7% da terra |
| Maior campo plano contínuo | 812 blocos de ponta a ponta |
| Altura do chão | mínima 46, média 121.9, 95% abaixo de 258, máxima 302 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 3145 | 1522 | 29 | 139 | 87% |
| 2 | 2934 | 701 | 42 | 9 | 83% |
| 3 | 2469 | 1360 | 22 | 53 | 84% |
| 4 | 1230 | 957 | 7 | 133 | 64% |
| 5 | 978 | 352 | 13 | 34 | 55% |

### Estruturas

mina abandonada: 103, câmaras de desafio: 23, cidade ancestral: 16, ruína submersa: 16, portal em ruínas: 12, naufrágio: 9, vila: 7, iglu: 4, tesouro enterrado: 3, posto de saqueadores: 1, ruínas de trilha: 1

- Vilas: 7, com 90 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 1%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:plains` | 9.8% | `#96c85a` |
| `minecraft:forest` | 9.0% | `#3c8232` |
| `minecraft:river` | 7.7% | `#5a96e6` |
| `minecraft:frozen_peaks` | 7.2% | `#c8d7f0` |
| `minecraft:meadow` | 7.1% | `#82c882` |
| `minecraft:snowy_plains` | 6.8% | `#f0f6f6` |
| `minecraft:warm_ocean` | 6.8% | `#3c82c8` |
| `minecraft:taiga` | 5.6% | `#326450` |
| `minecraft:frozen_river` | 4.9% | `#aac8f0` |
| `minecraft:lukewarm_ocean` | 4.6% | `#3264b4` |
| `minecraft:snowy_slopes` | 4.1% | `#e1ebf0` |
| `minecraft:jagged_peaks` | 3.7% | `#d7dce6` |

### Blocos sem cor definida

`minecraft:azalea` (9), `minecraft:ladder` (6), `minecraft:iron_bars` (6), `minecraft:sea_pickle` (2), `minecraft:crying_obsidian` (1)

### Imagens

![mapa](b.mundo-9/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-9/analise.jpg)

![biomas](b.mundo-9/biomas.png)
