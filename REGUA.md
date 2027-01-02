# Régua de mundo

- Rodada `3b1edd4`, fechada em 01/01/2027, 21:04, horário de Brasília
- Mundos medidos: 6 de 6
- Área medida em cada mundo: 3072 por 3072 blocos em volta do ponto de nascimento
- Nota do pedido: régua 9, três seeds. Pack a contra o pack g (pack a com o Geophilic, vegetação dos biomas refeita)

## Packs comparados

- **a**: UltraTerraForged com o preset do projeto
- **g**: Experiência da vegetação refeita: pack a com o Geophilic. Não é para jogar ainda.

## Resumo

Cada célula diz em quantas seeds a meta foi atingida.

| Critério | Peso | Meta | a | g |
| --- | --- | --- | --- | --- |
| 1. Rio longo | 25 | curso de água doce com 3.000 blocos em que a água nunca sobe | 2 de 3 | 2 de 3 |
| 2. Campo longo | 20 | reta de 1.500 blocos com 80% em campo plano | 3 de 3 | 3 de 3 |
| 4. Travessia | 15 | 3 em cada 4 caminhadas de 2.000 blocos sem paredão a cada minuto nem água larga | 2 de 3 | 2 de 3 |
| **Pontos das metas automáticas** | 60 | | **47** | **47** |
| 6. Desempenho | 15 | piso a definir pelo dono. Mediana de chunks por segundo na pré-geração | 16,7 | 15,2 |
| 3. Relevo | 15 | nota do dono, olhando os mapas | a avaliar | a avaliar |
| 5. Prévia e horizonte fiéis | 10 | conferência dentro do jogo | a avaliar | a avaliar |

A medição automática cobre 60 dos 100 pontos. O desempenho é medido, mas só vira ponto quando houver piso. Relevo e fidelidade da prévia dependem de olhar o jogo.

O executor do GitHub é mais lento que um computador de jogo. O ritmo de pré-geração serve para comparar os packs entre si.

## Retrato de cada gerador

Mediana entre as seeds medidas.

| Medida | a | g |
| --- | --- | --- |
| Maior rio: comprimento pelo leito | 3046 | 3046 |
| Maior rio: largura | 42 | 42 |
| Maior rio: quanto desce da nascente à foz | 19 | 19 |
| Rios com mais de 1.000 blocos, por mundo | 3 | 3 |
| Mar, em % da área | 0,0 | 0,0 |
| Água doce, em % da área | 4,8 | 4,8 |
| Bioma de campo, em % da terra | 30,4 | 30,4 |
| Terra plana, em % da terra | 51,2 | 51,2 |
| Ponto mais alto | 213 | 213 |
| Paredões a cada 1.000 blocos de caminhada | 2,0 | 2,0 |
| Caminhadas que dão em água larga, em % | 4 | 4 |
| Vilas por mundo | 9 | 9 |
| Mundos com mais da metade da área em mar | 0 de 3 | 0 de 3 |

## Conferências que reprovam

| Conferência | a | g |
| --- | --- | --- |
| Mundos que o servidor criou e pré-gerou | 3 de 3 | 3 de 3 |
| Erros no log do servidor, soma | 4 | 2 |
| Vilas por mundo, mediana | 9 | 9 |
| Construções de vila conferidas, soma | 440 | 440 |
| Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta) | 0% | 0% |
| Construções sobre água | 0% | 0% |

O pack base é o controle: mostra quanto disso já acontece no jogo original.

## Medidas por seed

Em negrito, a meta atingida.

### Maior curso de água doce

Comprimento seguindo o leito, da nascente à foz, em blocos. "Ou mais" quando o rio sai da área medida. "Desce" é a diferença de altura entre as pontas: zero quer dizer rio parado no nível do mar.

| Seed | a | g |
| --- | --- | --- |
| 11 | **3046 ou mais, largura 42, desce 18** | **3046 ou mais, largura 42, desce 18** |
| 12 | 1866 ou mais, largura 38, desce 42 | 1866 ou mais, largura 38, desce 42 |
| 13 | **4122 ou mais, largura 46, desce 19** | **4122 ou mais, largura 46, desce 19** |

### Melhor reta de campo

Parte das amostras em campo plano, na melhor reta de 1.500 blocos.

| Seed | a | g |
| --- | --- | --- |
| 11 | **87%, campo em 20,6% da terra** | **87%, campo em 20,6% da terra** |
| 12 | **94%, campo em 30,4% da terra** | **94%, campo em 30,4% da terra** |
| 13 | **90%, campo em 33,4% da terra** | **90%, campo em 33,4% da terra** |

### Travessia a pé

| Seed | a | g |
| --- | --- | --- |
| 11 | **76% passam, 2,0 paredões a cada 1.000, água larga em 3%** | **76% passam, 2,0 paredões a cada 1.000, água larga em 3%** |
| 12 | 67% passam, 2,0 paredões a cada 1.000, água larga em 4% | 67% passam, 2,0 paredões a cada 1.000, água larga em 4% |
| 13 | **84% passam, 1,5 paredões a cada 1.000, água larga em 7%** | **85% passam, 1,5 paredões a cada 1.000, água larga em 7%** |

