# Régua de mundo

- Rodada `645658e`, fechada em 01/01/2027, 12:00, horário de Brasília
- Mundos medidos: 30 de 30
- Área medida em cada mundo: 3072 por 3072 blocos em volta do ponto de nascimento
- Nota do pedido: primeira régua, com os três geradores na configuração de fábrica

## Packs comparados

- **base**: terreno do jogo original, como controle
- **a**: UltraTerraForged
- **b**: Tectonic com Dynamic Waters

## Resumo

Cada célula diz em quantas seeds a meta foi atingida.

| Critério | Peso | Meta | base | a | b |
| --- | --- | --- | --- | --- | --- |
| 1. Rio longo | 25 | curso de água doce com 3.000 blocos em que a água nunca sobe | 2 de 10 | 3 de 10 | 5 de 10 |
| 2. Campo longo | 20 | reta de 1.500 blocos com 80% em campo plano | 0 de 10 | 8 de 10 | 4 de 10 |
| 4. Travessia | 15 | 3 em cada 4 caminhadas de 2.000 blocos sem paredão a cada minuto nem água larga | 0 de 10 | 2 de 10 | 1 de 10 |
| **Pontos das metas automáticas** | 60 | | **5** | **26** | **22** |
| 6. Desempenho | 15 | piso a definir pelo dono. Mediana de chunks por segundo na pré-geração | 13,2 | 21,2 | 12,9 |
| 3. Relevo | 15 | nota do dono, olhando os mapas | a avaliar | a avaliar | a avaliar |
| 5. Prévia e horizonte fiéis | 10 | conferência dentro do jogo | a avaliar | a avaliar | a avaliar |

A medição automática cobre 60 dos 100 pontos. O desempenho é medido, mas só vira ponto quando houver piso. Relevo e fidelidade da prévia dependem de olhar o jogo.

O executor do GitHub é mais lento que um computador de jogo. O ritmo de pré-geração serve para comparar os packs entre si.

## Retrato de cada gerador

Mediana entre as seeds medidas.

| Medida | base | a | b |
| --- | --- | --- | --- |
| Maior rio: comprimento pelo leito | 2318 | 2304 | 2678 |
| Maior rio: largura | 31 | 16 | 23 |
| Maior rio: quanto desce da nascente à foz | 0 | 18 | 74 |
| Rios com mais de 1.000 blocos, por mundo | 5 | 2 | 3 |
| Mar, em % da área | 34,8 | 8,9 | 55,7 |
| Água doce, em % da área | 9,7 | 1,6 | 4,6 |
| Bioma de campo, em % da terra | 23,9 | 33,8 | 26,9 |
| Terra plana, em % da terra | 54,9 | 54,5 | 58,9 |
| Ponto mais alto | 183 | 204 | 300 |
| Paredões a cada 1.000 blocos de caminhada | 2,0 | 2,5 | 1,2 |
| Caminhadas que dão em água larga, em % | 84 | 18 | 82 |
| Vilas por mundo | 7 | 10 | 2 |
| Mundos com mais da metade da área em mar | 1 de 10 | 1 de 10 | 7 de 10 |

## Conferências que reprovam

| Conferência | base | a | b |
| --- | --- | --- | --- |
| Mundos que o servidor criou e pré-gerou | 10 de 10 | 10 de 10 | 10 de 10 |
| Erros no log do servidor, soma | 0 | 0 | 0 |
| Vilas por mundo, mediana | 7 | 10 | 2 |
| Construções de vila conferidas, soma | 959 | 1173 | 474 |
| Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta) | 1% | 1% | 1% |
| Construções sobre água | 0% | 0% | 0% |

O pack base é o controle: mostra quanto disso já acontece no jogo original.

## Medidas por seed

Em negrito, a meta atingida.

### Maior curso de água doce

Comprimento seguindo o leito, da nascente à foz, em blocos. "Ou mais" quando o rio sai da área medida. "Desce" é a diferença de altura entre as pontas: zero quer dizer rio parado no nível do mar.

