# Régua de mundo

Como o projeto compara geradores de terreno. É a etapa 2 do roteiro. As metas e os pesos vêm da seção 10 do documento de pesquisa. Este arquivo explica como cada meta virou medida automática e o que continua dependendo de olhar o jogo.

O resultado da última régua fica no ramo `ci-relatorios`, arquivo `REGUA.md`, com os mapas lado a lado:
<https://github.com/Thalikbussacro/adamar-minecraft/blob/ci-relatorios/REGUA.md>

## Como roda

1. `regua/pedido.txt` diz quais packs, quais seeds de `camadas/seeds.txt` e que raio.
2. Para cada pack e cada seed, um servidor de teste cria o mundo, e o Chunksmith pré-gera um quadrado em volta do ponto de nascimento.
3. `ferramentas/mapa.py ler` lê os arquivos de região e grava um resumo compacto (`mundo.npz`): altura, bloco do topo, bioma e estruturas.
4. `ferramentas/mapa.py analisar` mede o resumo e desenha o mapa, a imagem da análise e o mapa de biomas.
5. `ferramentas/ci/regua-resumo.py` junta tudo numa tabela e num mosaico.

O resumo de cada mundo fica guardado no GitHub. Ao mudar só a medição, basta mudar `regua/medir-de-novo.txt`: a régua é refeita em minutos, sem gerar nenhum mundo.

## O que a medição cobre

| Critério do plano | Peso | Medida automática | Cobertura |
| --- | --- | --- | --- |
| 1. Rio longo: 3.000 blocos contínuos, sem trecho seco e sem rio subindo morro | 25 | Maior curso de água doce em que a lâmina de água nunca sobe, seguido pelo leito da nascente à foz | Automática |
| 2. Campo longo: reta de 1.500 blocos, 80% das amostras em bioma de campo e declive que se anda | 20 | Melhor reta de 1.500 blocos entre 16 direções, amostrada a cada 50 blocos | Automática |
| 3. Relevo: costa recortada, serra e vale reconhecíveis | 15 | Mapa com sombra de relevo, alturas, parcela de terra plana | Só apoio. A nota é do dono |
| 4. Travessia: 2.000 blocos a pé sem paredão a cada minuto e sem oceano de surpresa | 15 | 96 caminhadas retas sorteadas de 2.000 blocos | Automática |
| 5. Prévia e horizonte fiéis | 10 | Nenhuma | Só dentro do jogo |
| 6. Desempenho | 15 | Chunks por segundo na pré-geração e tamanho do mundo em disco | Medido no executor do GitHub. FPS só no computador do dono |

Conferências que reprovam uma variante:

| Conferência do plano | Medida automática |
| --- | --- |
| Vilas flutuando ou afundadas | Diferença entre a base de cada construção de vila e o terreno em volta. O pack base serve de controle |
| Servidor dedicado que não cria o mundo | O próprio teste: o servidor sobe, cria e pré-gera. Aceitar um cliente ainda não é testado |
| Estrutura apagada ou cortada por rio | Parcela de construções de vila com água por baixo. Para as outras estruturas, só a contagem |

## Definições usadas

São escolhas de medição, ajustáveis em `ferramentas/mapa.py`. Mudar uma delas muda a nota de todos os packs do mesmo jeito.

- **Água**: coluna em que o bloco mais alto, sem contar folhas, é água, alga ou gelo comum. Rio coberto por copa de árvore conta.
- **Mar**: água em bioma de oceano, mais a água no nível do mar com mais de 96 blocos de largura, qualquer que seja o bioma. **Água doce**: o resto da água, a mais de 24 blocos do mar.
- **Curso de água doce**: caminho por dentro da água doce em que a lâmina de água nunca sobe, nem um bloco. Em água parada vale ir para qualquer lado. Falha de até 2 blocos não interrompe (ponte, arco de pedra). O comprimento segue as curvas do leito. É o rio que se desce de barco da nascente à foz.
- **Desce**: diferença de altura da lâmina entre a nascente e a foz. Zero quer dizer água parada, como os rios do jogo original, que ficam todos no nível do mar.
- **Chão**: a menor altura entre o topo sólido e o topo sem folhas, alisada para tirar tronco e poste.
- **Plano**: diferença de até 3 blocos numa janela de 9 por 9.
- **Campo**: bioma cujo nome contém plains, meadow, savanna, steppe, prairie, grassland, field, shrubland, pasture ou downs. Deserto e floresta não contam.
- **Paredão**: desnível de 8 blocos ou mais em 4 blocos de caminhada. Mais de um a cada 260 blocos (um por minuto andando) reprova a caminhada.
- **Água larga**: 128 blocos seguidos de água no caminho, perto de um minuto nadando.
- **Travessia atingida**: pelo menos 3 de cada 4 caminhadas sorteadas passam.
- **Construção fora do chão**: base mais de 3 blocos acima ou abaixo do terreno em volta.

