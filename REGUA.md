# Régua de mundo

- Rodada `2954b0b`, fechada em 01/01/2027, 11:57, horário de Brasília
- Mundos medidos: 19 de 30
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
| 1. Rio longo | 25 | curso de água doce com 3.000 blocos em que a água nunca sobe | 1 de 7 | 3 de 7 | 2 de 5 |
| 2. Campo longo | 20 | reta de 1.500 blocos com 80% em campo plano | 0 de 7 | 5 de 7 | 1 de 5 |
| 4. Travessia | 15 | 3 em cada 4 caminhadas de 2.000 blocos sem paredão a cada minuto nem água larga | 0 de 7 | 2 de 7 | 0 de 5 |
| **Pontos das metas automáticas** | 60 | | **4** | **29** | **14** |
| 6. Desempenho | 15 | piso a definir pelo dono. Mediana de chunks por segundo na pré-geração | 13,0 | 21,4 | 12,2 |
| 3. Relevo | 15 | nota do dono, olhando os mapas | a avaliar | a avaliar | a avaliar |
| 5. Prévia e horizonte fiéis | 10 | conferência dentro do jogo | a avaliar | a avaliar | a avaliar |

A medição automática cobre 60 dos 100 pontos. O desempenho é medido, mas só vira ponto quando houver piso. Relevo e fidelidade da prévia dependem de olhar o jogo.

O executor do GitHub é mais lento que um computador de jogo. O ritmo de pré-geração serve para comparar os packs entre si.

## Retrato de cada gerador

Mediana entre as seeds medidas.

| Medida | base | a | b |
| --- | --- | --- | --- |
| Maior rio: comprimento pelo leito | 2192 | 2369 | 1858 |
| Maior rio: largura | 31 | 15 | 23 |
| Maior rio: quanto desce da nascente à foz | 0 | 16 | 136 |
| Rios com mais de 1.000 blocos, por mundo | 6 | 1 | 3 |
| Mar, em % da área | 17,2 | 11,7 | 57,0 |
| Água doce, em % da área | 11,1 | 1,5 | 3,9 |
| Bioma de campo, em % da terra | 22,3 | 31,4 | 34,7 |
| Terra plana, em % da terra | 52,7 | 52,2 | 57,6 |
| Ponto mais alto | 197 | 211 | 298 |
| Paredões a cada 1.000 blocos de caminhada | 2,5 | 2,5 | 1,0 |
| Caminhadas que dão em água larga, em % | 56 | 20 | 91 |
| Vilas por mundo | 7 | 10 | 3 |
| Mundos com mais da metade da área em mar | 0 de 7 | 1 de 7 | 4 de 5 |

## Conferências que reprovam

| Conferência | base | a | b |
| --- | --- | --- | --- |
| Mundos que o servidor criou e pré-gerou | 7 de 10 | 7 de 10 | 5 de 10 |
| Erros no log do servidor, soma | 0 | 0 | 0 |
| Vilas por mundo, mediana | 7 | 10 | 3 |
| Construções de vila conferidas, soma | 833 | 814 | 294 |
| Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta) | 1% | 1% | 1% |
| Construções sobre água | 0% | 0% | 0% |

O pack base é o controle: mostra quanto disso já acontece no jogo original.

## Medidas por seed

Em negrito, a meta atingida.

### Maior curso de água doce

Comprimento seguindo o leito, da nascente à foz, em blocos. "Ou mais" quando o rio sai da área medida. "Desce" é a diferença de altura entre as pontas: zero quer dizer rio parado no nível do mar.

