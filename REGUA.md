# Régua de mundo

- Rodada `f1af299`, fechada em 01/01/2027, 13:53, horário de Brasília
- Mundos medidos: 30 de 30
- Área medida em cada mundo: 3072 por 3072 blocos em volta do ponto de nascimento
- Nota do pedido: régua 5, segunda afinação dos rios. a é a fábrica, a4 rio largo com corte raso, a5 rio largo com corte de 64, a6 rio grande com corte de 80, a7 rio largo com corte de fábrica. De a4 em diante, sem continente pulado

## Packs comparados

- **a**: UltraTerraForged
- **a4**: UltraTerraForged com rio largo e sem continente pulado
- **a5**: UltraTerraForged com rio largo, vale largo e corte fundo
- **a6**: UltraTerraForged com rio grande, vale bem largo e corte no limite
- **a7**: UltraTerraForged com rio largo, vale largo e corte de fabrica

## Resumo

Cada célula diz em quantas seeds a meta foi atingida.

| Critério | Peso | Meta | a | a4 | a5 | a6 | a7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1. Rio longo | 25 | curso de água doce com 3.000 blocos em que a água nunca sobe | 1 de 6 | 0 de 6 | 1 de 6 | 1 de 6 | 1 de 6 |
| 2. Campo longo | 20 | reta de 1.500 blocos com 80% em campo plano | 4 de 6 | 5 de 6 | 4 de 6 | 4 de 6 | 4 de 6 |
| 4. Travessia | 15 | 3 em cada 4 caminhadas de 2.000 blocos sem paredão a cada minuto nem água larga | 1 de 6 | 1 de 6 | 1 de 6 | 1 de 6 | 1 de 6 |
| **Pontos das metas automáticas** | 60 | | **20** | **19** | **20** | **20** | **20** |
| 6. Desempenho | 15 | piso a definir pelo dono. Mediana de chunks por segundo na pré-geração | 20,4 | 23,1 | 19,0 | 19,9 | 21,8 |
| 3. Relevo | 15 | nota do dono, olhando os mapas | a avaliar | a avaliar | a avaliar | a avaliar | a avaliar |
| 5. Prévia e horizonte fiéis | 10 | conferência dentro do jogo | a avaliar | a avaliar | a avaliar | a avaliar | a avaliar |

A medição automática cobre 60 dos 100 pontos. O desempenho é medido, mas só vira ponto quando houver piso. Relevo e fidelidade da prévia dependem de olhar o jogo.

O executor do GitHub é mais lento que um computador de jogo. O ritmo de pré-geração serve para comparar os packs entre si.

## Retrato de cada gerador

Mediana entre as seeds medidas.

| Medida | a | a4 | a5 | a6 | a7 |
| --- | --- | --- | --- | --- | --- |
| Maior rio: comprimento pelo leito | 2287 | 1467 | 2564 | 2810 | 2545 |
| Maior rio: largura | 16 | 23 | 29 | 30 | 29 |
| Maior rio: quanto desce da nascente à foz | 18 | 20 | 25 | 18 | 25 |
| Rios com mais de 1.000 blocos, por mundo | 2 | 1 | 2 | 2 | 2 |
| Mar, em % da área | 8,9 | 8,8 | 8,8 | 8,8 | 8,8 |
| Água doce, em % da área | 1,6 | 2,1 | 2,4 | 2,9 | 2,4 |
| Bioma de campo, em % da terra | 33,1 | 36,7 | 36,6 | 36,5 | 36,6 |
| Terra plana, em % da terra | 54,8 | 54,4 | 53,9 | 53,8 | 54,0 |
| Ponto mais alto | 200 | 200 | 200 | 200 | 200 |
| Paredões a cada 1.000 blocos de caminhada | 2,5 | 2,4 | 2,5 | 2,5 | 2,5 |
| Caminhadas que dão em água larga, em % | 18 | 18 | 18 | 17 | 18 |
| Vilas por mundo | 7 | 9 | 9 | 9 | 9 |
| Mundos com mais da metade da área em mar | 1 de 6 | 0 de 6 | 0 de 6 | 0 de 6 | 0 de 6 |

## Conferências que reprovam