| Seed | base | a | b |
| --- | --- | --- | --- |
| 1 | **3106, largura 31, desce 0** | **3438 ou mais, largura 10, desce 18** | **4568, largura 23, desce 81** |
| 2 | 2103 ou mais, largura 31, desce 0 | 1811, largura 15, desce 16 | 1701, largura 24, desce 66 |
| 3 | 2445 ou mais, largura 34, desce 0 | 67, largura 80, desce 0 | **3057, largura 29, desce 50** |
| 4 | 2569, largura 29, desce 0 | 2286, largura 14, desce 18 | **5274 ou mais, largura 52, desce 30** |
| 5 | 2192, largura 33, desce 0 | 2320 ou mais, largura 16, desce 49 | 699, largura 7, desce 41 |
| 6 | 1513, largura 46, desce 0 | 2288, largura 23, desce 49 | 2299, largura 19, desce 85 |
| 7 | 1231, largura 34, desce 0 | 2369 ou mais, largura 12, desce 40 | 1245, largura 5, desce 21 |
| 8 | 2639, largura 31, desce 0 | **5236 ou mais, largura 24, desce 40** | **4206 ou mais, largura 22, desce 163** |
| 9 | **3247 ou mais, largura 30, desce 0** | 1756 ou mais, largura 16, desce 3 | **3145, largura 29, desce 139** |
| 10 | 1121, largura 29, desce 0 | **3673 ou mais, largura 13, desce 3** | 1858 ou mais, largura 23, desce 136 |

### Melhor reta de campo

Parte das amostras em campo plano, na melhor reta de 1.500 blocos.

| Seed | base | a | b |
| --- | --- | --- | --- |
| 1 | 65%, campo em 31,3% da terra | **100%, campo em 57,9% da terra** | **81%, campo em 30,4% da terra** |
| 2 | 52%, campo em 14,0% da terra | 74%, campo em 10,7% da terra | 74%, campo em 21,9% da terra |
| 3 | 71%, campo em 18,6% da terra | 3%, campo em 20,9% da terra | **81%, campo em 17,0% da terra** |
| 4 | 58%, campo em 21,9% da terra | **84%, campo em 45,4% da terra** | 74%, campo em 27,2% da terra |
| 5 | 65%, campo em 32,3% da terra | **97%, campo em 48,5% da terra** | 61%, campo em 44,8% da terra |
| 6 | 55%, campo em 22,3% da terra | **81%, campo em 17,9% da terra** | 45%, campo em 16,1% da terra |
| 7 | 48%, campo em 19,2% da terra | **97%, campo em 46,7% da terra** | **84%, campo em 25,5% da terra** |
| 8 | 58%, campo em 25,4% da terra | **87%, campo em 23,9% da terra** | **81%, campo em 43,8% da terra** |
| 9 | 61%, campo em 39,1% da terra | **87%, campo em 36,2% da terra** | 71%, campo em 34,7% da terra |
| 10 | 68%, campo em 36,3% da terra | **84%, campo em 31,4% da terra** | 65%, campo em 26,5% da terra |

### Travessia a pé

| Seed | base | a | b |
| --- | --- | --- | --- |
| 1 | 17% passam, 1,5 paredões a cada 1.000, água larga em 80% | **83% passam, 2,5 paredões a cada 1.000, água larga em 1%** | **83% passam, 1,5 paredões a cada 1.000, água larga em 7%** |
| 2 | 27% passam, 2,8 paredões a cada 1.000, água larga em 56% | 49% passam, 3,0 paredões a cada 1.000, água larga em 20% | 9% passam, 0,2 paredões a cada 1.000, água larga em 91% |
| 3 | 32% passam, 4,0 paredões a cada 1.000, água larga em 32% | 0% passam, 0,0 paredões a cada 1.000, água larga em 100% | 66% passam, 2,0 paredões a cada 1.000, água larga em 25% |
| 4 | 38% passam, 2,0 paredões a cada 1.000, água larga em 55% | 66% passam, 2,5 paredões a cada 1.000, água larga em 15% | 19% passam, 1,0 paredões a cada 1.000, água larga em 81% |
| 5 | 38% passam, 3,0 paredões a cada 1.000, água larga em 44% | 61% passam, 2,5 paredões a cada 1.000, água larga em 7% | 0% passam, 1,5 paredões a cada 1.000, água larga em 100% |
| 6 | 10% passam, 2,0 paredões a cada 1.000, água larga em 89% | 44% passam, 1,5 paredões a cada 1.000, água larga em 54% | 14% passam, 2,0 paredões a cada 1.000, água larga em 82% |
| 7 | 0% passam, 1,0 paredões a cada 1.000, água larga em 100% | **76% passam, 1,5 paredões a cada 1.000, água larga em 22%** | 0% passam, 0,0 paredões a cada 1.000, água larga em 100% |
| 8 | 6% passam, 2,0 paredões a cada 1.000, água larga em 91% | 25% passam, 2,5 paredões a cada 1.000, água larga em 62% | 18% passam, 0,5 paredões a cada 1.000, água larga em 82% |
| 9 | 5% passam, 2,5 paredões a cada 1.000, água larga em 90% | 30% passam, 5,0 paredões a cada 1.000, água larga em 4% | 54% passam, 1,0 paredões a cada 1.000, água larga em 42% |
| 10 | 0% passam, 1,5 paredões a cada 1.000, água larga em 100% | 25% passam, 5,2 paredões a cada 1.000, água larga em 7% | 8% passam, 2,0 paredões a cada 1.000, água larga em 91% |