## Limites

- O mapa vê o mundo de cima. Caverna, interior de estrutura e o que fica embaixo de saliência de pedra não entram.
- A altura de naufrágio, ruína submersa e portal em ruínas não é conferida: o arquivo do mundo guarda a altura de antes do encaixe no terreno.
- A área medida fica em volta do ponto de nascimento, que cada gerador escolhe. Rio que sai da área aparece como "ou mais".
- Ritmo de pré-geração do executor do GitHub não é o do computador de jogo. Serve para comparar os packs entre si.
- Nada aqui mede FPS, horizonte do Distant Horizons, nem se a prévia bate com o mundo.

## Histórico

| Data | Rodada | Pedido | Resultado |
| --- | --- | --- | --- |
| 01/01/2027 | `f65825d` | Régua 1. Dez seeds, três packs, raio de 1.536, geradores na configuração de fábrica | Trinta mundos gerados e medidos. Serviu para achar dois defeitos da medição (mar fora de bioma de oceano, rio que subia por um afluente). Números substituídos pela régua 2 |
| 01/01/2027 | `2954b0b` | Régua 2. Mesmos mundos, medição corrigida | Medição refeita em 5 minutos com os mundos guardados. Onze relatórios não foram publicados, por disputa no ramo. Substituída pela régua 3 |
| 01/01/2027 | `645658e` | Régua 3. Mesmos mundos, mesma medição, publicação num envio só | Vale este resultado. Resumo abaixo |
| 01/01/2027 | `54042e1` | Régua 4. Afinação dos rios do UltraTerraForged: a (fábrica), a2, a3 e a4, seis seeds | O rio alargou (16, 23, 36 de largura), mas com corte raso a água passou a subir com o terreno, e o maior curso sem subir caiu de 2.287 para 1.340 e 906. Sem continente pulado, o nascimento no oceano sumiu. Detalhe em `presets/LEIAME.md` |
| 01/01/2027 | `f1af299` | Régua 5. Segunda afinação: a, a4, a5, a6 e a7, seis seeds | Com corte fundo e vale largo, rio de 29 a 30 de largura e curso contínuo de 2.545 a 2.810, contra 16 e 2.287 na fábrica. Nenhum nascimento no oceano. Escolhida a `a6` como preset do projeto. Tabela em `presets/LEIAME.md` |
| 01/01/2027 | `dc2bbaa` | Régua 6. Validação do preset do projeto no pack a, com dez seeds novas | Rio longo em 9 de 10, campo longo em 9 de 10, travessia em 5 de 10. 48 pontos de 60. Nenhum nascimento no mar. Resumo abaixo |
| 01/01/2027 | `3f25fa4` | Régua 7. Pack a contra o pack a8 (pack a com o Streams Reflowing), seeds 11 a 20 | O mod roda sem erro e não mexe no relevo nem nos rios grandes. Água doce sobe de 4,1% para 5,6% da área. 50 pontos de 60, contra 48. Criação do mundo bem mais lenta. Resumo abaixo |
| 01/01/2027 | `229e3a9` | Régua 8. Uma seed (11). Pack a contra o pack k (lista de corte de biomas) e o pack m (mundo em toro de 3.072 blocos, medido inteiro) | O corte de biomas funciona e não mexe no relevo. O mundo em toro fecha na emenda. A medição ganhou calor por latitude, emenda e lista inteira de biomas |
| 01/01/2027 | `3b1edd4` | Régua 9. Seeds 11 a 13. Pack a contra o pack g (pack a com o Geophilic 3.8) | Rio, campo, travessia, vilas e relevo idênticos: 47 pontos nos dois. A vegetação muda em cerca de um terço do mapa. Pré-geração de 16,7 para 15,2 chunks por segundo |

## Resultado da régua 8: corte de biomas e mundo em toro

Uma seed só (11), área de 3.072 por 3.072 blocos. Não é régua de escolha de gerador: serviu para provar dois mecanismos.

