# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 12: "5724823806532320477"
- Pré-geração: ok. Raio de 1536 blocos em volta de [1168, 1136]
- Chunks novos: 37200, em 2046s. Ritmo: 18.2 chunks por segundo
- Tamanho da pasta de regiões: 390 MB
- Mapa: ok

## Medidas: Pack a, seed 12

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 1168, 1136
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 1866 blocos pelo leito sem a água subir, da nascente em 658, 1354 à foz em -367, 941, segue para fora da área. Largura mediana 38. Desce 42 blocos | 3.000 blocos, sem subir morro | não |
| Campo longo | 94% das amostras em campo plano, numa reta de 1500 blocos de 480, 2032 a 1951, 2325 | 80% em 1.500 blocos | sim |
| Travessia | 72% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.0 a cada 1.000 blocos. Com água larga: 1% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 2.1% da área. Mar: 0.0%. Água doce: 2.13% |
| Cursos de água doce com mais de 1.000 blocos | 3 |
| Água acima do nível do mar | 2.13% |
| Bioma de rio | 1.9%, maior trecho 1834 blocos |
| Terra plana | 50.3% da terra |
| Maior área plana contínua | 3820 blocos de ponta a ponta |
| Bioma de campo | 30.6% da terra |
| Maior campo plano contínuo | 2150 blocos de ponta a ponta |
| Altura do chão | mínima -21, média 103.7, 95% abaixo de 148, máxima 198 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 1866 | 1105 | 38 | 42 | 76% |
| 2 | 1763 | 1388 | 16 | 15 | 71% |
| 3 | 1002 | 884 | 19 | 3 | 89% |
| 4 | 428 | 383 | 15 | 12 | 85% |
| 5 | 260 | 241 | 4 | 30 | 44% |

### Estruturas

mina abandonada: 134, portal em ruínas: 23, câmaras de desafio: 21, vila: 13, cidade ancestral: 12, pirâmide do deserto: 5, posto de saqueadores: 5, fortaleza subterrânea: 1, ruínas de trilha: 1, templo da selva: 1

- Vilas: 13, com 167 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 2%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:forest` | 22.0% | `#3c8232` |
| `minecraft:plains` | 18.0% | `#96c85a` |
| `minecraft:desert` | 13.5% | `#e6d28c` |
| `minecraft:savanna` | 11.1% | `#b4aa50` |
| `minecraft:birch_forest` | 7.3% | `#6ea05a` |
| `minecraft:taiga` | 6.5% | `#326450` |
| `minecraft:old_growth_birch_forest` | 3.7% | `#78aa64` |
| `minecraft:jungle` | 3.2% | `#3ca01e` |
| `minecraft:grove` | 2.3% | `#bed2c8` |
| `minecraft:river` | 1.8% | `#5a96e6` |
| `minecraft:snowy_taiga` | 1.6% | `#96b4aa` |
| `minecraft:snowy_slopes` | 1.5% | `#e1ebf0` |

### Blocos sem cor definida

`minecraft:azalea` (73), `minecraft:flowering_azalea` (34), `minecraft:crying_obsidian` (19), `minecraft:potted_cactus` (17), `minecraft:gold_block` (6), `minecraft:iron_bars` (3), `minecraft:rail` (3), `minecraft:carved_pumpkin` (2), `minecraft:granite_wall` (1)

### Imagens

![mapa](a.mundo-12/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-12/analise.jpg)

![biomas](a.mundo-12/biomas.png)
