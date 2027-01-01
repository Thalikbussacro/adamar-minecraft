# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 1: "4810263957118342176"
- Pré-geração: ok. Raio de 1536 blocos em volta de [-266, 384]
- Chunks novos: 37200, em 2668s. Ritmo: 13.9 chunks por segundo
- Tamanho da pasta de regiões: 428 MB
- Mapa: ok

## Medidas: Pack b, seed 1

- Área medida: 3072 por 3072 blocos, 37056 chunks, centro em -266, 384
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 4568 blocos pelo leito sem a água subir, da nascente em 1009, 1719 à foz em 962, -1102. Largura mediana 23. Desce 81 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 81% das amostras em campo plano, numa reta de 1500 blocos de 886, -592 a 1179, 879 | 80% em 1.500 blocos | sim |
| Travessia | 83% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.5 a cada 1.000 blocos. Com água larga: 7% | 75% em 2.000 blocos | sim |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 10.4% da área. Mar: 0.0%. Água doce: 10.39% |
| Cursos de água doce com mais de 1.000 blocos | 6 |
| Água acima do nível do mar | 5.37% |
| Bioma de rio | 7.88%, maior trecho 1800 blocos |
| Terra plana | 61.6% da terra |
| Maior área plana contínua | 1758 blocos de ponta a ponta |
| Bioma de campo | 30.4% da terra |
| Maior campo plano contínuo | 1564 blocos de ponta a ponta |
| Altura do chão | mínima 37, média 93.7, 95% abaixo de 202, máxima 301 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 4568 | 2821 | 23 | 81 | 50% |
| 2 | 4027 | 1394 | 23 | 5 | 41% |
| 3 | 2171 | 860 | 27 | 120 | 45% |
| 4 | 1874 | 801 | 10 | 36 | 61% |
| 5 | 1293 | 722 | 24 | 12 | 60% |

### Estruturas

mina abandonada: 120, câmaras de desafio: 28, portal em ruínas: 19, cidade ancestral: 8, iglu: 5, vila: 5, ruínas de trilha: 4, posto de saqueadores: 1, tesouro enterrado: 1

- Vilas: 5, com 73 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:forest` | 19.4% | `#3c8232` |
| `minecraft:snowy_plains` | 11.7% | `#f0f6f6` |
| `minecraft:plains` | 9.9% | `#96c85a` |
| `minecraft:snowy_taiga` | 8.8% | `#96b4aa` |
| `minecraft:river` | 5.5% | `#5a96e6` |
| `minecraft:old_growth_spruce_taiga` | 4.6% | `#365a4c` |
| `minecraft:taiga` | 4.4% | `#326450` |
| `minecraft:ice_spikes` | 3.9% | `#c8dcfa` |
| `minecraft:meadow` | 3.3% | `#82c882` |
| `minecraft:old_growth_birch_forest` | 3.1% | `#78aa64` |
| `minecraft:frozen_peaks` | 2.9% | `#c8d7f0` |
| `minecraft:birch_forest` | 2.8% | `#6ea05a` |

### Blocos sem cor definida

`minecraft:azalea` (12), `minecraft:crying_obsidian` (5), `minecraft:gold_block` (4), `minecraft:flowering_azalea` (3), `minecraft:diorite_wall` (2), `minecraft:ladder` (1), `minecraft:iron_bars` (1)

### Imagens

![mapa](b.mundo-1/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-1/analise.jpg)

![biomas](b.mundo-1/biomas.png)