### Água e relevo

| Seed | a | g |
| --- | --- | --- |
| 11 | mar 0,0%, água doce 4,8%, plano 51,2%, altura até 213 | mar 0,0%, água doce 4,8%, plano 51,2%, altura até 213 |
| 12 | mar 0,0%, água doce 3,7%, plano 50,4%, altura até 198 | mar 0,0%, água doce 3,7%, plano 50,4%, altura até 198 |
| 13 | mar 0,0%, água doce 5,6%, plano 56,2%, altura até 215 | mar 0,0%, água doce 5,6%, plano 56,2%, altura até 215 |

### Estruturas na área

| Seed | a | g |
| --- | --- | --- |
| 11 | mina abandonada: 140, câmaras de desafio: 24, portal em ruínas: 20, cidade ancestral: 11, vila: 7, ruínas de trilha: 6 | mina abandonada: 140, câmaras de desafio: 24, portal em ruínas: 20, cidade ancestral: 11, vila: 7, ruínas de trilha: 6 |
| 12 | mina abandonada: 133, portal em ruínas: 23, câmaras de desafio: 21, cidade ancestral: 12, vila: 12, pirâmide do deserto: 5 | mina abandonada: 133, portal em ruínas: 23, câmaras de desafio: 21, cidade ancestral: 12, vila: 12, pirâmide do deserto: 5 |
| 13 | mina abandonada: 134, câmaras de desafio: 27, portal em ruínas: 24, iglu: 16, vila: 9, ruínas de trilha: 8 | mina abandonada: 134, câmaras de desafio: 27, portal em ruínas: 24, iglu: 16, vila: 9, ruínas de trilha: 8 |

### Pré-geração

| Seed | a | g |
| --- | --- | --- |
| 11 | 17,1 chunks por segundo, 36 min, 394 MB | 13,0 chunks por segundo, 47 min, 433 MB |
| 12 | 16,7 chunks por segundo, 37 min, 387 MB | 15,2 chunks por segundo, 40 min, 420 MB |
| 13 | 16,5 chunks por segundo, 37 min, 409 MB | 18,1 chunks por segundo, 34 min, 434 MB |

## Mapas

Cada linha é uma seed. As colunas seguem a ordem: a, g.

![mosaico](3b1edd490d812672dacee5d990036357e4424eab/regua/mosaico.jpg)

Mapa inteiro, imagem da análise e relatório de cada mundo:

| Seed | a | g |
| --- | --- | --- |
| 11 | [mapa](3b1edd490d812672dacee5d990036357e4424eab/a.mundo-11/mapa.jpg), [análise](3b1edd490d812672dacee5d990036357e4424eab/a.mundo-11/analise.jpg), [biomas](3b1edd490d812672dacee5d990036357e4424eab/a.mundo-11/biomas.png), [relatório](3b1edd490d812672dacee5d990036357e4424eab/a.mundo-11.md) | [mapa](3b1edd490d812672dacee5d990036357e4424eab/g.mundo-11/mapa.jpg), [análise](3b1edd490d812672dacee5d990036357e4424eab/g.mundo-11/analise.jpg), [biomas](3b1edd490d812672dacee5d990036357e4424eab/g.mundo-11/biomas.png), [relatório](3b1edd490d812672dacee5d990036357e4424eab/g.mundo-11.md) |
| 12 | [mapa](3b1edd490d812672dacee5d990036357e4424eab/a.mundo-12/mapa.jpg), [análise](3b1edd490d812672dacee5d990036357e4424eab/a.mundo-12/analise.jpg), [biomas](3b1edd490d812672dacee5d990036357e4424eab/a.mundo-12/biomas.png), [relatório](3b1edd490d812672dacee5d990036357e4424eab/a.mundo-12.md) | [mapa](3b1edd490d812672dacee5d990036357e4424eab/g.mundo-12/mapa.jpg), [análise](3b1edd490d812672dacee5d990036357e4424eab/g.mundo-12/analise.jpg), [biomas](3b1edd490d812672dacee5d990036357e4424eab/g.mundo-12/biomas.png), [relatório](3b1edd490d812672dacee5d990036357e4424eab/g.mundo-12.md) |
| 13 | [mapa](3b1edd490d812672dacee5d990036357e4424eab/a.mundo-13/mapa.jpg), [análise](3b1edd490d812672dacee5d990036357e4424eab/a.mundo-13/analise.jpg), [biomas](3b1edd490d812672dacee5d990036357e4424eab/a.mundo-13/biomas.png), [relatório](3b1edd490d812672dacee5d990036357e4424eab/a.mundo-13.md) | [mapa](3b1edd490d812672dacee5d990036357e4424eab/g.mundo-13/mapa.jpg), [análise](3b1edd490d812672dacee5d990036357e4424eab/g.mundo-13/analise.jpg), [biomas](3b1edd490d812672dacee5d990036357e4424eab/g.mundo-13/biomas.png), [relatório](3b1edd490d812672dacee5d990036357e4424eab/g.mundo-13.md) |
