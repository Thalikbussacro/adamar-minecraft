# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Mundo guardado de uma execução anterior. O servidor não subiu nesta. Só a medição foi refeita.
- Seed 9: "8120046693315577902"
- Pré-geração: ok. Raio de 1536 blocos em volta de [240, 256]
- Chunks novos: 37200, em 1990s. Ritmo: 18.7 chunks por segundo
- Tamanho da pasta de regiões: 381 MB
- Mapa: ok

## Medidas: Pack a, seed 9

- Área medida: 3072 por 3072 blocos, 36864 chunks, centro em 240, 256
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 1756 blocos pelo leito sem a água subir, da nascente em -1295, 123 à foz em -451, 1274, segue para fora da área. Largura mediana 16. Desce 3 blocos | 3.000 blocos, sem subir morro | não |
| Campo longo | 87% das amostras em campo plano, numa reta de 1500 blocos de 1535, 1440 a 64, 1733 | 80% em 1.500 blocos | sim |
| Travessia | 30% de 96 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 5.0 a cada 1.000 blocos. Com água larga: 4% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 4.4% da área. Mar: 3.1%. Água doce: 1.04% |
| Cursos de água doce com mais de 1.000 blocos | 2 |
| Água acima do nível do mar | 0.95% |
| Bioma de rio | 0.8%, maior trecho 2517 blocos |
| Terra plana | 49.7% da terra |
| Maior área plana contínua | 3314 blocos de ponta a ponta |
| Bioma de campo | 36.2% da terra |
| Maior campo plano contínuo | 1476 blocos de ponta a ponta |
| Altura do chão | mínima 15, média 101.3, 95% abaixo de 150, máxima 207 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desce | Em bioma de rio |
| --- | --- | --- | --- | --- | --- |
| 1 | 1756 | 1427 | 16 | 3 | 80% |
| 2 | 1503 | 667 | 3 | 21 | 56% |
| 3 | 392 | 342 | 11 | 6 | 46% |
| 4 | 345 | 311 | 9 | 0 | 79% |
| 5 | 247 | 231 | 15 | 0 | 87% |

### Estruturas

mina abandonada: 149, câmaras de desafio: 25, portal em ruínas: 25, vila: 15, cidade ancestral: 10, iglu: 10, pirâmide do deserto: 6, ruína submersa: 5, ruínas de trilha: 4, naufrágio: 3, posto de saqueadores: 2

- Vilas: 15, com 206 construções conferidas
- Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta): 1%
- Construções sobre água: 0%
- Desvio mediano entre a base da construção e o terreno: 1.0 bloco(s)

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:desert` | 14.4% | `#e6d28c` |
| `minecraft:snowy_plains` | 12.9% | `#f0f6f6` |
| `minecraft:savanna` | 12.9% | `#b4aa50` |
| `minecraft:badlands` | 8.3% | `#c86e32` |
| `minecraft:forest` | 6.6% | `#3c8232` |
| `minecraft:snowy_taiga` | 5.8% | `#96b4aa` |
| `minecraft:wooded_badlands` | 5.4% | `#b48246` |
| `minecraft:plains` | 5.1% | `#96c85a` |
| `minecraft:frozen_ocean` | 4.1% | `#96aadc` |
| `minecraft:taiga` | 3.8% | `#326450` |
| `minecraft:grove` | 3.2% | `#bed2c8` |
| `minecraft:old_growth_pine_taiga` | 2.5% | `#3c6046` |

### Blocos sem cor definida

`minecraft:rail` (186), `minecraft:azalea` (60), `minecraft:flowering_azalea` (30), `minecraft:iron_bars` (9), `minecraft:potted_cactus` (9), `minecraft:gold_block` (3), `minecraft:diorite_wall` (3), `minecraft:jack_o_lantern` (3), `minecraft:crying_obsidian` (2), `minecraft:ladder` (1), `minecraft:suspicious_gravel` (1)

### Imagens

![mapa](a.mundo-9/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-9/analise.jpg)

![biomas](a.mundo-9/biomas.png)