| Seed | base | a | b |
| --- | --- | --- | --- |
| 1 | sem dado | **3438 ou mais, largura 10, desce 18** | sem dado |
| 2 | 2103 ou mais, largura 31, desce 0 | 1811, largura 15, desce 16 | 1701, largura 24, desce 66 |
| 3 | 2445 ou mais, largura 34, desce 0 | 67, largura 80, desce 0 | sem dado |
| 4 | 2569, largura 29, desce 0 | sem dado | sem dado |
| 5 | 2192, largura 33, desce 0 | sem dado | 699, largura 7, desce 41 |
| 6 | 1513, largura 46, desce 0 | sem dado | sem dado |
| 7 | sem dado | 2369 ou mais, largura 12, desce 40 | sem dado |
| 8 | sem dado | **5236 ou mais, largura 24, desce 40** | **4206 ou mais, largura 22, desce 163** |
| 9 | **3247 ou mais, largura 30, desce 0** | 1756 ou mais, largura 16, desce 3 | **3145, largura 29, desce 139** |
| 10 | 1121, largura 29, desce 0 | **3673 ou mais, largura 13, desce 3** | 1858 ou mais, largura 23, desce 136 |

### Melhor reta de campo

Parte das amostras em campo plano, na melhor reta de 1.500 blocos.

| Seed | base | a | b |
| --- | --- | --- | --- |
| 1 | sem dado | **100%, campo em 57,9% da terra** | sem dado |
| 2 | 52%, campo em 14,0% da terra | 74%, campo em 10,7% da terra | 74%, campo em 21,9% da terra |
| 3 | 71%, campo em 18,6% da terra | 3%, campo em 20,9% da terra | sem dado |
| 4 | 58%, campo em 21,9% da terra | sem dado | sem dado |
| 5 | 65%, campo em 32,3% da terra | sem dado | 61%, campo em 44,8% da terra |
| 6 | 55%, campo em 22,3% da terra | sem dado | sem dado |
| 7 | sem dado | **97%, campo em 46,7% da terra** | sem dado |
| 8 | sem dado | **87%, campo em 23,9% da terra** | **81%, campo em 43,8% da terra** |
| 9 | 61%, campo em 39,1% da terra | **87%, campo em 36,2% da terra** | 71%, campo em 34,7% da terra |
| 10 | 68%, campo em 36,3% da terra | **84%, campo em 31,4% da terra** | 65%, campo em 26,5% da terra |

### Travessia a pé

| Seed | base | a | b |
| --- | --- | --- | --- |
| 1 | sem dado | **83% passam, 2,5 paredões a cada 1.000, água larga em 1%** | sem dado |
| 2 | 27% passam, 2,8 paredões a cada 1.000, água larga em 56% | 49% passam, 3,0 paredões a cada 1.000, água larga em 20% | 9% passam, 0,2 paredões a cada 1.000, água larga em 91% |
| 3 | 32% passam, 4,0 paredões a cada 1.000, água larga em 32% | 0% passam, 0,0 paredões a cada 1.000, água larga em 100% | sem dado |
| 4 | 38% passam, 2,0 paredões a cada 1.000, água larga em 55% | sem dado | sem dado |
| 5 | 38% passam, 3,0 paredões a cada 1.000, água larga em 44% | sem dado | 0% passam, 1,5 paredões a cada 1.000, água larga em 100% |
| 6 | 10% passam, 2,0 paredões a cada 1.000, água larga em 89% | sem dado | sem dado |
| 7 | sem dado | **76% passam, 1,5 paredões a cada 1.000, água larga em 22%** | sem dado |
| 8 | sem dado | 25% passam, 2,5 paredões a cada 1.000, água larga em 62% | 18% passam, 0,5 paredões a cada 1.000, água larga em 82% |
| 9 | 5% passam, 2,5 paredões a cada 1.000, água larga em 90% | 30% passam, 5,0 paredões a cada 1.000, água larga em 4% | 54% passam, 1,0 paredões a cada 1.000, água larga em 42% |
| 10 | 0% passam, 1,5 paredões a cada 1.000, água larga em 100% | 25% passam, 5,2 paredões a cada 1.000, água larga em 7% | 8% passam, 2,0 paredões a cada 1.000, água larga em 91% |

### Água e relevo