| Conferência | a | a4 | a5 | a6 | a7 |
| --- | --- | --- | --- | --- | --- |
| Mundos que o servidor criou e pré-gerou | 6 de 6 | 6 de 6 | 6 de 6 | 6 de 6 | 6 de 6 |
| Erros no log do servidor, soma | 0 | 0 | 0 | 0 | 0 |
| Vilas por mundo, mediana | 7 | 9 | 9 | 9 | 9 |
| Construções de vila conferidas, soma | 616 | 690 | 690 | 696 | 690 |
| Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta) | 1% | 1% | 1% | 1% | 1% |
| Construções sobre água | 0% | 0% | 0% | 0% | 0% |

O pack base é o controle: mostra quanto disso já acontece no jogo original.

## Medidas por seed

Em negrito, a meta atingida.

### Maior curso de água doce

Comprimento seguindo o leito, da nascente à foz, em blocos. "Ou mais" quando o rio sai da área medida. "Desce" é a diferença de altura entre as pontas: zero quer dizer rio parado no nível do mar.

| Seed | a | a4 | a5 | a6 | a7 |
| --- | --- | --- | --- | --- | --- |
| 1 | **3438 ou mais, largura 10, desce 18** | 2243 ou mais, largura 23, desce 18 | **6177, largura 19, desce 5** | **6089, largura 24, desce 3** | **6179, largura 19, desce 5** |
| 2 | 1811, largura 15, desce 16 | 1582, largura 27, desce 28 | 2072, largura 29, desce 25 | 2592, largura 39, desce 25 | 2072, largura 29, desce 25 |
| 3 | 67, largura 80, desce 0 | 2026 ou mais, largura 35, desce 0 | 2786 ou mais, largura 31, desce 25 | 2785 ou mais, largura 37, desce 31 | 2786 ou mais, largura 31, desce 25 |
| 4 | 2286, largura 14, desce 18 | 784, largura 11, desce 21 | 2341, largura 29, desce 15 | 2789 ou mais, largura 27, desce 12 | 2276, largura 29, desce 15 |
| 5 | 2320 ou mais, largura 16, desce 49 | 1328, largura 23, desce 55 | 2304 ou mais, largura 32, desce 52 | 2832, largura 34, desce 10 | 2304 ou mais, largura 32, desce 52 |
| 6 | 2288, largura 23, desce 49 | 1352, largura 8, desce 12 | 2980, largura 8, desce 51 | 2968, largura 10, desce 57 | 2980, largura 8, desce 51 |

### Melhor reta de campo

Parte das amostras em campo plano, na melhor reta de 1.500 blocos.

| Seed | a | a4 | a5 | a6 | a7 |
| --- | --- | --- | --- | --- | --- |
| 1 | **100%, campo em 57,9% da terra** | **100%, campo em 58,0% da terra** | **97%, campo em 58,1% da terra** | **97%, campo em 58,2% da terra** | **97%, campo em 58,1% da terra** |
| 2 | 74%, campo em 10,7% da terra | 74%, campo em 10,8% da terra | 74%, campo em 10,8% da terra | 74%, campo em 10,8% da terra | 74%, campo em 10,8% da terra |
| 3 | 3%, campo em 20,9% da terra | **81%, campo em 28,1% da terra** | **81%, campo em 28,0% da terra** | **84%, campo em 27,8% da terra** | **81%, campo em 28,0% da terra** |
| 4 | **84%, campo em 45,4% da terra** | **81%, campo em 45,3% da terra** | **81%, campo em 45,2% da terra** | **81%, campo em 45,2% da terra** | **81%, campo em 45,2% da terra** |
| 5 | **97%, campo em 48,5% da terra** | **100%, campo em 48,4% da terra** | **94%, campo em 48,4% da terra** | **94%, campo em 48,4% da terra** | **94%, campo em 48,4% da terra** |
| 6 | **81%, campo em 17,9% da terra** | **81%, campo em 17,9% da terra** | 77%, campo em 17,9% da terra | 74%, campo em 17,9% da terra | 77%, campo em 17,9% da terra |

### Travessia a pé

