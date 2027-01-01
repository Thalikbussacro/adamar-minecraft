# Régua de mundo

- Rodada `229e3a9`, fechada em 01/01/2027, 19:18, horário de Brasília
- Mundos medidos: 3 de 3
- Área medida em cada mundo: 3072 por 3072 blocos em volta do ponto de nascimento
- Nota do pedido: régua 8, uma seed só. Pack a contra o pack k (lista de corte de biomas) e o pack m (mundo em toro de 3.072 blocos, medido inteiro), com calor por latitude e emenda na medição

## Packs comparados

- **a**: UltraTerraForged com o preset do projeto
- **k**: Experiência da lista de corte de biomas: pack a sem os biomas listados. Não é para jogar ainda.
- **m**: Experiência do mundo redondo: pack a num mundo em toro. Não é para jogar ainda.

## Resumo

Cada célula diz em quantas seeds a meta foi atingida.

| Critério | Peso | Meta | a | k | m |
| --- | --- | --- | --- | --- | --- |
| 1. Rio longo | 25 | curso de água doce com 3.000 blocos em que a água nunca sobe | 1 de 1 | 1 de 1 | 0 de 1 |
| 2. Campo longo | 20 | reta de 1.500 blocos com 80% em campo plano | 1 de 1 | 1 de 1 | 0 de 1 |
| 4. Travessia | 15 | 3 em cada 4 caminhadas de 2.000 blocos sem paredão a cada minuto nem água larga | 1 de 1 | 1 de 1 | 0 de 1 |
| **Pontos das metas automáticas** | 60 | | **60** | **60** | **0** |
| 6. Desempenho | 15 | piso a definir pelo dono. Mediana de chunks por segundo na pré-geração | 17,1 | 13,8 | 15,0 |
| 3. Relevo | 15 | nota do dono, olhando os mapas | a avaliar | a avaliar | a avaliar |
| 5. Prévia e horizonte fiéis | 10 | conferência dentro do jogo | a avaliar | a avaliar | a avaliar |

A medição automática cobre 60 dos 100 pontos. O desempenho é medido, mas só vira ponto quando houver piso. Relevo e fidelidade da prévia dependem de olhar o jogo.

O executor do GitHub é mais lento que um computador de jogo. O ritmo de pré-geração serve para comparar os packs entre si.

## Retrato de cada gerador

Mediana entre as seeds medidas.

| Medida | a | k | m |
| --- | --- | --- | --- |
| Maior rio: comprimento pelo leito | 3046 | 3046 | 793 |
| Maior rio: largura | 42 | 42 | 13 |
| Maior rio: quanto desce da nascente à foz | 18 | 18 | 42 |
| Rios com mais de 1.000 blocos, por mundo | 2 | 2 | 0 |
| Mar, em % da área | 0,0 | 0,0 | 42,4 |
| Água doce, em % da área | 4,8 | 4,8 | 2,4 |
| Bioma de campo, em % da terra | 20,6 | 21,2 | 19,0 |
| Terra plana, em % da terra | 51,2 | 51,2 | 41,6 |
| Ponto mais alto | 213 | 213 | 199 |
| Paredões a cada 1.000 blocos de caminhada | 2,0 | 2,0 | 3,0 |
| Caminhadas que dão em água larga, em % | 3 | 3 | 99 |
| Vilas por mundo | 7 | 7 | 6 |
| Mundos com mais da metade da área em mar | 0 de 1 | 0 de 1 | 0 de 1 |

## Conferências que reprovam

| Conferência | a | k | m |
| --- | --- | --- | --- |
| Mundos que o servidor criou e pré-gerou | 1 de 1 | 1 de 1 | 1 de 1 |
| Erros no log do servidor, soma | 2 | 2 | 1 |
| Vilas por mundo, mediana | 7 | 7 | 6 |
| Construções de vila conferidas, soma | 102 | 102 | 81 |
| Construções fora do chão (mais de 3 blocos acima ou abaixo do terreno em volta) | 0% | 0% | 4% |
| Construções sobre água | 0% | 0% | 0% |

O pack base é o controle: mostra quanto disso já acontece no jogo original.