| Seed | base | a | b |
| --- | --- | --- | --- |
| 1 | sem dado | mar 0,0%, água doce 1,1%, plano 51,5%, altura até 231 | sem dado |
| 2 | mar 14,5%, água doce 16,1%, plano 57,0%, altura até 145 | mar 11,7%, água doce 1,5%, plano 52,2%, altura até 219 | mar 58,4%, água doce 5,2%, plano 76,2%, altura até 193 |
| 3 | mar 5,0%, água doce 14,2%, plano 48,2%, altura até 197 | mar 99,2%, água doce 0,0%, plano 54,2%, altura até 75 | sem dado |
| 4 | mar 10,2%, água doce 13,4%, plano 58,1%, altura até 197 | sem dado | sem dado |
| 5 | mar 17,2%, água doce 11,1%, plano 50,0%, altura até 203 | sem dado | mar 81,6%, água doce 0,5%, plano 57,6%, altura até 207 |
| 6 | mar 34,1%, água doce 10,6%, plano 52,7%, altura até 184 | sem dado | sem dado |
| 7 | sem dado | mar 14,7%, água doce 1,5%, plano 44,1%, altura até 211 | sem dado |
| 8 | sem dado | mar 27,4%, água doce 2,9%, plano 54,9%, altura até 196 | mar 57,0%, água doce 2,7%, plano 60,9%, altura até 302 |
| 9 | mar 42,4%, água doce 7,0%, plano 48,9%, altura até 209 | mar 3,1%, água doce 1,0%, plano 49,7%, altura até 207 | mar 16,7%, água doce 12,7%, plano 50,4%, altura até 302 |
| 10 | mar 46,8%, água doce 8,1%, plano 57,6%, altura até 176 | mar 0,0%, água doce 1,9%, plano 57,6%, altura até 218 | mar 54,4%, água doce 3,9%, plano 49,6%, altura até 298 |

### Estruturas na área

| Seed | base | a | b |
| --- | --- | --- | --- |
| 1 | sem dado | mina abandonada: 148, câmaras de desafio: 28, portal em ruínas: 20, vila: 18, cidade ancestral: 8, pirâmide do deserto: 8 | sem dado |
| 2 | mina abandonada: 150, câmaras de desafio: 30, portal em ruínas: 21, ruína submersa: 14, naufrágio: 11, cabana do pântano: 8 | mina abandonada: 128, câmaras de desafio: 32, portal em ruínas: 24, templo da selva: 15, cidade ancestral: 11, ruína submersa: 11 | mina abandonada: 150, ruína submersa: 53, naufrágio: 41, câmaras de desafio: 30, portal em ruínas: 20, tesouro enterrado: 12 |
| 3 | mina abandonada: 110, câmaras de desafio: 26, portal em ruínas: 23, vila: 9, cidade ancestral: 7, pirâmide do deserto: 3 | mina abandonada: 118, câmaras de desafio: 31, portal em ruínas: 24, ruína submersa: 23, naufrágio: 20, monumento oceânico: 13 | sem dado |
| 4 | mina abandonada: 122, câmaras de desafio: 28, portal em ruínas: 21, tesouro enterrado: 8, naufrágio: 7, ruína submersa: 7 | sem dado | sem dado |
| 5 | mina abandonada: 146, câmaras de desafio: 31, portal em ruínas: 23, ruína submersa: 12, naufrágio: 10, vila: 7 | sem dado | mina abandonada: 152, ruína submersa: 74, naufrágio: 49, câmaras de desafio: 32, portal em ruínas: 23, monumento oceânico: 13 |
| 6 | mina abandonada: 161, ruína submersa: 33, câmaras de desafio: 31, naufrágio: 23, portal em ruínas: 21, vila: 9 | sem dado | sem dado |
| 7 | sem dado | mina abandonada: 138, câmaras de desafio: 24, portal em ruínas: 23, ruína submersa: 16, cidade ancestral: 14, naufrágio: 12 | sem dado |
| 8 | sem dado | mina abandonada: 134, câmaras de desafio: 32, ruína submersa: 24, portal em ruínas: 21, tesouro enterrado: 20, naufrágio: 16 | mina abandonada: 137, ruína submersa: 51, naufrágio: 37, câmaras de desafio: 30, portal em ruínas: 24, monumento oceânico: 8 |
| 9 | mina abandonada: 147, ruína submersa: 38, câmaras de desafio: 32, naufrágio: 31, portal em ruínas: 22, vila: 15 | mina abandonada: 149, câmaras de desafio: 25, portal em ruínas: 25, vila: 15, cidade ancestral: 10, iglu: 10 | mina abandonada: 103, câmaras de desafio: 23, cidade ancestral: 16, ruína submersa: 16, portal em ruínas: 12, naufrágio: 9 |
| 10 | mina abandonada: 137, ruína submersa: 37, câmaras de desafio: 32, naufrágio: 26, portal em ruínas: 23, tesouro enterrado: 9 | mina abandonada: 141, câmaras de desafio: 29, portal em ruínas: 23, vila: 16, pirâmide do deserto: 6, posto de saqueadores: 5 | mina abandonada: 120, ruína submersa: 54, naufrágio: 37, câmaras de desafio: 28, portal em ruínas: 17, monumento oceânico: 11 |

