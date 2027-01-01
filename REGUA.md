# Régua de mundo

- Rodada `54042e1`, fechada em 01/01/2027, 13:09, horário de Brasília
- Mundos medidos: 24 de 24
- Área medida em cada mundo: 3072 por 3072 blocos em volta do ponto de nascimento
- Nota do pedido: régua 4, afinação dos rios do UltraTerraForged. a é a configuração de fábrica, a2 rio largo, a3 rio grande e menos rios, a4 rio largo sem continente pulado

## Packs comparados

- **a**: UltraTerraForged
- **a2**: UltraTerraForged com rio largo
- **a3**: UltraTerraForged com rio grande e menos rios
- **a4**: UltraTerraForged com rio largo e sem continente pulado

## Resumo

Cada célula diz em quantas seeds a meta foi atingida.

| Critério | Peso | Meta | a | a2 | a3 | a4 |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Rio longo | 25 | curso de água doce com 3.000 blocos em que a água nunca sobe | 1 de 6 | 0 de 6 | 0 de 6 | 0 de 6 |
| 2. Campo longo | 20 | reta de 1.500 blocos com 80% em campo plano | 4 de 6 | 4 de 6 | 4 de 6 | 5 de 6 |
| 4. Travessia | 15 | 3 em cada 4 caminhadas de 2.000 blocos sem paredão a cada minuto nem água larga | 1 de 6 | 1 de 6 | 1 de 6 | 1 de 6 |
| **Pontos das metas automáticas** | 60 | | **20** | **16** | **16** | **19** |
| 6. Desempenho | 15 | piso a definir pelo dono. Mediana de chunks por segundo na pré-geração | 20,4 | 19,9 | 20,5 | 23,1 |
| 3. Relevo | 15 | nota do dono, olhando os mapas | a avaliar | a avaliar | a avaliar | a avaliar |
| 5. Prévia e horizonte fiéis | 10 | conferência dentro do jogo | a avaliar | a avaliar | a avaliar | a avaliar |

A medição automática cobre 60 dos 100 pontos. O desempenho é medido, mas só vira ponto quando houver piso. Relevo e fidelidade da prévia dependem de olhar o jogo.

O executor do GitHub é mais lento que um computador de jogo. O ritmo de pré-geração serve para comparar os packs entre si.

## Retrato de cada gerador

Mediana entre as seeds medidas.

| Medida | a | a2 | a3 | a4 |
| --- | --- | --- | --- | --- |
| Maior rio: comprimento pelo leito | 2287 | 1340 | 906 | 1467 |
| Maior rio: largura | 16 | 23 | 36 | 23 |
| Maior rio: quanto desce da nascente à foz | 18 | 20 | 14 | 20 |
| Rios com mais de 1.000 blocos, por mundo | 2 | 1 | 0 | 1 |
| Mar, em % da área | 8,9 | 8,8 | 8,9 | 8,8 |
| Água doce, em % da área | 1,6 | 2,1 | 2,7 | 2,1 |
| Bioma de campo, em % da terra | 33,1 | 33,1 | 33,2 | 36,7 |
| Terra plana, em % da terra | 54,8 | 54,6 | 54,9 | 54,4 |
| Ponto mais alto | 200 | 200 | 200 | 200 |
| Paredões a cada 1.000 blocos de caminhada | 2,5 | 2,4 | 2,2 | 2,4 |
| Caminhadas que dão em água larga, em % | 18 | 18 | 14 | 18 |
| Vilas por mundo | 7 | 7 | 6 | 9 |
| Mundos com mais da metade da área em mar | 1 de 6 | 1 de 6 | 1 de 6 | 0 de 6 |

## Conferências que reprovam

| Conferência | a | a2 | a3 | a4 |
| --- | --- | --- | --- | --- |
| Mundos que o servidor criou e pré-gerou | 6 de 6 | 6 de 6 | 6 de 6 | 6 de 6 |
| Erros no log do servidor, soma | 0 | 0 | 0 | 0 |
| Vilas por mundo, mediana | 7 | 7 | 6 | 9 |
| Construções de vila conferidas, soma | 616 | 608 | 605 | 690 |
| Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta) | 1% | 1% | 1% | 1% |
| Construções sobre água | 0% | 0% | 0% | 0% |

O pack base é o controle: mostra quanto disso já acontece no jogo original.

## Medidas por seed

Em negrito, a meta atingida.

### Maior curso de água doce

Comprimento seguindo o leito, da nascente à foz, em blocos. "Ou mais" quando o rio sai da área medida. "Desce" é a diferença de altura entre as pontas: zero quer dizer rio parado no nível do mar.