## Medidas por seed

Em negrito, a meta atingida.

### Maior curso de água doce

Comprimento seguindo o leito, da nascente à foz, em blocos. "Ou mais" quando o rio sai da área medida. "Desce" é a diferença de altura entre as pontas: zero quer dizer rio parado no nível do mar.

| Seed | a | k | m |
| --- | --- | --- | --- |
| 11 | **3046 ou mais, largura 42, desce 18** | **3046 ou mais, largura 42, desce 18** | 793, largura 13, desce 42 |

### Melhor reta de campo

Parte das amostras em campo plano, na melhor reta de 1.500 blocos.

| Seed | a | k | m |
| --- | --- | --- | --- |
| 11 | **87%, campo em 20,6% da terra** | **87%, campo em 21,2% da terra** | 55%, campo em 19,0% da terra |

### Travessia a pé

| Seed | a | k | m |
| --- | --- | --- | --- |
| 11 | **76% passam, 2,0 paredões a cada 1.000, água larga em 3%** | **76% passam, 2,0 paredões a cada 1.000, água larga em 3%** | 1% passam, 3,0 paredões a cada 1.000, água larga em 99% |

### Água e relevo

| Seed | a | k | m |
| --- | --- | --- | --- |
| 11 | mar 0,0%, água doce 4,8%, plano 51,2%, altura até 213 | mar 0,0%, água doce 4,8%, plano 51,2%, altura até 213 | mar 42,4%, água doce 2,4%, plano 41,6%, altura até 199 |

### Estruturas na área

| Seed | a | k | m |
| --- | --- | --- | --- |
| 11 | mina abandonada: 140, câmaras de desafio: 24, portal em ruínas: 20, cidade ancestral: 11, vila: 7, ruínas de trilha: 6 | mina abandonada: 140, câmaras de desafio: 24, portal em ruínas: 20, cidade ancestral: 11, vila: 7, ruínas de trilha: 6 | mina abandonada: 144, ruína submersa: 35, câmaras de desafio: 28, naufrágio: 24, portal em ruínas: 20, monumento oceânico: 8 |

### Pré-geração

| Seed | a | k | m |
| --- | --- | --- | --- |
| 11 | 17,1 chunks por segundo, 36 min, 394 MB | 13,8 chunks por segundo, 44 min, 393 MB | 15,0 chunks por segundo, 41 min, 365 MB |

## Mapas

Cada linha é uma seed. As colunas seguem a ordem: a, k, m.

![mosaico](229e3a91983759020cd7ee4199f7730cfdc2a217/regua/mosaico.jpg)

Mapa inteiro, imagem da análise e relatório de cada mundo:

| Seed | a | k | m |
| --- | --- | --- | --- |
| 11 | [mapa](229e3a91983759020cd7ee4199f7730cfdc2a217/a.mundo-11/mapa.jpg), [análise](229e3a91983759020cd7ee4199f7730cfdc2a217/a.mundo-11/analise.jpg), [biomas](229e3a91983759020cd7ee4199f7730cfdc2a217/a.mundo-11/biomas.png), [relatório](229e3a91983759020cd7ee4199f7730cfdc2a217/a.mundo-11.md) | [mapa](229e3a91983759020cd7ee4199f7730cfdc2a217/k.mundo-11/mapa.jpg), [análise](229e3a91983759020cd7ee4199f7730cfdc2a217/k.mundo-11/analise.jpg), [biomas](229e3a91983759020cd7ee4199f7730cfdc2a217/k.mundo-11/biomas.png), [relatório](229e3a91983759020cd7ee4199f7730cfdc2a217/k.mundo-11.md) | [mapa](229e3a91983759020cd7ee4199f7730cfdc2a217/m.mundo-11/mapa.jpg), [análise](229e3a91983759020cd7ee4199f7730cfdc2a217/m.mundo-11/analise.jpg), [biomas](229e3a91983759020cd7ee4199f7730cfdc2a217/m.mundo-11/biomas.png), [relatório](229e3a91983759020cd7ee4199f7730cfdc2a217/m.mundo-11.md) |
