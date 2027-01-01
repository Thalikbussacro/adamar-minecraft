# Teste de mundo

- Resultado: OK
- Pack base, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 8: "-5526801173390264477"
- Pré-geração: ok. Raio de 1536 blocos em volta de [-48, -16]
- Chunks novos: 37200, em 2294s. Ritmo: 16.2 chunks por segundo
- Tamanho da pasta de regiões: 387 MB
- Mapa: ok

## Medidas: Pack base, seed 8

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em -48, -16
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 2639 blocos pelo leito sem a água subir, da nascente em -686, -555 à foz em -783, 672. Largura mediana 31. Desce 0 blocos | 3.000 blocos, sem subir morro | não |
| Campo longo | 58% das amostras em campo plano, numa reta de 1500 blocos de 48, -784 a 1434, -210 | 80% em 1.500 blocos | não |
| Travessia | 6% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.0 a cada 1.000 blocos. Com água larga: 91% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 45.6% da área. Mar: 35.5%. Água doce: 8.01% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 0.03% |
| Bioma de rio | 6.75%, maior trecho 2481 blocos |
| Terra plana | 59.3% da terra |
| Maior área plana contínua | 1239 blocos de ponta a ponta |
| Bioma de campo | 25.4% da terra |
| Maior campo plano contínuo | 768 blocos de ponta a ponta |
| Altura do chão | mínima -12, média 76.5, 95% abaixo de 114, máxima 155 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 2639 | 1231 | 31 | 0 | 65% |
| 2 | 1222 | 617 | 16 | 0 | 84% |
| 3 | 992 | 750 | 32 | 0 | 76% |
| 4 | 745 | 355 | 36 | 0 | 28% |
| 5 | 639 | 447 | 30 | 0 | 46% |

### Estruturas

mina abandonada: 136, ruína submersa: 35, câmaras de desafio: 34, portal em ruínas: 22, naufrágio: 21, tesouro enterrado: 7, monumento oceânico: 5, vila: 5, cidade ancestral: 4, ruínas de trilha: 3, fortaleza subterrânea: 1

- Vilas: 5, com 75 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 3%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:forest` | 17.9% | `#3c8232` |
| `minecraft:ocean` | 15.1% | `#2846a0` |
| `minecraft:plains` | 11.3% | `#96c85a` |
| `minecraft:old_growth_birch_forest` | 7.0% | `#78aa64` |
| `minecraft:river` | 6.8% | `#5a96e6` |
| `minecraft:birch_forest` | 6.6% | `#6ea05a` |
| `minecraft:lukewarm_ocean` | 5.5% | `#3264b4` |
| `minecraft:dark_forest` | 4.0% | `#285424` |
| `minecraft:deep_ocean` | 3.4% | `#1c3282` |
| `minecraft:deep_lukewarm_ocean` | 3.4% | `#244e96` |
| `minecraft:stony_shore` | 3.3% | `#8c8c8c` |
| `minecraft:meadow` | 2.4% | `#82c882` |

### Blocos sem cor definida

`minecraft:suspicious_gravel` (7), `minecraft:polished_granite` (4), `minecraft:crying_obsidian` (3), `minecraft:flowering_azalea` (2), `minecraft:ladder` (2), `minecraft:gold_block` (1), `minecraft:bee_nest` (1)

### Imagens

![mapa](base.mundo-8/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](base.mundo-8/analise.jpg)

![biomas](base.mundo-8/biomas.png)
