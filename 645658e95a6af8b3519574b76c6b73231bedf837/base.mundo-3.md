# Teste de mundo

- Resultado: OK
- Pack base, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 3: "1947305586212098431"
- Pré-geração: ok. Raio de 1536 blocos em volta de [0, 0]
- Chunks novos: 37200, em 2571s. Ritmo: 14.5 chunks por segundo
- Tamanho da pasta de regiões: 387 MB
- Mapa: ok

## Medidas: Pack base, seed 3

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 0, 0
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 2445 blocos pelo leito sem a água subir, da nascente em -331, 1525 à foz em 1248, 656, segue para fora da área. Largura mediana 34. Desce 0 blocos | 3.000 blocos, sem subir morro | não |
| Campo longo | 71% das amostras em campo plano, numa reta de 1500 blocos de 831, -1072 a -640, -779 | 80% em 1.500 blocos | não |
| Travessia | 32% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 4.0 a cada 1.000 blocos. Com água larga: 32% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 20.2% da área. Mar: 5.0%. Água doce: 14.25% |
| Cursos de água doce com mais de 1.000 blocos | 7 |
| Água acima do nível do mar | 0.03% |
| Bioma de rio | 9.71%, maior trecho 2431 blocos |
| Terra plana | 48.2% da terra |
| Maior área plana contínua | 1100 blocos de ponta a ponta |
| Bioma de campo | 18.6% da terra |
| Maior campo plano contínuo | 493 blocos de ponta a ponta |
| Altura do chão | mínima -56, média 84.4, 95% abaixo de 128, máxima 197 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 2445 | 1802 | 34 | 0 | 56% |
| 2 | 2099 | 540 | 31 | 0 | 65% |
| 3 | 1883 | 989 | 38 | 0 | 46% |
| 4 | 1581 | 619 | 35 | 0 | 56% |
| 5 | 1564 | 952 | 27 | 0 | 48% |

### Estruturas

mina abandonada: 110, câmaras de desafio: 26, portal em ruínas: 23, vila: 9, cidade ancestral: 7, pirâmide do deserto: 3, tesouro enterrado: 3, naufrágio: 1, posto de saqueadores: 1

- Vilas: 9, com 112 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 1%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:desert` | 19.8% | `#e6d28c` |
| `minecraft:badlands` | 17.3% | `#c86e32` |
| `minecraft:wooded_badlands` | 14.7% | `#b48246` |
| `minecraft:river` | 9.7% | `#5a96e6` |
| `minecraft:savanna` | 8.4% | `#b4aa50` |
| `minecraft:forest` | 6.4% | `#3c8232` |
| `minecraft:plains` | 5.7% | `#96c85a` |
| `minecraft:eroded_badlands` | 5.2% | `#d2783c` |
| `minecraft:mangrove_swamp` | 3.1% | `#466e46` |
| `minecraft:savanna_plateau` | 2.0% | `#aaa05a` |
| `minecraft:ocean` | 1.1% | `#2846a0` |
| `minecraft:lukewarm_ocean` | 1.1% | `#3264b4` |

### Blocos sem cor definida

`minecraft:rail` (689), `minecraft:potted_cactus` (17), `minecraft:iron_bars` (13), `minecraft:crying_obsidian` (12), `minecraft:gold_block` (10), `minecraft:azalea` (6), `minecraft:carved_pumpkin` (6), `minecraft:spawner` (3), `minecraft:flowering_azalea` (1)

### Imagens

![mapa](base.mundo-3/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](base.mundo-3/analise.jpg)

![biomas](base.mundo-3/biomas.png)
