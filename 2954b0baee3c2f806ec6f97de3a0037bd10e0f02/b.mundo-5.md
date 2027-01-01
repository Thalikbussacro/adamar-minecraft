# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 5: "6601428837519920043"
- Pré-geração: ok. Raio de 1536 blocos em volta de [16, -16]
- Chunks novos: 37200, em 3792s. Ritmo: 9.8 chunks por segundo
- Tamanho da pasta de regiões: 405 MB
- Mapa: ok

## Medidas: Pack b, seed 5

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 16, -16
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 699 blocos pelo leito sem a água subir, da nascente em -1351, 627 à foz em -1338, 225. Largura mediana 7. Desce 41 blocos | 3.000 blocos, sem subir morro | não |
| Campo longo | 61% das amostras em campo plano, numa reta de 1500 blocos de -1520, 512 a -20, 512 | 80% em 1.500 blocos | não |
| Travessia | 0% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 1.5 a cada 1.000 blocos. Com água larga: 100% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 82.6% da área. Mar: 81.6%. Água doce: 0.54% |
| Cursos de água doce com mais de 1.000 blocos | 0 |
| Água acima do nível do mar | 0.47% |
| Bioma de rio | 0.46%, maior trecho 458 blocos |
| Terra plana | 57.6% da terra |
| Maior área plana contínua | 962 blocos de ponta a ponta |
| Bioma de campo | 44.8% da terra |
| Maior campo plano contínuo | 825 blocos de ponta a ponta |
| Altura do chão | mínima -9, média 93.5, 95% abaixo de 130, máxima 207 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 699 | 402 | 7 | 41 | 55% |
| 2 | 495 | 392 | 9 | 83 | 70% |
| 3 | 432 | 319 | 7 | 12 | 63% |
| 4 | 382 | 300 | 7 | 7 | 63% |
| 5 | 343 | 136 | 5 | 39 | 70% |

### Estruturas

mina abandonada: 152, ruína submersa: 74, naufrágio: 49, câmaras de desafio: 32, portal em ruínas: 23, monumento oceânico: 13, tesouro enterrado: 4, cidade ancestral: 3, vila: 2, fortaleza subterrânea: 1

- Vilas: 2, com 40 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:deep_lukewarm_ocean` | 32.0% | `#244e96` |
| `minecraft:lukewarm_ocean` | 19.1% | `#3264b4` |
| `minecraft:warm_ocean` | 13.0% | `#3c82c8` |
| `minecraft:deep_ocean` | 5.0% | `#1c3282` |
| `minecraft:ocean` | 4.9% | `#2846a0` |
| `minecraft:savanna` | 4.8% | `#b4aa50` |
| `minecraft:cold_ocean` | 3.4% | `#3c5aaa` |
| `minecraft:deep_cold_ocean` | 2.5% | `#28408c` |
| `minecraft:stony_shore` | 2.3% | `#8c8c8c` |
| `minecraft:forest` | 1.7% | `#3c8232` |
| `minecraft:plains` | 1.5% | `#96c85a` |
| `minecraft:bamboo_jungle` | 1.1% | `#6eb428` |

### Blocos sem cor definida

`minecraft:azalea` (9), `minecraft:polished_granite` (5), `minecraft:flowering_azalea` (5), `minecraft:crying_obsidian` (3), `minecraft:gold_block` (1)

### Imagens

![mapa](b.mundo-5/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](b.mundo-5/analise.jpg)

![biomas](b.mundo-5/biomas.png)