| Seed | a | a4 | a5 | a6 | a7 |
| --- | --- | --- | --- | --- | --- |
| 1 | **83% passam, 2,5 paredões a cada 1.000, água larga em 1%** | **85% passam, 2,2 paredões a cada 1.000, água larga em 1%** | **82% passam, 2,5 paredões a cada 1.000, água larga em 1%** | **81% passam, 2,5 paredões a cada 1.000, água larga em 2%** | **83% passam, 2,5 paredões a cada 1.000, água larga em 1%** |
| 2 | 49% passam, 3,0 paredões a cada 1.000, água larga em 20% | 52% passam, 2,5 paredões a cada 1.000, água larga em 20% | 53% passam, 3,0 paredões a cada 1.000, água larga em 20% | 53% passam, 3,0 paredões a cada 1.000, água larga em 19% | 48% passam, 3,0 paredões a cada 1.000, água larga em 20% |
| 3 | 0% passam, 0,0 paredões a cada 1.000, água larga em 100% | 50% passam, 1,5 paredões a cada 1.000, água larga em 38% | 49% passam, 1,5 paredões a cada 1.000, água larga em 40% | 48% passam, 1,5 paredões a cada 1.000, água larga em 41% | 49% passam, 1,5 paredões a cada 1.000, água larga em 40% |
| 4 | 66% passam, 2,5 paredões a cada 1.000, água larga em 15% | 66% passam, 2,5 paredões a cada 1.000, água larga em 16% | 64% passam, 2,5 paredões a cada 1.000, água larga em 17% | 66% passam, 2,5 paredões a cada 1.000, água larga em 15% | 64% passam, 2,5 paredões a cada 1.000, água larga em 17% |
| 5 | 61% passam, 2,5 paredões a cada 1.000, água larga em 7% | 62% passam, 2,8 paredões a cada 1.000, água larga em 7% | 59% passam, 2,5 paredões a cada 1.000, água larga em 10% | 57% passam, 2,8 paredões a cada 1.000, água larga em 11% | 59% passam, 2,5 paredões a cada 1.000, água larga em 10% |
| 6 | 44% passam, 1,5 paredões a cada 1.000, água larga em 54% | 41% passam, 1,5 paredões a cada 1.000, água larga em 57% | 42% passam, 1,5 paredões a cada 1.000, água larga em 56% | 40% passam, 1,5 paredões a cada 1.000, água larga em 58% | 42% passam, 1,5 paredões a cada 1.000, água larga em 56% |

### Água e relevo

| Seed | a | a4 | a5 | a6 | a7 |
| --- | --- | --- | --- | --- | --- |
| 1 | mar 0,0%, água doce 1,1%, plano 51,5%, altura até 231 | mar 0,0%, água doce 1,9%, plano 51,5%, altura até 231 | mar 0,0%, água doce 2,3%, plano 50,8%, altura até 231 | mar 0,0%, água doce 2,9%, plano 50,5%, altura até 231 | mar 0,0%, água doce 2,2%, plano 50,9%, altura até 231 |
| 2 | mar 11,7%, água doce 1,5%, plano 52,2%, altura até 219 | mar 11,6%, água doce 1,9%, plano 52,2%, altura até 219 | mar 11,6%, água doce 2,2%, plano 51,8%, altura até 219 | mar 11,5%, água doce 2,6%, plano 51,8%, altura até 219 | mar 11,6%, água doce 2,2%, plano 51,9%, altura até 219 |
| 3 | mar 99,2%, água doce 0,0%, plano 54,2%, altura até 75 | mar 32,5%, água doce 1,7%, plano 53,6%, altura até 198 | mar 32,6%, água doce 2,0%, plano 53,3%, altura até 198 | mar 32,5%, água doce 2,5%, plano 53,1%, altura até 198 | mar 32,6%, água doce 2,0%, plano 53,4%, altura até 198 |
| 4 | mar 0,0%, água doce 2,4%, plano 55,4%, altura até 183 | mar 0,0%, água doce 2,7%, plano 55,1%, altura até 183 | mar 0,0%, água doce 3,0%, plano 54,5%, altura até 183 | mar 0,0%, água doce 3,4%, plano 54,5%, altura até 183 | mar 0,0%, água doce 3,0%, plano 54,5%, altura até 183 |
| 5 | mar 6,1%, água doce 1,9%, plano 58,3%, altura até 202 | mar 6,1%, água doce 2,8%, plano 58,1%, altura até 202 | mar 6,1%, água doce 3,2%, plano 57,6%, altura até 202 | mar 6,1%, água doce 4,0%, plano 57,3%, altura até 202 | mar 6,1%, água doce 3,2%, plano 57,7%, altura até 202 |
| 6 | mar 28,3%, água doce 1,6%, plano 61,0%, altura até 198 | mar 28,3%, água doce 2,2%, plano 60,4%, altura até 198 | mar 28,3%, água doce 2,5%, plano 59,9%, altura até 198 | mar 28,4%, água doce 3,0%, plano 59,5%, altura até 198 | mar 28,3%, água doce 2,5%, plano 59,9%, altura até 198 |

### Estruturas na área