### Pré-geração

| Seed | base | a | b |
| --- | --- | --- | --- |
| 1 | sem dado | 22,8 chunks por segundo, 27 min, 394 MB | sem dado |
| 2 | 11,7 chunks por segundo, 52 min, 405 MB | 17,8 chunks por segundo, 34 min, 455 MB | 12,0 chunks por segundo, 51 min, 413 MB |
| 3 | 14,5 chunks por segundo, 42 min, 387 MB | 15,8 chunks por segundo, 39 min, 400 MB | sem dado |
| 4 | 13,0 chunks por segundo, 47 min, 400 MB | sem dado | sem dado |
| 5 | 18,3 chunks por segundo, 33 min, 430 MB | sem dado | 9,8 chunks por segundo, 63 min, 405 MB |
| 6 | 13,3 chunks por segundo, 46 min, 390 MB | sem dado | sem dado |
| 7 | sem dado | 22,2 chunks por segundo, 27 min, 392 MB | sem dado |
| 8 | sem dado | 22,6 chunks por segundo, 27 min, 400 MB | 12,2 chunks por segundo, 50 min, 397 MB |
| 9 | 12,5 chunks por segundo, 49 min, 381 MB | 18,7 chunks por segundo, 33 min, 381 MB | 13,4 chunks por segundo, 46 min, 460 MB |
| 10 | 12,8 chunks por segundo, 48 min, 380 MB | 21,4 chunks por segundo, 28 min, 381 MB | 14,7 chunks por segundo, 42 min, 436 MB |

## Mapas

Cada linha é uma seed. As colunas seguem a ordem: base, a, b.

![mosaico](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/regua/mosaico.jpg)

Mapa inteiro, imagem da análise e relatório de cada mundo:

| Seed | base | a | b |
| --- | --- | --- | --- |
| 1 | sem dado | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-1/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-1/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-1/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-1.md) | sem dado |
| 2 | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-2/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-2/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-2/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-2.md) | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-2/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-2/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-2/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-2.md) | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-2/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-2/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-2/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-2.md) |
| 3 | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-3/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-3/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-3/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-3.md) | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-3/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-3/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-3/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-3.md) | sem dado |
| 4 | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-4/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-4/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-4/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-4.md) | sem dado | sem dado |
| 5 | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-5/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-5/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-5/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-5.md) | sem dado | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-5/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-5/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-5/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-5.md) |
| 6 | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-6/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-6/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-6/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-6.md) | sem dado | sem dado |
| 7 | sem dado | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-7/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-7/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-7/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-7.md) | sem dado |
| 8 | sem dado | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-8/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-8/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-8/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-8.md) | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-8/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-8/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-8/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-8.md) |
| 9 | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-9/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-9/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-9/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-9.md) | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-9/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-9/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-9/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-9.md) | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-9/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-9/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-9/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-9.md) |
| 10 | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-10/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-10/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-10/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/base.mundo-10.md) | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-10/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-10/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-10/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/a.mundo-10.md) | [mapa](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-10/mapa.jpg), [análise](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-10/analise.jpg), [biomas](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-10/biomas.png), [relatório](2954b0baee3c2f806ec6f97de3a0037bd10e0f02/b.mundo-10.md) |
