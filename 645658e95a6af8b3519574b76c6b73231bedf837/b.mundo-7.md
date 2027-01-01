# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 7: "3175520986447038219"
- Pré-geração: ok. Raio de 1536 blocos em volta de [96, -528]
- Chunks novos: 37200, em 2824s. Ritmo: 13.2 chunks por segundo
- Tamanho da pasta de regiões: 428 MB
- Mapa: ok

## Medidas: Pack b, seed 7

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 96, -528
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 1245 blocos pelo leito sem a água subir, da nascente em 1532, -1373 à foz em 1416, -1948. Largura mediana 5. Desce 21 blocos | 3.000 blocos, sem subir morro | não |
| Campo longo | 84% das amostras em campo plano, numa reta de 1500 blocos de 1301, -1984 a 1008, -513 | 80% em 1.500 blocos | sim |
| Travessia | 0% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 0.0 a cada 1.000 blocos. Com água larga: 100% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 70.0% da área. Mar: 66.6%. Água doce: 2.49% |
| Cursos de água doce com mais de 1.000 blocos | 3 |
| Água acima do nível do mar | 0.58% |
| Bioma de rio | 2.17%, maior trecho 959 blocos |
| Terra plana | 79.4% da terra |
| Maior área plana contínua | 1727 blocos de ponta a ponta |
| Bioma de campo | 25.5% da terra |
| Maior campo plano contínuo | 1063 blocos de ponta a ponta |
| Altura do chão | mínima 34, média 71.1, 95% abaixo de 103, máxima 150 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 1245 | 587 | 5 | 21 | 54% |
| 2 | 1244 | 553 | 22 | 3 | 77% |
| 3 | 1017 | 218 | 9 | 2 | 54% |
| 4 | 869 | 643 | 25 | 0 | 94% |
| 5 | 808 | 441 | 13 | 0 | 29% |

### Estruturas

mina abandonada: 136, ruína submersa: 50, naufrágio: 46, câmaras de desafio: 31, portal em ruínas: 23, tesouro enterrado: 22, monumento oceânico: 7, vila: 2, cabana do pântano: 1, fortaleza subterrânea: 1

- Vilas: 2, com 29 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:ocean` | 30.8% | `#2846a0` |
| `minecraft:deep_lukewarm_ocean` | 11.3% | `#244e96` |
| `minecraft:lukewarm_ocean` | 9.2% | `#3264b4` |
| `minecraft:deep_ocean` | 7.9% | `#1c3282` |
| `minecraft:plains` | 5.8% | `#96c85a` |
| `minecraft:dark_forest` | 5.7% | `#285424` |
| `minecraft:beach` | 5.6% | `#ece0aa` |
| `minecraft:forest` | 3.7% | `#3c8232` |
| `minecraft:cold_ocean` | 3.1% | `#3c5aaa` |
| `minecraft:birch_forest` | 2.6% | `#6ea05a` |
| `minecraft:old_growth_birch_forest` | 2.3% | `#78aa64` |
| `minecraft:river` | 2.2% | `#5a96e6` |

### Blocos sem cor definida

`minecraft:crying_obsidian` (5), `minecraft:gold_block` (3), `minecraft:bee_nest` (2), `minecraft:iron_bars` (1)

### Imagens

![mapa](b.mundo-7/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-7/analise.jpg)

![biomas](b.mundo-7/biomas.png)
