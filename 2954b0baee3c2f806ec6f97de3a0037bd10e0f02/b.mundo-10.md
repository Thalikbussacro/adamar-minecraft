# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 10: "-3693318120657449058"
- Pré-geração: ok. Raio de 1536 blocos em volta de [0, 0]
- Chunks novos: 37200, em 2531s. Ritmo: 14.7 chunks por segundo
- Tamanho da pasta de regiões: 436 MB
- Mapa: ok

## Medidas: Pack b, seed 10

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 0, 0
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 1858 blocos pelo leito sem a água subir, da nascente em 664, 223 à foz em 1534, -105, segue para fora da área. Largura mediana 23. Desce 136 blocos | 3.000 blocos, sem subir morro | não |
| Campo longo | 65% das amostras em campo plano, numa reta de 1500 blocos de 1306, -704 a -80, -130 | 80% em 1.500 blocos | não |
| Travessia | 8% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.0 a cada 1.000 blocos. Com água larga: 91% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 59.0% da área. Mar: 54.4%. Água doce: 3.9% |
| Cursos de água doce com mais de 1.000 blocos | 5 |
| Água acima do nível do mar | 1.29% |
| Bioma de rio | 4.0%, maior trecho 1120 blocos |
| Terra plana | 49.6% da terra |
| Maior área plana contínua | 969 blocos de ponta a ponta |
| Bioma de campo | 26.5% da terra |
| Maior campo plano contínuo | 651 blocos de ponta a ponta |
| Altura do chão | mínima 3, média 110.6, 95% abaixo de 222, máxima 298 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 1858 | 930 | 23 | 136 | 86% |
| 2 | 1795 | 731 | 25 | 23 | 83% |
| 3 | 1522 | 592 | 11 | 54 | 76% |
| 4 | 1509 | 520 | 29 | 50 | 86% |
| 5 | 1074 | 828 | 25 | 109 | 57% |

### Estruturas

mina abandonada: 120, ruína submersa: 54, naufrágio: 37, câmaras de desafio: 28, portal em ruínas: 17, monumento oceânico: 11, tesouro enterrado: 11, cidade ancestral: 9, posto de saqueadores: 3, fortaleza subterrânea: 2, ruínas de trilha: 1, vila: 1

- Vilas: 1, com 15 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:ocean` | 22.2% | `#2846a0` |
| `minecraft:deep_ocean` | 19.9% | `#1c3282` |
| `minecraft:forest` | 6.1% | `#3c8232` |
| `minecraft:deep_cold_ocean` | 6.0% | `#28408c` |
| `minecraft:plains` | 5.8% | `#96c85a` |
| `minecraft:cold_ocean` | 4.2% | `#3c5aaa` |
| `minecraft:jagged_peaks` | 3.8% | `#d7dce6` |
| `minecraft:river` | 3.8% | `#5a96e6` |
| `minecraft:taiga` | 3.7% | `#326450` |
| `minecraft:meadow` | 3.5% | `#82c882` |
| `minecraft:stony_shore` | 3.2% | `#8c8c8c` |
| `minecraft:birch_forest` | 2.6% | `#6ea05a` |

### Blocos sem cor definida

`minecraft:azalea` (13), `minecraft:carved_pumpkin` (6), `minecraft:crying_obsidian` (1), `minecraft:gold_block` (1), `minecraft:iron_bars` (1)

### Imagens

![mapa](b.mundo-10/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-10/analise.jpg)

![biomas](b.mundo-10/biomas.png)