### Água e relevo

| Seed | base | a | b |
| --- | --- | --- | --- |
| 1 | mar 35,8%, água doce 8,8%, plano 62,8%, altura até 162 | mar 0,0%, água doce 1,1%, plano 51,5%, altura até 231 | mar 0,0%, água doce 10,4%, plano 61,6%, altura até 301 |
| 2 | mar 14,5%, água doce 16,1%, plano 57,0%, altura até 145 | mar 11,7%, água doce 1,5%, plano 52,2%, altura até 219 | mar 58,4%, água doce 5,2%, plano 76,2%, altura até 193 |
| 3 | mar 5,0%, água doce 14,2%, plano 48,2%, altura até 197 | mar 99,2%, água doce 0,0%, plano 54,2%, altura até 75 | mar 0,3%, água doce 12,2%, plano 52,6%, altura até 301 |
| 4 | mar 10,2%, água doce 13,4%, plano 58,1%, altura até 197 | mar 0,0%, água doce 2,4%, plano 55,4%, altura até 183 | mar 54,4%, água doce 5,6%, plano 60,1%, altura até 201 |
| 5 | mar 17,2%, água doce 11,1%, plano 50,0%, altura até 203 | mar 6,1%, água doce 1,9%, plano 58,3%, altura até 202 | mar 81,6%, água doce 0,5%, plano 57,6%, altura até 207 |
| 6 | mar 34,1%, água doce 10,6%, plano 52,7%, altura até 184 | mar 28,3%, água doce 1,6%, plano 61,0%, altura até 198 | mar 58,5%, água doce 3,5%, plano 49,0%, altura até 302 |
| 7 | mar 67,8%, água doce 4,2%, plano 52,2%, altura até 182 | mar 14,7%, água doce 1,5%, plano 44,1%, altura até 211 | mar 66,6%, água doce 2,5%, plano 79,4%, altura até 150 |
| 8 | mar 35,5%, água doce 8,0%, plano 59,3%, altura até 155 | mar 27,4%, água doce 2,9%, plano 54,9%, altura até 196 | mar 57,0%, água doce 2,7%, plano 60,9%, altura até 302 |
| 9 | mar 42,4%, água doce 7,0%, plano 48,9%, altura até 209 | mar 3,1%, água doce 1,0%, plano 49,7%, altura até 207 | mar 16,7%, água doce 12,7%, plano 50,4%, altura até 302 |
| 10 | mar 46,8%, água doce 8,1%, plano 57,6%, altura até 176 | mar 0,0%, água doce 1,9%, plano 57,6%, altura até 218 | mar 54,4%, água doce 3,9%, plano 49,6%, altura até 298 |

### Estruturas na área