| Medida | Pack a | Pack k (corte) | Pack m (toro) |
| --- | --- | --- | --- |
| Metas automáticas (rio, campo, travessia) | 3 de 3 | 3 de 3 | 0 de 3 |
| Rio mais longo | 3.046 blocos | 3.046 blocos | 793 blocos |
| Água, e quanto dela é mar | 4,8%, 0% | 4,8%, 0% | 45,9%, 42,4% |
| Biomas presentes | 26 | 24 | 47 |
| Chunks por segundo na pré-geração | 17,1 | 13,8 | 15,0 |
| Diferença de altura na emenda norte-sul | 20,5 blocos | 20,5 blocos | 0,8 bloco |

- **Pack k**: os dois biomas cortados que existiam na área sumiram e os substitutos ocuparam o lugar. Nada mais mudou.
- **Pack m**: o mundo inteiro foi medido, centrado na origem. O chão continua de uma borda para a outra. As metas de rio e campo não valem para este tamanho de planeta.
- O pack k saiu mais lento na pré-geração. É uma passada só, num executor só. Não dá para dizer que a tabela de biomas por extenso custa desempenho. A conferir com mais seeds.
- **Medidas novas** em `metricas.json`: `calor_norte_a_sul` e `calor_oeste_a_leste` (média da nota de calor dos biomas de terra por faixa), `emenda` (borda contra borda, comparada com linhas vizinhas do meio) e `biomas_todos`.

A leitura completa está em `docs/MUNDO_VIVO.md`, seção "Resultados medidos".

## Resultado da régua 7: Streams Reflowing sobre o pack do projeto

Rodada `3f25fa4`, de 01/01/2027. Pack a (UltraTerraForged com o preset "Adamar") contra o pack a8 (o mesmo, com o Streams Reflowing 2.17.5 de fábrica), nas seeds 11 a 20, 3.072 blocos de lado. O mod foi citado pelo dono.

| Critério | Peso | a | a8, com o Streams Reflowing |
| --- | --- | --- | --- |
| 1. Rio longo, seeds que atingem a meta | 25 | 9 de 10 | 9 de 10 |
| 2. Campo longo, seeds que atingem a meta | 20 | 9 de 10 | 9 de 10 |
| 4. Travessia, seeds que atingem a meta | 15 | 5 de 10 | 6 de 10 |
| Pontos das metas automáticas, de 60 | | 48 | 50 |
| 6. Pré-geração, chunks por segundo no executor | 15 | 22,9 | 17,6 |

| Retrato, mediana entre as seeds | a | a8 |
| --- | --- | --- |
| Água doce, em % da área | 4,1 | 5,6 |
| Maior rio, comprimento pelo leito | 4.096 | 3.939 |
| Maior rio, largura | 38 | 38 |
| Terra plana, em % da terra | 53,9 | 53,2 |
| Bioma de campo, em % da terra | 32,2 | 32,4 |
| Ponto mais alto | 214 | 214 |
| Paredões a cada 1.000 blocos de caminhada | 1,8 | 2,0 |
| Caminhadas que dão em água larga | 8% | 9% |
| Construções de vila fora do chão | 1% de 1.635 | 0% de 1.618 |
| Tempo até o servidor abrir o mundo, em segundos | 19 a 52 | 223 a 482 |

Leitura:

- **O mod roda sobre o UltraTerraForged sem erro.** Os vinte servidores criaram e pré-geraram o mundo. Os erros a mais no log do a8 são a mensagem conhecida do Cold Sweat (problema 17), que os mundos do pack a não têm porque foram gerados antes de o Cold Sweat entrar.
- **O terreno fica igual.** Relevo, campo, rios grandes e encaixe das vilas não mudam. O mod acrescenta: riachos que descem até o rio, lagos em várias alturas, lagoas.
- **Água doce sobe em todas as seeds**, de 1,0 a 2,1 pontos da área.
- Numa seed, a 20, o maior curso contínuo caiu de 4.844 para 3.756 blocos. Segue acima da meta.
- **O custo é tempo.** A criação do mundo passa de menos de um minuto para 4 a 8 minutos no executor, e a pré-geração fica cerca de 23% mais lenta. Num computador de jogo, NÃO TESTEI.

**Travessia a pé, o critério mais fraco.** No pack a, cinco seeds ficam abaixo da meta (12, 15, 18, 19 e 20). Em quatro delas a causa é paredão: de 19% a 29% das caminhadas cruzam mais de um paredão por minuto, quase sempre a borda do vale fundo que o preset abre para o rio não subir morro. Numa, a 18, a causa é água larga (34% das caminhadas), porque o nascimento fica ao lado de um lago grande. Com o Streams Reflowing a seed 19 passa a atingir a meta. Suavizar a borda do vale pede outra rodada de afinação do preset, que espera o dono ver os rios dentro do jogo.