| Seed | a | a2 | a3 | a4 |
| --- | --- | --- | --- | --- |
| 1 | **3438 ou mais, largura 10, desce 18** | 2243 ou mais, largura 23, desce 18 | 2048, largura 21, desce 15 | 2243 ou mais, largura 23, desce 18 |
| 2 | 1811, largura 15, desce 16 | 1582, largura 27, desce 28 | 802 ou mais, largura 36, desce 9 | 1582, largura 27, desce 28 |
| 3 | 67, largura 80, desce 0 | 67, largura 80, desce 0 | 67, largura 80, desce 0 | 2026 ou mais, largura 35, desce 0 |
| 4 | 2286, largura 14, desce 18 | 784, largura 11, desce 21 | 629 ou mais, largura 21, desce 12 | 784, largura 11, desce 21 |
| 5 | 2320 ou mais, largura 16, desce 49 | 1328, largura 23, desce 55 | 1205, largura 39, desce 24 | 1328, largura 23, desce 55 |
| 6 | 2288, largura 23, desce 49 | 1352, largura 8, desce 12 | 1011 ou mais, largura 35, desce 16 | 1352, largura 8, desce 12 |

### Melhor reta de campo

Parte das amostras em campo plano, na melhor reta de 1.500 blocos.

| Seed | a | a2 | a3 | a4 |
| --- | --- | --- | --- | --- |
| 1 | **100%, campo em 57,9% da terra** | **100%, campo em 58,0% da terra** | **100%, campo em 56,6% da terra** | **100%, campo em 58,0% da terra** |
| 2 | 74%, campo em 10,7% da terra | 74%, campo em 10,8% da terra | 65%, campo em 10,0% da terra | 74%, campo em 10,8% da terra |
| 3 | 3%, campo em 20,9% da terra | 3%, campo em 21,0% da terra | 3%, campo em 21,0% da terra | **81%, campo em 28,1% da terra** |
| 4 | **84%, campo em 45,4% da terra** | **81%, campo em 45,3% da terra** | **87%, campo em 45,4% da terra** | **81%, campo em 45,3% da terra** |
| 5 | **97%, campo em 48,5% da terra** | **100%, campo em 48,4% da terra** | **90%, campo em 46,6% da terra** | **100%, campo em 48,4% da terra** |
| 6 | **81%, campo em 17,9% da terra** | **81%, campo em 17,9% da terra** | **81%, campo em 17,6% da terra** | **81%, campo em 17,9% da terra** |

### Travessia a pé

| Seed | a | a2 | a3 | a4 |
| --- | --- | --- | --- | --- |
| 1 | **83% passam, 2,5 paredões a cada 1.000, água larga em 1%** | **85% passam, 2,2 paredões a cada 1.000, água larga em 1%** | **77% passam, 2,0 paredões a cada 1.000, água larga em 7%** | **85% passam, 2,2 paredões a cada 1.000, água larga em 1%** |
| 2 | 49% passam, 3,0 paredões a cada 1.000, água larga em 20% | 53% passam, 2,8 paredões a cada 1.000, água larga em 20% | 50% passam, 3,2 paredões a cada 1.000, água larga em 19% | 52% passam, 2,5 paredões a cada 1.000, água larga em 20% |
| 3 | 0% passam, 0,0 paredões a cada 1.000, água larga em 100% | 0% passam, 0,0 paredões a cada 1.000, água larga em 100% | 0% passam, 0,0 paredões a cada 1.000, água larga em 100% | 50% passam, 1,5 paredões a cada 1.000, água larga em 38% |
| 4 | 66% passam, 2,5 paredões a cada 1.000, água larga em 15% | 65% passam, 2,5 paredões a cada 1.000, água larga em 16% | 67% passam, 2,5 paredões a cada 1.000, água larga em 7% | 66% passam, 2,5 paredões a cada 1.000, água larga em 16% |
| 5 | 61% passam, 2,5 paredões a cada 1.000, água larga em 7% | 61% passam, 2,8 paredões a cada 1.000, água larga em 7% | 57% passam, 2,5 paredões a cada 1.000, água larga em 10% | 62% passam, 2,8 paredões a cada 1.000, água larga em 7% |
| 6 | 44% passam, 1,5 paredões a cada 1.000, água larga em 54% | 41% passam, 1,5 paredões a cada 1.000, água larga em 57% | 47% passam, 1,5 paredões a cada 1.000, água larga em 53% | 41% passam, 1,5 paredões a cada 1.000, água larga em 57% |

### Água e relevo

