# Régua de mundo

- Rodada `dc2bbaa`, fechada em 01/01/2027, 14:39, horário de Brasília
- Mundos medidos: 10 de 10
- Área medida em cada mundo: 3072 por 3072 blocos em volta do ponto de nascimento
- Nota do pedido: régua 6, validação do preset do projeto (pack a) com dez seeds novas, que não entraram na afinação

## Packs comparados

- **a**: UltraTerraForged com o preset do projeto

## Resumo

Cada célula diz em quantas seeds a meta foi atingida.

| Critério | Peso | Meta | a |
| --- | --- | --- | --- |
| 1. Rio longo | 25 | curso de água doce com 3.000 blocos em que a água nunca sobe | 9 de 10 |
| 2. Campo longo | 20 | reta de 1.500 blocos com 80% em campo plano | 9 de 10 |
| 4. Travessia | 15 | 3 em cada 4 caminhadas de 2.000 blocos sem paredão a cada minuto nem água larga | 5 de 10 |
| **Pontos das metas automáticas** | 60 | | **48** |
| 6. Desempenho | 15 | piso a definir pelo dono. Mediana de chunks por segundo na pré-geração | 22,9 |
| 3. Relevo | 15 | nota do dono, olhando os mapas | a avaliar |
| 5. Prévia e horizonte fiéis | 10 | conferência dentro do jogo | a avaliar |

A medição automática cobre 60 dos 100 pontos. O desempenho é medido, mas só vira ponto quando houver piso. Relevo e fidelidade da prévia dependem de olhar o jogo.

O executor do GitHub é mais lento que um computador de jogo. O ritmo de pré-geração serve para comparar os packs entre si.

## Retrato de cada gerador

Mediana entre as seeds medidas.

| Medida | a |
| --- | --- |
| Maior rio: comprimento pelo leito | 4096 |
| Maior rio: largura | 38 |
| Maior rio: quanto desce da nascente à foz | 20 |
| Rios com mais de 1.000 blocos, por mundo | 2 |
| Mar, em % da área | 0,0 |
| Água doce, em % da área | 4,1 |
| Bioma de campo, em % da terra | 32,2 |
| Terra plana, em % da terra | 53,9 |
| Ponto mais alto | 214 |
| Paredões a cada 1.000 blocos de caminhada | 1,8 |
| Caminhadas que dão em água larga, em % | 8 |
| Vilas por mundo | 12 |
| Mundos com mais da metade da área em mar | 0 de 10 |

## Conferências que reprovam

| Conferência | a |
| --- | --- |
| Mundos que o servidor criou e pré-gerou | 10 de 10 |
| Erros no log do servidor, soma | 1 |
| Vilas por mundo, mediana | 12 |
| Construções de vila conferidas, soma | 1635 |
| Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta) | 1% |
| Construções sobre água | 0% |

O pack base é o controle: mostra quanto disso já acontece no jogo original.

## Medidas por seed

Em negrito, a meta atingida.

### Maior curso de água doce

Comprimento seguindo o leito, da nascente à foz, em blocos. "Ou mais" quando o rio sai da área medida. "Desce" é a diferença de altura entre as pontas: zero quer dizer rio parado no nível do mar.

| Seed | a |
| --- | --- |
| 11 | **3044 ou mais, largura 42, desce 18** |
| 12 | 1866 ou mais, largura 38, desce 42 |
| 13 | **4123 ou mais, largura 46, desce 19** |
| 14 | **4888 ou mais, largura 40, desce 21** |
| 15 | **3648 ou mais, largura 29, desce 3** |
| 16 | **4068 ou mais, largura 27, desce 6** |
| 17 | **3272 ou mais, largura 28, desce 45** |
| 18 | **4342, largura 39, desce 58** |
| 19 | **5142 ou mais, largura 27, desce 31** |
| 20 | **4844 ou mais, largura 42, desce 10** |

### Melhor reta de campo

Parte das amostras em campo plano, na melhor reta de 1.500 blocos.

| Seed | a |
| --- | --- |
| 11 | **84%, campo em 21,5% da terra** |
| 12 | **94%, campo em 30,6% da terra** |
| 13 | **90%, campo em 33,3% da terra** |
| 14 | **97%, campo em 40,1% da terra** |
| 15 | **81%, campo em 23,4% da terra** |
| 16 | 74%, campo em 19,3% da terra |
| 17 | **94%, campo em 31,2% da terra** |
| 18 | **100%, campo em 57,5% da terra** |
| 19 | **87%, campo em 37,3% da terra** |
| 20 | **84%, campo em 42,2% da terra** |

### Travessia a pé

| Seed | a |
| --- | --- |
| 11 | **75% passam, 2,0 paredões a cada 1.000, água larga em 2%** |
| 12 | 72% passam, 2,0 paredões a cada 1.000, água larga em 1% |
| 13 | **83% passam, 1,5 paredões a cada 1.000, água larga em 7%** |
| 14 | **90% passam, 1,0 paredões a cada 1.000, água larga em 10%** |
| 15 | 66% passam, 2,5 paredões a cada 1.000, água larga em 11% |
| 16 | **79% passam, 2,0 paredões a cada 1.000, água larga em 2%** |
| 17 | **85% passam, 1,5 paredões a cada 1.000, água larga em 7%** |
| 18 | 66% passam, 0,5 paredões a cada 1.000, água larga em 34% |
| 19 | 73% passam, 1,5 paredões a cada 1.000, água larga em 8% |
| 20 | 55% passam, 2,5 paredões a cada 1.000, água larga em 21% |

