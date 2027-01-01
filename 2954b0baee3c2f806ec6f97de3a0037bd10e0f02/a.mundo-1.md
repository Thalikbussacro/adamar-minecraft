# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 1: "4810263957118342176"
- Pré-geração: ok. Raio de 1536 blocos em volta de [-3424, 1888]
- Chunks novos: 37200, em 1635s. Ritmo: 22.8 chunks por segundo
- Tamanho da pasta de regiões: 394 MB
- Mapa: ok

## Medidas: Pack a, seed 1

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em -3424, 1888
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 3438 blocos pelo leito sem a água subir, da nascente em -4571, 2651 à foz em -3020, 353, segue para fora da área. Largura mediana 10. Desce 18 blocos | 3.000 blocos, sem subir morro | sim |
| Campo longo | 100% das amostras em campo plano, numa reta de 1500 blocos de -3424, 1056 a -1924, 1056 | 80% em 1.500 blocos | sim |
| Travessia | 83% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 2.5 a cada 1.000 blocos. Com água larga: 1% | 75% em 2.000 blocos | sim |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 1.1% da área. Mar: 0.0%. Água doce: 1.12% |
| Cursos de água doce com mais de 1.000 blocos | 1 |
| Água acima do nível do mar | 1.12% |
| Bioma de rio | 1.04%, maior trecho 3024 blocos |
| Terra plana | 51.5% da terra |
| Maior área plana contínua | 2354 blocos de ponta a ponta |
| Bioma de campo | 57.9% da terra |
| Maior campo plano contínuo | 1788 blocos de ponta a ponta |
| Altura do chão | mínima 36, média 107.9, 95% abaixo de 149, máxima 231 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 3438 | 2772 | 10 | 18 | 72% |
| 2 | 935 | 791 | 5 | 12 | 64% |
| 3 | 289 | 242 | 5 | 3 | 56% |
| 4 | 212 | 172 | 5 | 0 | 67% |
| 5 | 197 | 184 | 19 | 6 | 31% |

### Estruturas

mina abandonada: 148, câmaras de desafio: 28, portal em ruínas: 20, vila: 18, cidade ancestral: 8, pirâmide do deserto: 8, posto de saqueadores: 4, templo da selva: 1

- Vilas: 18, com 239 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 1%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:savanna` | 46.7% | `#b4aa50` |
| `minecraft:desert` | 18.9% | `#e6d28c` |
| `minecraft:plains` | 6.7% | `#96c85a` |
| `minecraft:forest` | 5.1% | `#3c8232` |
| `minecraft:jungle` | 3.4% | `#3ca01e` |
| `minecraft:savanna_plateau` | 2.4% | `#aaa05a` |
| `minecraft:flower_forest` | 2.0% | `#5a9650` |
| `minecraft:birch_forest` | 1.7% | `#6ea05a` |
| `minecraft:grove` | 1.5% | `#bed2c8` |
| `minecraft:old_growth_birch_forest` | 1.4% | `#78aa64` |
| `minecraft:windswept_hills` | 1.3% | `#828c82` |
| `minecraft:bamboo_jungle` | 1.2% | `#6eb428` |

### Blocos sem cor definida

`minecraft:azalea` (32), `minecraft:flowering_azalea` (24), `minecraft:potted_cactus` (10), `minecraft:carved_pumpkin` (8), `minecraft:ladder` (3), `minecraft:bee_nest` (1), `minecraft:gold_block` (1)

### Imagens

![mapa](a.mundo-1/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-1/analise.jpg)

![biomas](a.mundo-1/biomas.png)