| Seed | a | a4 | a5 | a6 | a7 |
| --- | --- | --- | --- | --- | --- |
| 1 | mina abandonada: 148, câmaras de desafio: 28, portal em ruínas: 20, vila: 18, cidade ancestral: 8, pirâmide do deserto: 8 | mina abandonada: 148, câmaras de desafio: 28, portal em ruínas: 20, vila: 18, cidade ancestral: 8, pirâmide do deserto: 8 | mina abandonada: 148, câmaras de desafio: 28, portal em ruínas: 20, vila: 18, cidade ancestral: 8, pirâmide do deserto: 8 | mina abandonada: 148, câmaras de desafio: 28, portal em ruínas: 20, vila: 18, cidade ancestral: 8, pirâmide do deserto: 8 | mina abandonada: 148, câmaras de desafio: 28, portal em ruínas: 20, vila: 18, cidade ancestral: 8, pirâmide do deserto: 8 |
| 2 | mina abandonada: 128, câmaras de desafio: 32, portal em ruínas: 24, templo da selva: 15, cidade ancestral: 11, ruína submersa: 11 | mina abandonada: 128, câmaras de desafio: 32, portal em ruínas: 24, templo da selva: 15, cidade ancestral: 11, ruína submersa: 11 | mina abandonada: 128, câmaras de desafio: 32, portal em ruínas: 24, templo da selva: 15, cidade ancestral: 11, ruína submersa: 11 | mina abandonada: 128, câmaras de desafio: 32, portal em ruínas: 24, templo da selva: 15, cidade ancestral: 11, ruína submersa: 11 | mina abandonada: 128, câmaras de desafio: 32, portal em ruínas: 24, templo da selva: 15, cidade ancestral: 11, ruína submersa: 11 |
| 3 | mina abandonada: 118, câmaras de desafio: 31, portal em ruínas: 24, ruína submersa: 23, naufrágio: 20, monumento oceânico: 13 | mina abandonada: 107, câmaras de desafio: 28, portal em ruínas: 24, ruína submersa: 24, naufrágio: 18, cidade ancestral: 7 | mina abandonada: 107, câmaras de desafio: 28, portal em ruínas: 24, ruína submersa: 24, naufrágio: 18, cidade ancestral: 7 | mina abandonada: 107, câmaras de desafio: 28, portal em ruínas: 24, ruína submersa: 23, naufrágio: 18, cidade ancestral: 7 | mina abandonada: 107, câmaras de desafio: 28, portal em ruínas: 24, ruína submersa: 22, naufrágio: 18, cidade ancestral: 7 |
| 4 | mina abandonada: 136, câmaras de desafio: 27, portal em ruínas: 25, vila: 14, cidade ancestral: 5, pirâmide do deserto: 2 | mina abandonada: 136, câmaras de desafio: 27, portal em ruínas: 25, vila: 14, cidade ancestral: 5, pirâmide do deserto: 2 | mina abandonada: 136, câmaras de desafio: 27, portal em ruínas: 25, vila: 14, cidade ancestral: 5, pirâmide do deserto: 2 | mina abandonada: 136, câmaras de desafio: 27, portal em ruínas: 25, vila: 14, cidade ancestral: 5, pirâmide do deserto: 2 | mina abandonada: 136, câmaras de desafio: 27, portal em ruínas: 25, vila: 14, cidade ancestral: 5, pirâmide do deserto: 2 |
| 5 | mina abandonada: 149, câmaras de desafio: 27, portal em ruínas: 21, vila: 11, cidade ancestral: 5, naufrágio: 5 | mina abandonada: 149, câmaras de desafio: 27, portal em ruínas: 21, vila: 11, cidade ancestral: 5, naufrágio: 5 | mina abandonada: 150, câmaras de desafio: 27, portal em ruínas: 21, vila: 11, cidade ancestral: 5, naufrágio: 5 | mina abandonada: 150, câmaras de desafio: 27, portal em ruínas: 21, vila: 11, cidade ancestral: 5, naufrágio: 5 | mina abandonada: 150, câmaras de desafio: 27, portal em ruínas: 21, vila: 11, cidade ancestral: 5, naufrágio: 5 |
| 6 | mina abandonada: 141, câmaras de desafio: 30, ruína submersa: 26, portal em ruínas: 25, naufrágio: 22, tesouro enterrado: 8 | mina abandonada: 141, câmaras de desafio: 30, ruína submersa: 26, portal em ruínas: 25, naufrágio: 22, tesouro enterrado: 8 | mina abandonada: 141, câmaras de desafio: 30, ruína submersa: 26, portal em ruínas: 25, naufrágio: 22, tesouro enterrado: 8 | mina abandonada: 141, câmaras de desafio: 30, ruína submersa: 26, portal em ruínas: 25, naufrágio: 22, tesouro enterrado: 8 | mina abandonada: 141, câmaras de desafio: 30, ruína submersa: 26, portal em ruínas: 25, naufrágio: 22, tesouro enterrado: 7 |