| Seed | base | a | b |
| --- | --- | --- | --- |
| 1 | mina abandonada: 148, câmaras de desafio: 31, ruína submersa: 31, portal em ruínas: 25, naufrágio: 22, monumento oceânico: 4 | mina abandonada: 148, câmaras de desafio: 28, portal em ruínas: 20, vila: 18, cidade ancestral: 8, pirâmide do deserto: 8 | mina abandonada: 120, câmaras de desafio: 28, portal em ruínas: 19, cidade ancestral: 8, iglu: 5, vila: 5 |
| 2 | mina abandonada: 150, câmaras de desafio: 30, portal em ruínas: 21, ruína submersa: 14, naufrágio: 11, cabana do pântano: 8 | mina abandonada: 128, câmaras de desafio: 32, portal em ruínas: 24, templo da selva: 15, cidade ancestral: 11, ruína submersa: 11 | mina abandonada: 150, ruína submersa: 53, naufrágio: 41, câmaras de desafio: 30, portal em ruínas: 20, tesouro enterrado: 12 |
| 3 | mina abandonada: 110, câmaras de desafio: 26, portal em ruínas: 23, vila: 9, cidade ancestral: 7, pirâmide do deserto: 3 | mina abandonada: 118, câmaras de desafio: 31, portal em ruínas: 24, ruína submersa: 23, naufrágio: 20, monumento oceânico: 13 | mina abandonada: 100, câmaras de desafio: 22, portal em ruínas: 14, cidade ancestral: 13, pirâmide do deserto: 6, vila: 4 |
| 4 | mina abandonada: 122, câmaras de desafio: 28, portal em ruínas: 21, tesouro enterrado: 8, naufrágio: 7, ruína submersa: 7 | mina abandonada: 136, câmaras de desafio: 27, portal em ruínas: 25, vila: 14, cidade ancestral: 5, pirâmide do deserto: 2 | mina abandonada: 122, ruína submersa: 50, naufrágio: 35, câmaras de desafio: 26, portal em ruínas: 17, monumento oceânico: 7 |
| 5 | mina abandonada: 146, câmaras de desafio: 31, portal em ruínas: 23, ruína submersa: 12, naufrágio: 10, vila: 7 | mina abandonada: 149, câmaras de desafio: 27, portal em ruínas: 21, vila: 11, cidade ancestral: 5, naufrágio: 5 | mina abandonada: 152, ruína submersa: 74, naufrágio: 49, câmaras de desafio: 32, portal em ruínas: 23, monumento oceânico: 13 |
| 6 | mina abandonada: 161, ruína submersa: 33, câmaras de desafio: 31, naufrágio: 23, portal em ruínas: 21, vila: 9 | mina abandonada: 141, câmaras de desafio: 30, ruína submersa: 26, portal em ruínas: 25, naufrágio: 22, tesouro enterrado: 8 | mina abandonada: 140, ruína submersa: 61, naufrágio: 40, câmaras de desafio: 27, portal em ruínas: 21, cidade ancestral: 11 |
| 7 | mina abandonada: 122, ruína submersa: 70, naufrágio: 44, câmaras de desafio: 33, tesouro enterrado: 24, portal em ruínas: 23 | mina abandonada: 138, câmaras de desafio: 24, portal em ruínas: 23, ruína submersa: 16, cidade ancestral: 14, naufrágio: 12 | mina abandonada: 136, ruína submersa: 50, naufrágio: 46, câmaras de desafio: 31, portal em ruínas: 23, tesouro enterrado: 22 |
| 8 | mina abandonada: 136, ruína submersa: 35, câmaras de desafio: 34, portal em ruínas: 22, naufrágio: 21, tesouro enterrado: 7 | mina abandonada: 134, câmaras de desafio: 32, ruína submersa: 24, portal em ruínas: 21, tesouro enterrado: 20, naufrágio: 16 | mina abandonada: 137, ruína submersa: 51, naufrágio: 37, câmaras de desafio: 30, portal em ruínas: 24, monumento oceânico: 8 |
| 9 | mina abandonada: 147, ruína submersa: 38, câmaras de desafio: 32, naufrágio: 31, portal em ruínas: 22, vila: 15 | mina abandonada: 149, câmaras de desafio: 25, portal em ruínas: 25, vila: 15, cidade ancestral: 10, iglu: 10 | mina abandonada: 103, câmaras de desafio: 23, cidade ancestral: 16, ruína submersa: 16, portal em ruínas: 12, naufrágio: 9 |
| 10 | mina abandonada: 137, ruína submersa: 37, câmaras de desafio: 32, naufrágio: 26, portal em ruínas: 23, tesouro enterrado: 9 | mina abandonada: 141, câmaras de desafio: 29, portal em ruínas: 23, vila: 16, pirâmide do deserto: 6, posto de saqueadores: 5 | mina abandonada: 120, ruína submersa: 54, naufrágio: 37, câmaras de desafio: 28, portal em ruínas: 17, monumento oceânico: 11 |