| Seed | a | a2 | a3 | a4 |
| --- | --- | --- | --- | --- |
| 1 | mar 0,0%, água doce 1,1%, plano 51,5%, altura até 231 | mar 0,0%, água doce 1,9%, plano 51,5%, altura até 231 | mar 0,0%, água doce 3,2%, plano 52,0%, altura até 225 | mar 0,0%, água doce 1,9%, plano 51,5%, altura até 231 |
| 2 | mar 11,7%, água doce 1,5%, plano 52,2%, altura até 219 | mar 11,6%, água doce 1,9%, plano 52,2%, altura até 219 | mar 11,7%, água doce 1,2%, plano 52,7%, altura até 219 | mar 11,6%, água doce 1,9%, plano 52,2%, altura até 219 |
| 3 | mar 99,2%, água doce 0,0%, plano 54,2%, altura até 75 | mar 99,2%, água doce 0,0%, plano 54,1%, altura até 77 | mar 99,2%, água doce 0,0%, plano 54,1%, altura até 77 | mar 32,5%, água doce 1,7%, plano 53,6%, altura até 198 |
| 4 | mar 0,0%, água doce 2,4%, plano 55,4%, altura até 183 | mar 0,0%, água doce 2,7%, plano 55,1%, altura até 183 | mar 0,0%, água doce 3,4%, plano 55,6%, altura até 182 | mar 0,0%, água doce 2,7%, plano 55,1%, altura até 183 |
| 5 | mar 6,1%, água doce 1,9%, plano 58,3%, altura até 202 | mar 6,1%, água doce 2,8%, plano 58,2%, altura até 202 | mar 6,1%, água doce 4,6%, plano 57,6%, altura até 202 | mar 6,1%, água doce 2,8%, plano 58,1%, altura até 202 |
| 6 | mar 28,3%, água doce 1,6%, plano 61,0%, altura até 198 | mar 28,3%, água doce 2,2%, plano 60,5%, altura até 198 | mar 28,6%, água doce 2,1%, plano 60,6%, altura até 198 | mar 28,3%, água doce 2,2%, plano 60,4%, altura até 198 |

### Estruturas na área

| Seed | a | a2 | a3 | a4 |
| --- | --- | --- | --- | --- |
| 1 | mina abandonada: 148, câmaras de desafio: 28, portal em ruínas: 20, vila: 18, cidade ancestral: 8, pirâmide do deserto: 8 | mina abandonada: 148, câmaras de desafio: 28, portal em ruínas: 20, vila: 18, cidade ancestral: 8, pirâmide do deserto: 8 | mina abandonada: 148, câmaras de desafio: 28, portal em ruínas: 20, vila: 18, pirâmide do deserto: 8, cidade ancestral: 7 | mina abandonada: 148, câmaras de desafio: 28, portal em ruínas: 20, vila: 18, cidade ancestral: 8, pirâmide do deserto: 8 |
| 2 | mina abandonada: 128, câmaras de desafio: 32, portal em ruínas: 24, templo da selva: 15, cidade ancestral: 11, ruína submersa: 11 | mina abandonada: 128, câmaras de desafio: 32, portal em ruínas: 24, templo da selva: 15, cidade ancestral: 11, ruína submersa: 11 | mina abandonada: 128, câmaras de desafio: 32, portal em ruínas: 24, templo da selva: 15, cidade ancestral: 11, ruína submersa: 11 | mina abandonada: 128, câmaras de desafio: 32, portal em ruínas: 24, templo da selva: 15, cidade ancestral: 11, ruína submersa: 11 |
| 3 | mina abandonada: 118, câmaras de desafio: 31, portal em ruínas: 24, ruína submersa: 23, naufrágio: 20, monumento oceânico: 13 | mina abandonada: 118, câmaras de desafio: 31, portal em ruínas: 24, ruína submersa: 22, naufrágio: 18, monumento oceânico: 11 | mina abandonada: 118, câmaras de desafio: 31, portal em ruínas: 24, naufrágio: 23, ruína submersa: 23, monumento oceânico: 12 | mina abandonada: 107, câmaras de desafio: 28, portal em ruínas: 24, ruína submersa: 24, naufrágio: 18, cidade ancestral: 7 |
| 4 | mina abandonada: 136, câmaras de desafio: 27, portal em ruínas: 25, vila: 14, cidade ancestral: 5, pirâmide do deserto: 2 | mina abandonada: 136, câmaras de desafio: 27, portal em ruínas: 25, vila: 14, cidade ancestral: 5, pirâmide do deserto: 2 | mina abandonada: 137, câmaras de desafio: 27, portal em ruínas: 25, vila: 16, cidade ancestral: 5, pirâmide do deserto: 2 | mina abandonada: 136, câmaras de desafio: 27, portal em ruínas: 25, vila: 14, cidade ancestral: 5, pirâmide do deserto: 2 |
| 5 | mina abandonada: 149, câmaras de desafio: 27, portal em ruínas: 21, vila: 11, cidade ancestral: 5, naufrágio: 5 | mina abandonada: 149, câmaras de desafio: 27, portal em ruínas: 21, vila: 11, cidade ancestral: 5, naufrágio: 5 | mina abandonada: 150, câmaras de desafio: 27, portal em ruínas: 22, vila: 8, cidade ancestral: 5, naufrágio: 5 | mina abandonada: 149, câmaras de desafio: 27, portal em ruínas: 21, vila: 11, cidade ancestral: 5, naufrágio: 5 |
| 6 | mina abandonada: 141, câmaras de desafio: 30, ruína submersa: 26, portal em ruínas: 25, naufrágio: 22, tesouro enterrado: 8 | mina abandonada: 141, câmaras de desafio: 30, ruína submersa: 26, portal em ruínas: 25, naufrágio: 22, tesouro enterrado: 7 | mina abandonada: 141, câmaras de desafio: 30, ruína submersa: 26, portal em ruínas: 25, naufrágio: 22, tesouro enterrado: 8 | mina abandonada: 141, câmaras de desafio: 30, ruína submersa: 26, portal em ruínas: 25, naufrágio: 22, tesouro enterrado: 8 |