### Pré-geração

| Seed | a | a4 | a5 | a6 | a7 |
| --- | --- | --- | --- | --- | --- |
| 1 | 22,8 chunks por segundo, 27 min, 394 MB | 26,3 chunks por segundo, 23 min, 393 MB | 18,1 chunks por segundo, 34 min, 393 MB | 23,3 chunks por segundo, 26 min, 391 MB | 23,8 chunks por segundo, 26 min, 392 MB |
| 2 | 17,8 chunks por segundo, 34 min, 455 MB | 21,4 chunks por segundo, 28 min, 466 MB | 18,6 chunks por segundo, 33 min, 456 MB | 19,9 chunks por segundo, 31 min, 463 MB | 21,4 chunks por segundo, 28 min, 462 MB |
| 3 | 15,8 chunks por segundo, 39 min, 400 MB | 17,9 chunks por segundo, 34 min, 424 MB | 17,7 chunks por segundo, 34 min, 404 MB | 19,0 chunks por segundo, 32 min, 404 MB | 17,9 chunks por segundo, 34 min, 407 MB |
| 4 | 21,0 chunks por segundo, 29 min, 375 MB | 26,0 chunks por segundo, 23 min, 377 MB | 19,3 chunks por segundo, 32 min, 374 MB | 19,3 chunks por segundo, 32 min, 369 MB | 24,7 chunks por segundo, 25 min, 374 MB |
| 5 | 25,4 chunks por segundo, 24 min, 381 MB | 22,1 chunks por segundo, 28 min, 380 MB | 20,9 chunks por segundo, 29 min, 378 MB | 19,8 chunks por segundo, 31 min, 380 MB | 19,9 chunks por segundo, 31 min, 377 MB |
| 6 | 19,7 chunks por segundo, 31 min, 407 MB | 24,1 chunks por segundo, 25 min, 409 MB | 20,7 chunks por segundo, 29 min, 410 MB | 21,4 chunks por segundo, 28 min, 399 MB | 22,2 chunks por segundo, 27 min, 407 MB |

## Mapas

Cada linha é uma seed. As colunas seguem a ordem: a, a4, a5, a6, a7.

![mosaico](f1af299a38768ee0e20f5132282fe7f7af25a703/regua/mosaico.jpg)

Mapa inteiro, imagem da análise e relatório de cada mundo:

| Seed | a | a4 | a5 | a6 | a7 |
| --- | --- | --- | --- | --- | --- |
| 1 | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-1/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-1/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-1/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-1.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-1/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-1/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-1/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-1.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-1/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-1/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-1/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-1.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-1/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-1/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-1/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-1.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-1/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-1/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-1/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-1.md) |
| 2 | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-2/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-2/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-2/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-2.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-2/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-2/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-2/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-2.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-2/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-2/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-2/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-2.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-2/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-2/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-2/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-2.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-2/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-2/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-2/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-2.md) |
| 3 | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-3/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-3/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-3/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-3.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-3/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-3/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-3/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-3.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-3/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-3/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-3/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-3.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-3/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-3/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-3/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-3.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-3/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-3/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-3/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-3.md) |
| 4 | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-4/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-4/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-4/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-4.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-4/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-4/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-4/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-4.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-4/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-4/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-4/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-4.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-4/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-4/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-4/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-4.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-4/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-4/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-4/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-4.md) |
| 5 | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-5/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-5/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-5/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-5.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-5/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-5/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-5/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-5.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-5/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-5/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-5/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-5.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-5/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-5/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-5/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-5.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-5/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-5/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-5/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-5.md) |
| 6 | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-6/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-6/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-6/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a.mundo-6.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-6/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-6/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-6/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a4.mundo-6.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-6/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-6/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-6/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a5.mundo-6.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-6/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-6/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-6/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a6.mundo-6.md) | [mapa](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-6/mapa.jpg), [análise](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-6/analise.jpg), [biomas](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-6/biomas.png), [relatório](f1af299a38768ee0e20f5132282fe7f7af25a703/a7.mundo-6.md) |