### Pré-geração

| Seed | base | a | b |
| --- | --- | --- | --- |
| 1 | 15,2 chunks por segundo, 40 min, 397 MB | 22,8 chunks por segundo, 27 min, 394 MB | 13,9 chunks por segundo, 44 min, 428 MB |
| 2 | 11,7 chunks por segundo, 52 min, 405 MB | 17,8 chunks por segundo, 34 min, 455 MB | 12,0 chunks por segundo, 51 min, 413 MB |
| 3 | 14,5 chunks por segundo, 42 min, 387 MB | 15,8 chunks por segundo, 39 min, 400 MB | 12,6 chunks por segundo, 49 min, 424 MB |
| 4 | 13,0 chunks por segundo, 47 min, 400 MB | 21,0 chunks por segundo, 29 min, 375 MB | 14,1 chunks por segundo, 44 min, 425 MB |
| 5 | 18,3 chunks por segundo, 33 min, 430 MB | 25,4 chunks por segundo, 24 min, 381 MB | 9,8 chunks por segundo, 63 min, 405 MB |
| 6 | 13,3 chunks por segundo, 46 min, 390 MB | 19,7 chunks por segundo, 31 min, 407 MB | 12,0 chunks por segundo, 51 min, 444 MB |
| 7 | 12,7 chunks por segundo, 48 min, 390 MB | 22,2 chunks por segundo, 27 min, 392 MB | 13,2 chunks por segundo, 47 min, 428 MB |
| 8 | 16,2 chunks por segundo, 38 min, 387 MB | 22,6 chunks por segundo, 27 min, 400 MB | 12,2 chunks por segundo, 50 min, 397 MB |
| 9 | 12,5 chunks por segundo, 49 min, 381 MB | 18,7 chunks por segundo, 33 min, 381 MB | 13,4 chunks por segundo, 46 min, 460 MB |
| 10 | 12,8 chunks por segundo, 48 min, 380 MB | 21,4 chunks por segundo, 28 min, 381 MB | 14,7 chunks por segundo, 42 min, 436 MB |

## Mapas

Cada linha é uma seed. As colunas seguem a ordem: base, a, b.

![mosaico](645658e95a6af8b3519574b76c6b73231bedf837/regua/mosaico.jpg)

Mapa inteiro, imagem da análise e relatório de cada mundo:

| Seed | base | a | b |
| --- | --- | --- | --- |
| 1 | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-1/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-1/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-1/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-1.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-1/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-1/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-1/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-1.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-1/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-1/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-1/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-1.md) |
| 2 | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-2/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-2/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-2/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-2.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-2/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-2/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-2/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-2.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-2/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-2/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-2/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-2.md) |
| 3 | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-3/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-3/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-3/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-3.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-3/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-3/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-3/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-3.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-3/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-3/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-3/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-3.md) |
| 4 | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-4/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-4/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-4/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-4.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-4/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-4/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-4/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-4.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-4/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-4/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-4/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-4.md) |
| 5 | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-5/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-5/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-5/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-5.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-5/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-5/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-5/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-5.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-5/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-5/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-5/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-5.md) |
| 6 | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-6/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-6/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-6/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-6.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-6/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-6/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-6/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-6.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-6/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-6/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-6/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-6.md) |
| 7 | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-7/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-7/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-7/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-7.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-7/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-7/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-7/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-7.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-7/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-7/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-7/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-7.md) |
| 8 | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-8/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-8/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-8/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-8.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-8/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-8/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-8/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-8.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-8/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-8/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-8/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-8.md) |
| 9 | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-9/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-9/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-9/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-9.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-9/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-9/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-9/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-9.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-9/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-9/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-9/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-9.md) |
| 10 | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-10/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-10/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-10/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/base.mundo-10.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-10/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-10/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-10/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/a.mundo-10.md) | [mapa](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-10/mapa.jpg), [análise](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-10/analise.jpg), [biomas](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-10/biomas.png), [relatório](645658e95a6af8b3519574b76c6b73231bedf837/b.mundo-10.md) |