### Pré-geração

| Seed | a | a2 | a3 | a4 |
| --- | --- | --- | --- | --- |
| 1 | 22,8 chunks por segundo, 27 min, 394 MB | 22,4 chunks por segundo, 27 min, 392 MB | 20,4 chunks por segundo, 30 min, 395 MB | 26,3 chunks por segundo, 23 min, 393 MB |
| 2 | 17,8 chunks por segundo, 34 min, 455 MB | 19,1 chunks por segundo, 32 min, 462 MB | 20,6 chunks por segundo, 30 min, 459 MB | 21,4 chunks por segundo, 28 min, 466 MB |
| 3 | 15,8 chunks por segundo, 39 min, 400 MB | 16,5 chunks por segundo, 37 min, 387 MB | 15,1 chunks por segundo, 41 min, 439 MB | 17,9 chunks por segundo, 34 min, 424 MB |
| 4 | 21,0 chunks por segundo, 29 min, 375 MB | 22,6 chunks por segundo, 27 min, 372 MB | 22,4 chunks por segundo, 27 min, 372 MB | 26,0 chunks por segundo, 23 min, 377 MB |
| 5 | 25,4 chunks por segundo, 24 min, 381 MB | 20,3 chunks por segundo, 30 min, 379 MB | 20,1 chunks por segundo, 30 min, 379 MB | 22,1 chunks por segundo, 28 min, 380 MB |
| 6 | 19,7 chunks por segundo, 31 min, 407 MB | 19,4 chunks por segundo, 31 min, 405 MB | 22,6 chunks por segundo, 27 min, 404 MB | 24,1 chunks por segundo, 25 min, 409 MB |

## Mapas

Cada linha é uma seed. As colunas seguem a ordem: a, a2, a3, a4.

![mosaico](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/regua/mosaico.jpg)

Mapa inteiro, imagem da análise e relatório de cada mundo:

| Seed | a | a2 | a3 | a4 |
| --- | --- | --- | --- | --- |
| 1 | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-1/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-1/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-1/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-1.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-1/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-1/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-1/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-1.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-1/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-1/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-1/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-1.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-1/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-1/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-1/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-1.md) |
| 2 | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-2/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-2/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-2/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-2.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-2/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-2/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-2/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-2.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-2/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-2/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-2/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-2.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-2/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-2/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-2/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-2.md) |
| 3 | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-3/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-3/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-3/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-3.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-3/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-3/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-3/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-3.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-3/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-3/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-3/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-3.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-3/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-3/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-3/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-3.md) |
| 4 | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-4/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-4/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-4/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-4.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-4/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-4/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-4/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-4.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-4/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-4/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-4/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-4.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-4/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-4/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-4/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-4.md) |
| 5 | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-5/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-5/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-5/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-5.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-5/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-5/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-5/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-5.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-5/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-5/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-5/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-5.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-5/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-5/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-5/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-5.md) |
| 6 | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-6/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-6/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-6/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a.mundo-6.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-6/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-6/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-6/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a2.mundo-6.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-6/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-6/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-6/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a3.mundo-6.md) | [mapa](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-6/mapa.jpg), [análise](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-6/analise.jpg), [biomas](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-6/biomas.png), [relatório](54042e19aa0a7d8072c74c8a69e2c7dc9bd356a0/a4.mundo-6.md) |
