# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 8: "-5526801173390264477"
- Pré-geração: ok. Raio de 1536 blocos em volta de [976, 1056]
- Chunks novos: 37200, em 1646s. Ritmo: 22.6 chunks por segundo
- Tamanho da pasta de regiões: 400 MB
- Mapa: ok

## Medidas: Pack a, seed 8

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 976, 1056
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 5236 blocos pelo leito sem a água subir, da nascente em 1257, 1804 à foz em 1971, -479, segue para fora da área. Largura mediana 24. Desce 40 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 87% das amostras em campo plano, numa reta de 1500 blocos de 1328, 1344 a 2161, 2591 | 80% em 1.500 blocos | sim |
| Travessia | 25% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.5 a cada 1.000 blocos. Com água larga: 62% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 32.0% da área. Mar: 27.4%. Água doce: 2.94% |
| Cursos de água doce com mais de 1.000 blocos | 1 |
| Água acima do nível do mar | 1.35% |
| Bioma de rio | 1.5%, maior trecho 2944 blocos |
| Terra plana | 54.9% da terra |
| Maior área plana contínua | 2343 blocos de ponta a ponta |
| Bioma de campo | 23.9% da terra |
| Maior campo plano contínuo | 1220 blocos de ponta a ponta |
| Altura do chão | mínima 23, média 88.2, 95% abaixo de 128, máxima 196 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 5236 | 2392 | 24 | 40 | 80% |
| 2 | 446 | 391 | 3 | 0 | 62% |
| 3 | 211 | 164 | 55 | 0 | 0% |
| 4 | 173 | 164 | 3 | 6 | 36% |
| 5 | 168 | 125 | 60 | 0 | 0% |

### Estruturas

mina abandonada: 134, câmaras de desafio: 32, ruína submersa: 24, portal em ruínas: 21, tesouro enterrado: 20, naufrágio: 16, templo da selva: 6, ruínas de trilha: 5, vila: 3, cidade ancestral: 2, fortaleza subterrânea: 1

- Vilas: 3, com 36 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 0%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:ocean` | 15.9% | `#2846a0` |
| `minecraft:savanna` | 14.0% | `#b4aa50` |
| `minecraft:forest` | 12.9% | `#3c8232` |
| `minecraft:jungle` | 11.0% | `#3ca01e` |
| `minecraft:sparse_jungle` | 8.4% | `#64aa32` |
| `minecraft:lukewarm_ocean` | 7.8% | `#3264b4` |
| `minecraft:beach` | 6.5% | `#ece0aa` |
| `minecraft:dark_forest` | 5.4% | `#285424` |
| `minecraft:bamboo_jungle` | 4.6% | `#6eb428` |
| `minecraft:birch_forest` | 3.1% | `#6ea05a` |
| `minecraft:old_growth_birch_forest` | 3.1% | `#78aa64` |
| `minecraft:plains` | 2.1% | `#96c85a` |

### Blocos sem cor definida

`minecraft:azalea` (92), `minecraft:flowering_azalea` (37), `minecraft:iron_bars` (12), `minecraft:gold_block` (10), `minecraft:polished_granite` (7), `minecraft:suspicious_gravel` (7), `minecraft:crying_obsidian` (4)

### Imagens

![mapa](a.mundo-8/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-8/analise.jpg)

![biomas](a.mundo-8/biomas.png)
