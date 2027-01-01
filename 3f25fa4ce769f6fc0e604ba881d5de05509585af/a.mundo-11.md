# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 11: "-1032081847764844335"
- Pré-geração: ok. Raio de 1536 blocos em volta de [2256, 4512]
- Chunks novos: 37200, em 1545s. Ritmo: 24.1 chunks por segundo
- Tamanho da pasta de regiões: 393 MB
- Mapa: ok

## Medidas: Pack a, seed 11

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 2256, 4512
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 3044 blocos pelo leito sem a água subir, da nascente em 3336, 5719 à foz em 3324, 2977, segue para fora da área. Largura mediana 42. Desce 18 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 84% das amostras em campo plano, numa reta de 1500 blocos de 2112, 2976 a 3612, 2976 | 80% em 1.500 blocos | sim |
| Travessia | 75% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.0 a cada 1.000 blocos. Com água larga: 2% | 75% em 2.000 blocos | sim |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 3.1% da área. Mar: 0.0%. Água doce: 3.12% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 2.73% |
| Bioma de rio | 2.73%, maior trecho 2485 blocos |
| Terra plana | 51.7% da terra |
| Maior área plana contínua | 3762 blocos de ponta a ponta |
| Bioma de campo | 21.5% da terra |
| Maior campo plano contínuo | 1233 blocos de ponta a ponta |
| Altura do chão | mínima 27, média 102.3, 95% abaixo de 151, máxima 213 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 3044 | 2742 | 42 | 18 | 83% |
| 2 | 3023 | 1962 | 23 | 16 | 55% |
| 3 | 272 | 257 | 66 | 0 | 0% |
| 4 | 108 | 108 | 39 | 0 | 84% |
| 5 | 70 | 64 | 32 | 0 | 78% |

### Estruturas

mina abandonada: 141, câmaras de desafio: 24, portal em ruínas: 21, cidade ancestral: 11, vila: 8, ruínas de trilha: 6, posto de saqueadores: 2, fortaleza subterrânea: 1

- Vilas: 8, com 109 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 3%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:forest` | 22.2% | `#3c8232` |
| `minecraft:plains` | 15.4% | `#96c85a` |
| `minecraft:taiga` | 10.8% | `#326450` |
| `minecraft:birch_forest` | 10.4% | `#6ea05a` |
| `minecraft:old_growth_birch_forest` | 8.3% | `#78aa64` |
| `minecraft:old_growth_spruce_taiga` | 5.1% | `#365a4c` |
| `minecraft:flower_forest` | 3.8% | `#5a9650` |
| `minecraft:savanna` | 3.3% | `#b4aa50` |
| `minecraft:eroded_badlands` | 3.2% | `#d2783c` |
| `minecraft:river` | 2.5% | `#5a96e6` |
| `minecraft:badlands` | 2.5% | `#c86e32` |
| `minecraft:old_growth_pine_taiga` | 2.3% | `#3c6046` |

### Blocos sem cor definida

`minecraft:azalea` (74), `minecraft:flowering_azalea` (35), `minecraft:rail` (17), `minecraft:crying_obsidian` (6), `minecraft:gold_block` (4), `minecraft:carved_pumpkin` (4), `minecraft:ladder` (2), `minecraft:suspicious_gravel` (1), `minecraft:jack_o_lantern` (1)

### Imagens

![mapa](a.mundo-11/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-11/analise.jpg)

![biomas](a.mundo-11/biomas.png)
