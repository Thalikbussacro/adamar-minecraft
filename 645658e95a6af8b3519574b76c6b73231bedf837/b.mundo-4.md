# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 4: "-2288175403966151820"
- Pré-geração: ok. Raio de 1536 blocos em volta de [0, 0]
- Chunks novos: 37200, em 2646s. Ritmo: 14.1 chunks por segundo
- Tamanho da pasta de regiões: 425 MB
- Mapa: ok

## Medidas: Pack b, seed 4

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 0, 0
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 5274 blocos pelo leito sem a água subir, da nascente em -1256, 1534 à foz em 565, -895, segue para fora da área. Largura mediana 52. Desce 30 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 74% das amostras em campo plano, numa reta de 1500 blocos de -543, -80 a -1376, 1167 | 80% em 1.500 blocos | não |
| Travessia | 19% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.0 a cada 1.000 blocos. Com água larga: 81% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 60.7% da área. Mar: 54.4%. Água doce: 5.58% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 0.97% |
| Bioma de rio | 5.9%, maior trecho 3340 blocos |
| Terra plana | 60.1% da terra |
| Maior área plana contínua | 1500 blocos de ponta a ponta |
| Bioma de campo | 27.2% da terra |
| Maior campo plano contínuo | 597 blocos de ponta a ponta |
| Altura do chão | mínima 12, média 85.2, 95% abaixo de 134, máxima 201 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 5274 | 3036 | 52 | 30 | 92% |
| 2 | 1178 | 471 | 17 | 0 | 100% |
| 3 | 763 | 538 | 14 | 52 | 74% |
| 4 | 716 | 489 | 9 | 35 | 65% |
| 5 | 616 | 469 | 14 | 48 | 57% |

### Estruturas

mina abandonada: 122, ruína submersa: 50, naufrágio: 35, câmaras de desafio: 26, portal em ruínas: 17, monumento oceânico: 7, tesouro enterrado: 5, cidade ancestral: 1, fortaleza subterrânea: 1, ruínas de trilha: 1, vila: 1

- Vilas: 1, com 20 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:ocean` | 18.6% | `#2846a0` |
| `minecraft:deep_ocean` | 16.5% | `#1c3282` |
| `minecraft:cold_ocean` | 12.4% | `#3c5aaa` |
| `minecraft:forest` | 10.8% | `#3c8232` |
| `minecraft:dark_forest` | 6.0% | `#285424` |
| `minecraft:river` | 5.9% | `#5a96e6` |
| `minecraft:plains` | 5.2% | `#96c85a` |
| `minecraft:birch_forest` | 4.1% | `#6ea05a` |
| `minecraft:sunflower_plains` | 4.0% | `#b0d25a` |
| `minecraft:deep_cold_ocean` | 3.5% | `#28408c` |
| `minecraft:stony_shore` | 3.3% | `#8c8c8c` |
| `minecraft:old_growth_birch_forest` | 1.8% | `#78aa64` |

### Blocos sem cor definida

`minecraft:azalea` (5)

### Imagens

![mapa](b.mundo-4/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-4/analise.jpg)

![biomas](b.mundo-4/biomas.png)