### Água e relevo

| Seed | a |
| --- | --- |
| 11 | mar 0,0%, água doce 3,1%, plano 51,7%, altura até 213 |
| 12 | mar 0,0%, água doce 2,1%, plano 50,3%, altura até 198 |
| 13 | mar 0,0%, água doce 4,5%, plano 56,5%, altura até 215 |
| 14 | mar 0,0%, água doce 5,4%, plano 56,1%, altura até 216 |
| 15 | mar 0,0%, água doce 4,2%, plano 58,5%, altura até 199 |
| 16 | mar 0,0%, água doce 3,5%, plano 54,0%, altura até 225 |
| 17 | mar 0,0%, água doce 3,9%, plano 47,5%, altura até 217 |
| 18 | mar 12,3%, água doce 6,5%, plano 53,7%, altura até 186 |
| 19 | mar 0,0%, água doce 3,2%, plano 58,4%, altura até 213 |
| 20 | mar 0,0%, água doce 7,3%, plano 49,7%, altura até 223 |

### Estruturas na área

| Seed | a |
| --- | --- |
| 11 | mina abandonada: 141, câmaras de desafio: 24, portal em ruínas: 21, cidade ancestral: 11, vila: 8, ruínas de trilha: 6 |
| 12 | mina abandonada: 134, portal em ruínas: 23, câmaras de desafio: 21, vila: 13, cidade ancestral: 12, pirâmide do deserto: 5 |
| 13 | mina abandonada: 134, câmaras de desafio: 27, portal em ruínas: 25, iglu: 17, vila: 10, ruínas de trilha: 8 |
| 14 | mina abandonada: 140, câmaras de desafio: 29, portal em ruínas: 19, vila: 15, cidade ancestral: 8, pirâmide do deserto: 8 |
| 15 | mina abandonada: 129, câmaras de desafio: 33, portal em ruínas: 22, vila: 11, pirâmide do deserto: 4, ruínas de trilha: 3 |
| 16 | mina abandonada: 148, câmaras de desafio: 26, portal em ruínas: 23, cidade ancestral: 12, ruínas de trilha: 8, vila: 4 |
| 17 | mina abandonada: 126, câmaras de desafio: 24, portal em ruínas: 19, cidade ancestral: 18, vila: 11, posto de saqueadores: 3 |
| 18 | mina abandonada: 136, câmaras de desafio: 29, portal em ruínas: 23, ruína submersa: 15, vila: 14, naufrágio: 7 |
| 19 | mina abandonada: 140, câmaras de desafio: 32, portal em ruínas: 23, iglu: 18, vila: 15, ruínas de trilha: 8 |
| 20 | mina abandonada: 142, câmaras de desafio: 25, portal em ruínas: 21, vila: 13, cidade ancestral: 11, ruínas de trilha: 5 |

### Pré-geração

| Seed | a |
| --- | --- |
| 11 | 24,1 chunks por segundo, 25 min, 393 MB |
| 12 | 18,2 chunks por segundo, 34 min, 390 MB |
| 13 | 23,2 chunks por segundo, 26 min, 407 MB |
| 14 | 22,5 chunks por segundo, 27 min, 387 MB |
| 15 | 20,8 chunks por segundo, 29 min, 371 MB |
| 16 | 25,9 chunks por segundo, 23 min, 396 MB |
| 17 | 26,1 chunks por segundo, 23 min, 416 MB |
| 18 | 19,6 chunks por segundo, 31 min, 388 MB |
| 19 | 20,5 chunks por segundo, 30 min, 383 MB |
| 20 | 24,7 chunks por segundo, 25 min, 396 MB |

## Mapas

Cada linha é uma seed. As colunas seguem a ordem: a.

![mosaico](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/regua/mosaico.jpg)

Mapa inteiro, imagem da análise e relatório de cada mundo:

| Seed | a |
| --- | --- |
| 11 | [mapa](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-11/mapa.jpg), [análise](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-11/analise.jpg), [biomas](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-11/biomas.png), [relatório](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-11.md) |
| 12 | [mapa](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-12/mapa.jpg), [análise](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-12/analise.jpg), [biomas](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-12/biomas.png), [relatório](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-12.md) |
| 13 | [mapa](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-13/mapa.jpg), [análise](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-13/analise.jpg), [biomas](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-13/biomas.png), [relatório](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-13.md) |
| 14 | [mapa](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-14/mapa.jpg), [análise](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-14/analise.jpg), [biomas](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-14/biomas.png), [relatório](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-14.md) |
| 15 | [mapa](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-15/mapa.jpg), [análise](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-15/analise.jpg), [biomas](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-15/biomas.png), [relatório](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-15.md) |
| 16 | [mapa](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-16/mapa.jpg), [análise](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-16/analise.jpg), [biomas](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-16/biomas.png), [relatório](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-16.md) |
| 17 | [mapa](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-17/mapa.jpg), [análise](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-17/analise.jpg), [biomas](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-17/biomas.png), [relatório](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-17.md) |
| 18 | [mapa](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-18/mapa.jpg), [análise](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-18/analise.jpg), [biomas](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-18/biomas.png), [relatório](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-18.md) |
| 19 | [mapa](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-19/mapa.jpg), [análise](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-19/analise.jpg), [biomas](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-19/biomas.png), [relatório](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-19.md) |
| 20 | [mapa](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-20/mapa.jpg), [análise](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-20/analise.jpg), [biomas](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-20/biomas.png), [relatório](dc2bbaa7bde511b62e62cc6f7f1582932b21629a/a.mundo-20.md) |
