# Teste de mundo

- Resultado: OK
- Pack base, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 5: "6601428837519920043"
- Pré-geração: ok. Raio de 1536 blocos em volta de [0, 0]
- Chunks novos: 37200, em 2032s. Ritmo: 18.3 chunks por segundo
- Tamanho da pasta de regiões: 430 MB
- Mapa: ok

## Medidas: Pack base, seed 5

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 0, 0
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 2192 blocos pelo leito sem a água subir, da nascente em 60, -944 à foz em -1307, -427. Largura mediana 33. Desce 0 blocos | 3.000 blocos, sem subir morro | não |
| Campo longo | 65% das amostras em campo plano, numa reta de 1500 blocos de 186, 496 a -1200, 1070 | 80% em 1.500 blocos | não |
| Travessia | 38% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 3.0 a cada 1.000 blocos. Com água larga: 44% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 29.8% da área. Mar: 17.2%. Água doce: 11.13% |
| Cursos de água doce com mais de 1.000 blocos | 7 |
| Água acima do nível do mar | 0.02% |
| Bioma de rio | 8.5%, maior trecho 3551 blocos |
| Terra plana | 50.0% da terra |
| Maior área plana contínua | 1714 blocos de ponta a ponta |
| Bioma de campo | 32.3% da terra |
| Maior campo plano contínuo | 734 blocos de ponta a ponta |
| Altura do chão | mínima -55, média 81.9, 95% abaixo de 125, máxima 203 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 2192 | 1461 | 33 | 0 | 55% |
| 2 | 1592 | 1082 | 36 | 0 | 53% |
| 3 | 1498 | 886 | 30 | 0 | 59% |
| 4 | 1358 | 724 | 26 | 0 | 56% |
| 5 | 1312 | 934 | 35 | 0 | 41% |

### Estruturas

mina abandonada: 146, câmaras de desafio: 31, portal em ruínas: 23, ruína submersa: 12, naufrágio: 10, vila: 7, ruínas de trilha: 3, templo da selva: 3, cidade ancestral: 1, fortaleza subterrânea: 1, iglu: 1, tesouro enterrado: 1

- Vilas: 7, com 116 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 1%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:forest` | 18.9% | `#3c8232` |
| `minecraft:savanna` | 11.9% | `#b4aa50` |
| `minecraft:jungle` | 9.8% | `#3ca01e` |
| `minecraft:river` | 8.5% | `#5a96e6` |
| `minecraft:plains` | 8.4% | `#96c85a` |
| `minecraft:warm_ocean` | 7.1% | `#3c82c8` |
| `minecraft:sparse_jungle` | 6.2% | `#64aa32` |
| `minecraft:bamboo_jungle` | 3.8% | `#6eb428` |
| `minecraft:lukewarm_ocean` | 3.5% | `#3264b4` |
| `minecraft:savanna_plateau` | 2.8% | `#aaa05a` |
| `minecraft:ocean` | 2.7% | `#2846a0` |
| `minecraft:desert` | 2.2% | `#e6d28c` |

### Blocos sem cor definida

`minecraft:azalea` (78), `minecraft:sea_pickle` (65), `minecraft:flowering_azalea` (54), `minecraft:rail` (13), `minecraft:gold_block` (6), `minecraft:crying_obsidian` (5), `minecraft:ladder` (3)

### Imagens

![mapa](base.mundo-5/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](base.mundo-5/analise.jpg)

![biomas](base.mundo-5/biomas.png)