Decisão: o mod entrou no pack a na rodada 28 (`docs/DECISOES.md`). O pack a8 deixou de existir, por ficar igual ao pack a.

Imagem de comparação entregue ao dono: mapa da seed 16 sem e com o mod.

## Resultado da régua 6: o pack do projeto em dez seeds novas

Pack a, UltraTerraForged com o preset "Adamar". Seeds 11 a 20 de `camadas/seeds-validacao.txt`, que não foram vistas na afinação.

| Critério | Peso | Meta do plano | Resultado |
| --- | --- | --- | --- |
| 1. Rio longo | 25 | sete de dez seeds | 9 de 10 |
| 2. Campo longo | 20 | sete de dez seeds | 9 de 10 |
| 4. Travessia | 15 | sem meta de contagem no plano | 5 de 10 |
| Pontos das metas automáticas, de 60 | | | 48 |

| Retrato, mediana entre as dez seeds | Valor |
| --- | --- |
| Maior rio, comprimento pelo leito | 4.096 blocos |
| Maior rio, largura | 38 |
| Maior rio, quanto desce | 20 |
| Mar em volta do nascimento | 0% |
| Bioma de campo | 32% da terra |
| Paredões a cada 1.000 blocos de caminhada | 1,8 |
| Vilas por mundo | 12 |
| Pré-geração no executor | 22,9 chunks por segundo |

Conferências: dez servidores criaram e pré-geraram o mundo. 1.635 construções de vila conferidas, 1% fora do chão, nenhuma sobre água.

O que falta para fechar a etapa 2 é do dono: aprovar o visual em pelo menos oito das dez seeds e olhar dentro do jogo o que o mapa não mostra (relevo de perto, prévia, horizonte).

## Resultado da régua 3

Dez seeds por pack, 3.072 por 3.072 blocos em volta do ponto de nascimento, geradores na configuração de fábrica. O relatório completo, com os mapas, está em `REGUA.md` no ramo `ci-relatorios`.

| Critério | Peso | base (jogo original) | a (UltraTerraForged) | b (Tectonic com Dynamic Waters) |
| --- | --- | --- | --- | --- |
| 1. Rio longo, seeds que atingem a meta | 25 | 2 de 10 | 3 de 10 | 5 de 10 |
| 2. Campo longo, seeds que atingem a meta | 20 | 0 de 10 | 8 de 10 | 4 de 10 |
| 4. Travessia, seeds que atingem a meta | 15 | 0 de 10 | 2 de 10 | 1 de 10 |
| Pontos das metas automáticas, de 60 | | 5 | 26 | 22 |
| 6. Pré-geração, chunks por segundo no executor | 15 | 13,2 | 21,2 | 12,9 |

| Retrato, mediana entre as seeds | base | a | b |
| --- | --- | --- | --- |
| Maior rio, comprimento pelo leito | 2.318 | 2.304 | 2.678 |
| Maior rio, largura | 31 | 16 | 23 |
| Maior rio, quanto desce da nascente à foz | 0 | 18 | 74 |
| Mar, em % da área | 34,8 | 8,9 | 55,7 |
| Bioma de campo, em % da terra | 23,9 | 33,8 | 26,9 |
| Ponto mais alto | 183 | 204 | 300 |
| Paredões a cada 1.000 blocos de caminhada | 2,0 | 2,5 | 1,2 |
| Caminhadas que dão em água larga | 84% | 18% | 82% |
| Vilas por mundo | 7 | 10 | 2 |
| Mundos com mais da metade da área em mar | 1 de 10 | 1 de 10 | 7 de 10 |

Conferências que reprovam: nenhuma reprovou. Os trinta servidores criaram e pré-geraram o mundo sem erro no log. Construções de vila fora do chão: 1% nos três packs, entre 474 e 1.173 construções conferidas por pack. Construções sobre água: 0%.

Leitura:

- O jogo original perde nos três critérios. Os rios dele são canais parados no nível do mar.
- O pack a tem mais terra, campo aberto em 8 de 10 seeds e gera 1,6 vez mais rápido. Os rios são estreitos e correm em cânion. Um em cada dez mundos nasceu no meio do oceano (problema 10).
- O pack b tem os rios mais largos e os que mais descem, e serras mais altas. Em 7 de 10 seeds mais da metade da área em volta do nascimento é mar (problema 11), o que derruba campo e travessia.
- Nenhum dos dois passa da metade das metas com a configuração de fábrica. O plano já previa afinar o gerador escolhido (etapa 2, passo 7).
