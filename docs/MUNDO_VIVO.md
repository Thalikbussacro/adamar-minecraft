# Mundo vivo: mundo redondo, clima, biomas e horizonte

Pesquisa e proposta abertas em 01/01/2027, depois da direção dada pelo dono às 17h56. Este documento cobre a parte de mundo: forma e tamanho, clima por latitude, tempo que se vê chegar, biomas e horizonte. A adaptação dos mods às regras do cenário está em `docs/ADAPTACAO.md`.

## Como ler

Cada afirmação carrega uma marca de origem.

- **LIDO NA PÁGINA**: texto da página do mod, lido pela sonda 5 (`sondas/pedido.txt`, relatório em `ci-relatorios`).
- **LIDO NO CÓDIGO**: código ou documentação do repositório do mod, lido numa cópia local.
- **MEDIDO**: saiu de um teste ou de uma régua deste repositório.
- **APOSTA**: conclusão minha, ainda sem prova.
- **NÃO TESTEI**: nada rodou.

## O pedido

1. Mundo finito, por maior que seja, em que andar para frente leva ao outro lado. Não precisa ser esfera.
2. Polos norte e sul mais frios, meio mais quente. Correntes marítimas com efeito.
3. Clima vivo: ver a chuva chegando, a nuvem se formando, o vento.
4. Biomas realistas, lista de corte de biomas e transição que faça sentido.
5. Terreno e chunks prontos para o Distant Horizons funcionar desde o início.
6. Mobs, armas e estruturas ficam para depois, porque vão precisar de adaptação ao cenário.

## Resumo

| Pedido | Situação | Marca |
| --- | --- | --- |
| Mundo que dá a volta | Funciona com o terreno do pack. Um planeta inteiro de 3.072 blocos foi gerado e medido duas vezes: o chão continua de um lado para o outro da emenda | MEDIDO (rodada 31 e régua 8) |
| Frio nos polos, calor no meio | O gerador do pack já faz clima por latitude. No planeta fechado saiu uma faixa fria e uma quente por volta, ainda tortas num mundo tão pequeno | MEDIDO |
| Correntes marítimas | Nenhum mod achado. Fica como trabalho próprio | LIDO NA PÁGINA (busca vazia) |
| Ver a chuva chegando | O LocalizedWeather abre e roda, mas travou uma vez em cinco ao fechar o mundo na chuva. Fica no pack c, de teste. Vento visível (Windy) passou num pack à parte | MEDIDO que abre e roda. A frente de chuva em si, NÃO TESTEI |
| Biomas realistas | O gerador já casa relevo e clima. Mod de bioma novo pede régua própria | LIDO NO CÓDIGO, APOSTA |
| Lista de corte de biomas | Funciona sem mod, pela tabela de biomas do tipo de mundo. Dois biomas cortados sumiram e o resto do mundo ficou igual | MEDIDO (régua 8) |
| Horizonte desde o início | O pré-gerador do pack já monta o horizonte junto. Mundo finito permite gerar tudo uma vez. Um mod que desenha o horizonte em segundos abriu sem erro com o pack | LIDO NA PÁGINA, MEDIDO em parte |

## 1. Mundo que dá a volta

### O mod

- **Exotic Worlds**, Modrinth `exotic-worlds`, versão 1.7.9+mc1.21.1 (release de 31/12/2026). NeoForge e Fabric. Cliente e servidor obrigatórios. Licença PolyForm Shield 1.0.0. LIDO NA PÁGINA.
- Mundo de tamanho fixo que se fecha sobre si. Duas formas: **toro**, que dá a volta nos dois sentidos, e **cilindro**, que dá a volta num sentido só. Terreno, estruturas, distâncias e travessia são tratados na emenda. LIDO NO CÓDIGO (documentação do repositório).
- A forma é escolhida na criação do mundo e não muda depois. LIDO NO CÓDIGO.
- Tamanhos prontos na tela de criação: de 512 a 8.192 blocos de lado. Tamanho livre por um arquivo de tipo de mundo em datapack, com a forma declarada dentro do gerador de cada dimensão. LIDO NO CÓDIGO.
- O mod é novo e pequeno: cerca de 5 mil downloads, 15 versões para 1.21.1, duas delas nas duas últimas semanas de dezembro. É risco de manutenção. LIDO NA PÁGINA.

### O que o autor declara sobre os mods do pack

Tabela `docs/supported-mods.md` do repositório do mod. LIDO NO CÓDIGO.

| Mod do pack | Situação declarada |
| --- | --- |
| UltraTerraForged | Suportado. Nota: mundos pequenos ganham rios menores |
| Distant Horizons | Suportado |
| Sodium, Lithium | Suportados |
| Iris | Funciona sem ajuste |
| Lithostitched, TerraBlender | Suportados |
| Simple Clouds | Suportado em 1.21.1 NeoForge |
| Xaero's Minimap, Xaero's World Map, JourneyMap | Suportados |
| Streams Reflowing | Suporte parcial. A tabela não diz o que quebra na emenda |
| Distant Horizons SeedGen | Não suportado |
| Pré-geradores (Chunksmith, Chunky) | Não aparecem na tabela |

### Toro ou cilindro

- **Toro**: andar para o norte sem parar leva de volta ao ponto de partida, vindo do sul. O mesmo para leste e oeste. Não existe borda.
- **Cilindro**: só leste e oeste se fecham. Norte e sul terminam num limite. Os polos viram fim de mundo.
- Uma esfera de verdade não existe em nenhum dos mods achados. O toro é o que entrega o pedido de andar para frente e aparecer do outro lado.

### Clima por latitude já existe no gerador

- No UltraTerraForged a temperatura é uma onda sobre o eixo norte-sul, com ruído por cima para as faixas não ficarem retas. LIDO NO CÓDIGO (`LegacyTemperature`).
- Com os valores do preset Adamar (`climate.temperature.scale` 6, `biomeShape.biomeSize` 225), uma onda inteira mede cerca de 8.500 blocos: uma faixa quente e uma faixa fria a cada 8.500 blocos de norte a sul. LIDO NO CÓDIGO, conta minha.
- **Conferido num mundo do pack a** (seed 11 da régua, 3.072 blocos de lado, mundo aberto). Cada bioma de terra recebeu uma nota de calor, de 0 para gelo a 4 para deserto. De norte a sul a média cai de 2,8 para 1,0. De oeste a leste fica entre 1,7 e 2,3. O clima do pack já segue a latitude. MEDIDO.
- Num mundo aberto essa onda se repete para sempre. Num mundo fechado ela precisa caber um número inteiro de vezes na volta. O Exotic Worlds ajusta a escala de clima dos geradores da família TerraForged para isso. LIDO NO CÓDIGO (`RtfClimateCompression`, `LapWave`).
- **Consequência para os polos**. Num toro com uma onda só por volta, existe uma faixa quente e uma faixa fria, em lados opostos do mundo. A faixa quente é o equador. A faixa fria faz o papel dos dois polos: chega-se a ela indo para o norte ou para o sul. Não é preciso mod novo para isso. Basta pôr o ponto de partida e o centro do mapa na faixa quente. APOSTA, a conferir no mapa da rodada 31.
- Se a medição mostrar as faixas em lugar ruim, a saída é deslocar a onda. O UltraTerraForged é MIT, o que permite um ajuste pequeno no cálculo da temperatura. NÃO TESTEI.

### Tamanho do mundo

Contas com a velocidade medida na régua 7 para o pack a com riachos: 17,6 chunks por segundo numa máquina de teste de 4 núcleos. Disco medido nos mundos da régua: cerca de 10,5 KB por chunk, sem contar os dados de horizonte. MEDIDO. O computador do dono tem o dobro de núcleos, então o tempo real tende a ser menor. NÃO TESTEI no computador do dono.

| Lado | Chunks | Travessia a pé | Pré-geração inteira | Disco | Observação |
| --- | --- | --- | --- | --- | --- |
| 3.072 | 36.864 | 12 min | 35 min | 0,4 GB | Tamanho da experiência da rodada 31 |
| 8.192 | 262.144 | 32 min | 4 h | 2,8 GB | Maior tamanho pronto na tela. Cabe uma onda de clima de fábrica |
| 16.384 | 1.048.576 | 63 min | 16 h 30 | 11 GB | Pede datapack de tipo de mundo. Uma faixa quente e uma fria por volta, a confirmar pela medição |
| 32.768 | 4.194.304 | 2 h 06 | 66 h | 44 GB | O mesmo. É o tamanho em que cabem três células de continente por eixo com o preset de hoje |

Pontos que pesam na escolha:

- **Horizonte e emenda**. Com o Distant Horizons, o alcance de visão precisa ficar abaixo de meia volta. Acima disso o jogador enxerga o próprio lugar repetido no horizonte. Num mundo de 8.192 blocos, meia volta são 4.096 blocos, ou 256 chunks. APOSTA.
- **Rios**. O autor do Exotic Worlds avisa que mundo pequeno ganha rio menor. Os rios longos do preset Adamar foram afinados num mundo aberto. O tamanho em que eles voltam ao normal não está escrito. A medir.
- **Continentes**. A conta que estava aqui partia de células de 3.000 blocos e estava errada: cada célula mede quatro vezes o valor do preset, 12.000 blocos. Ver a seção "Continentes".

### Continentes

O dono viu o mapa do planeta de teste e apontou o defeito: várias ilhas quase iguais, sem cara de continente. Pediu cerca de sete continentes, de tamanhos diferentes. Dá para controlar por parâmetro do preset. LIDO NO CÓDIGO (`AdvancedContinentGenerator` do UltraTerraForged e `RtfLap` do Exotic Worlds).

| Parâmetro do preset | O que faz |
| --- | --- |
| `world.continent.continentScale` | O mundo é dividido em células, uma por continente. Cada célula mede quatro vezes este valor. No preset Adamar o valor é 3.000, então cada célula tem 12.000 blocos |
| `world.continent.continentSkipping` | Fração das células que ficam sem continente e viram oceano. No preset Adamar é 0: toda célula tem terra |
| `world.continent.continentSizeVariance` | Fração dos continentes que sai menor que o tamanho cheio, cada um com um tamanho sorteado. De fábrica é 0,25: três em cada quatro continentes têm o mesmo tamanho |
| `world.continent.continentJitter` | Quanto o centro de cada continente foge do centro da célula. De fábrica é 0,7 |
| `continentNoiseOctaves`, `Gain`, `Lacunarity` | Quanto o contorno do litoral se dobra |

- **Num mundo que dá a volta**, o Exotic Worlds encaixa um número inteiro de células em cada volta: o lado do mundo dividido pelo tamanho da célula, arredondado, com piso de duas. LIDO NO CÓDIGO.
- **Por que o planeta de teste saiu errado**: com 3.072 blocos de lado e células de 12.000, valeu o piso. Duas células por eixo, quatro continentes, nenhum pulado, quase todos do mesmo tamanho. É a leitura do código e bate com o mapa.
- **Conta para sete continentes**: três células por eixo dão nove. Pulando perto de um quarto, sobram cerca de sete. Com a variação de tamanho alta, eles saem de tamanhos diferentes. Outra saída é quatro células por eixo, dezesseis, pulando um pouco mais da metade: mais oceano e menos cara de grade.
- O número exato depende do sorteio de cada seed. O parâmetro dá a média, e a seed é escolhida olhando o mapa. A medição passou a contar as massas de terra e o tamanho de cada uma (`massas_de_terra` em `metricas.json`).
- **Consequência para o tamanho do mundo**: com três células por eixo, o lado do mundo é doze vezes o `continentScale`. Mantendo o valor de hoje, em que os rios foram afinados, o mundo teria cerca de 36.000 blocos de lado. Num mundo de 16.384, o valor cai para perto de 1.365 e os continentes ficam com menos da metade do tamanho. É troca entre tamanho de continente e tempo de viagem, e a decisão é do dono.
- **Rodada 34**: planetas de 3.072 blocos, da mesma seed, com três por três e quatro por quatro células, para ver a disposição. Em planeta pequeno o relevo fica grosseiro. O que se olha é quantas massas, de que tamanho e como se espalham.

#### O que os planetas de teste mostraram (rodada 34, seed 11)

Massa de terra é a mancha ligada de terra que ocupa 1% do planeta ou mais. As bordas opostas contam como vizinhas.

| Planeta | Células | Puladas | Variação de tamanho | Massas de terra | Tamanho de cada uma, em % do planeta | Maior sobre menor | Mar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| m, o primeiro | 2 por 2 | 0 | 0,25 | 4 (contadas no mapa) | parecidos | | 42% |
| n1 | 3 por 3 | 25% | 0,75 | 7 | 6,0, 5,9, 5,9, 5,4, 4,3, 4,2, 2,7 | 2,2 | 63% |
| n2 | 4 por 4 | 55% | 0,75 | 8 | 3,2, 3,1, 2,5, 2,4, 2,2, 1,9, 1,5, 1,4 | 2,3 | 79% |
| n4 | 4 por 4 | 55% | 1,0, com desvio 1,0 | 6 | 3,6, 3,4, 2,3, 2,0, 1,8, 1,4 | 2,6 | 80% |

- O n3 (três por três, variação de fábrica) não fechou antes da rodada seguinte.
- **A contagem obedece ao parâmetro.** Três por três com um quarto pulado deu sete. MEDIDO.
- **O tamanho varia pouco.** O maior continente tem de 2,2 a 2,6 vezes o menor. Na Terra a razão entre o maior e o menor continente passa de cinco. MEDIDO.
- **Motivo, lido no código**: cada célula dá um continente, e a variação só encolhe. Nenhum continente passa do tamanho de uma célula, e dois vizinhos nunca se juntam: sobra sempre uma faixa de mar de pelo menos um décimo da célula entre eles. Por isso o desenho é de manchas arredondadas e separadas.
- **Quatro por quatro com mais da metade pulada** dá continentes pequenos num mar de 80%. Tem mais cara de arquipélago, que é o defeito apontado.
- **Leitura**: por parâmetro dá para acertar a quantidade e espalhar os continentes. Continente grande ao lado de continente pequeno, com desenho de mapa de verdade, este gerador não faz sozinho.

#### Caminhos para o desenho natural

DECIDIDO pelo dono em 01/01/2027: caminho 1 por agora. O caminho 2 fica para a etapa de código.

1. **Só parâmetro.** Três por três, um quarto pulado, variação e desvio no máximo, e escolher a seed pelo mapa. Entrega cerca de sete continentes de tamanhos um pouco diferentes. Em teste na rodada 35 (planeta n5, três seeds) e com mais terra por célula (n6).
2. **Código próprio para o desenho dos continentes.** Um mod pequeno que troca só a etapa em que o gerador decide onde é terra: continentes formados por várias células juntas, ou lidos de um mapa desenhado. O relevo, os rios e o clima continuam do gerador do pack, que tem licença MIT. É trabalho da etapa de código próprio.
3. **Outro gerador.** O terreno reserva do projeto, o Tectonic, tira os continentes de ruído e não de células. O dono escolheu o UltraTerraForged pelos rios, e essa escolha continua valendo. A rodada 35 gera um planeta de referência com o Tectonic só para comparar o desenho.

### Correntes marítimas

- As buscas por corrente marítima e maré no Modrinth voltaram vazias. LIDO NA PÁGINA.
- Uma segunda rodada de buscas (maré, onda de mar, corrente que leva barco, vela e vento) também não trouxe nada que sirva: só um mod de pesca com nome parecido. LIDO NA PÁGINA (sonda 6).
- O que existe no pack: o Streams Reflowing dá correnteza com direção nos rios. Nada faz o mesmo no mar.
- Corrente que esquenta ou esfria a costa é, na prática, um desvio de temperatura ao longo do litoral. No gerador do pack isso seria mais uma camada no cálculo do clima. Corrente que empurra barco é outro trabalho, de mod próprio.
- Proposta: deixar para a etapa de mods próprios e tratar como regra de jogo a definir com o dono. Qualquer desenho novo entra em `docs/LORE_MINECRAFT.md` marcado NÃO CANÔNICO.

### A experiência em andamento

- **Pack m**: o pack a com o Exotic Worlds, num toro de 3.072 blocos de lado, centrado na origem. O teste `m mundo-11` gera e mede o mundo inteiro. Com o mapa do planeta todo dá para ver a emenda, repetindo o mapa lado a lado, e as faixas de clima.
- Resultado: ver a seção "Resultados medidos" no fim deste documento.

## 2. Clima vivo

### O que o pack já tem

Chuva no vidro e gotas na tela (Weather Glass), chuva e neve em partícula (Particle Rain), som de chuva por material (Cool Rain), estações (Serene Seasons), temperatura do corpo (Cold Sweat), folhas que balançam e caem (Rustling Leaves). O tempo ainda é o do jogo: chove no mundo inteiro de uma vez.

### Candidatos

| Mod | O que entrega | Versão para 1.21.1 NeoForge | Licença | Peso e risco |
| --- | --- | --- | --- | --- |
| **LocalizedWeather** | Tempo por zona de 256 blocos. Tempestade que nasce, anda com o vento e some. Cortina de chuva vista de longe. Céu que escurece para o lado da tempestade. Trovão que vem da direção dela. Granizo. Usa o desenho de nuvem do próprio jogo | 1.4.3, release de 28/10/2026 | MIT | Leve. Mod novo, 5 mil downloads. Em teste no pack c |
| **Simple Clouds** | Sete tipos de nuvem, em camadas que cobrem mais de 20 mil blocos. Névoa de tempestade. Chuva e neve só debaixo da nuvem carregada. Raio visto de longe. Editor de tipos de nuvem | 0.7.3, beta de 26/08/2025 | PolyForm Perimeter 1.0.1 | Desenha as nuvens na placa de vídeo. Sem versão estável. O Exotic Worlds declara suporte |
| **Project Atmosphere** | Simulação de pressão, umidade, temperatura e vento. Previsão de sete dias. As nuvens do Simple Clouds passam a nascer do clima | 0.9.1.2 | Todos os direitos reservados | Pede Serene Seasons, que o pack já tem, e o Simple Clouds. Em beta. Pesado |
| Weather Storms & Tornadoes | Tempo por região, frentes, vento, cata-vento e anemômetro, folhas e partículas no vento | 1.21.0-2.8.7 | Todos os direitos reservados | Tornado destrói construção. Mexe em muita coisa de uma vez |
| ProtoManly's Weather | Tempestades desenhadas por raymarching | só alfa | Todos os direitos reservados | Não funciona com shader, segundo a própria página. Descartado |
| Immersive Winds | Vento, plantas e fogo balançando | só Fabric | CC BY-NC-ND 4.0 | Pede camada de compatibilidade no NeoForge. Descartado |
| **Windy** | Partículas de vento no ar, só no cliente | 1.1.1 | LGPL-3.0 | Leve. Pede a biblioteca YACL, que o pack já tem. 1,6 milhão de downloads. Em teste no pack w, rodada 32 |

Todas as linhas: LIDO NA PÁGINA.

### Proposta

1. **LocalizedWeather primeiro**. É o que mais se aproxima do pedido com menos peso: a tempestade passa a ter lugar, direção de chegada e direção de saída. Entrou na base na rodada 32 e voltou para o pack c na 33, por um travamento ao fechar o mundo (problema 35). O **Windy**, que põe o vento no ar, passou no pack w.
2. **Simple Clouds no computador do dono**. A nuvem que se forma antes da chuva é o forte dele, mas o custo é de placa de vídeo, e a máquina de teste não tem uma. O dono precisa ver com e sem shader. NÃO TESTEI.
3. **Project Atmosphere por último**, e só se os dois anteriores agradarem.
4. Os dois primeiros disputam o mesmo papel (tempo por lugar). Usar um de cada vez até saber qual fica. APOSTA.

### O que o teste mostrou (rodada 31, pack c)

- O servidor abriu com o LocalizedWeather, 32 mods. O cliente abriu e entrou no mundo nas cenas de chuva e de noite. Nenhum erro do mod no log. MEDIDO.
- Na cena de chuva as gotas do Weather Glass continuam aparecendo no vidro. MEDIDO, pela foto.
- A simulação roda no servidor, e a chuva da zona vale para o mundo: apaga fogo, enche caldeirão, assenta neve, e a pergunta "está chovendo aqui" é respondida pela zona. LIDO NO CÓDIGO (README e registro de mudanças do mod). Isso importa para o Cold Sweat, que molha o personagem por essa pergunta.
- O mod dirige o nível de chuva que o cliente enxerga. É esse valor que shader e mods de chuva leem. LIDO NO CÓDIGO.
- Num servidor, quem não tem o mod entra e vê céu limpo. LIDO NO CÓDIGO.
- O teste automático dura poucos segundos dentro do mundo. A frente chegando, o céu escurecendo de um lado e o trovão com direção só aparecem jogando. NÃO TESTEI.

### O que conferir no jogo

- Chuva no vidro, partícula de chuva e som de chuva seguem o tempo da zona ou o tempo global.
- Estações continuam trocando chuva por neve no frio.
- Cold Sweat continua molhando e esfriando o personagem só onde chove.
- Nuvens junto com o horizonte do Distant Horizons.

## 3. Biomas

### Como o gerador do pack escolhe bioma

- O UltraTerraForged não sorteia biomas por conta própria. Ele calcula temperatura e umidade de cada ponto, mais continente, erosão e relevo, e entrega esses valores à tabela de biomas do próprio jogo. LIDO NO CÓDIGO (`PresetNoiseRouterData`, tipo de mundo com `multi_noise`).
- Por isso a transição já segue o clima: deserto encosta em savana, floresta em taiga, taiga em tundra. Neve ao lado de deserto só aparece onde a montanha corta o clima.
- O relevo também segue o clima. O gerador tem dunas em deserto, vales glaciais no frio, planícies de sal, recifes de coral em mar quente. LIDO NO CÓDIGO (pasta `landform`).
- Ajustes de borda de bioma no preset: `biomeEdgeShape` (forma da borda), `biomeWarpScale` e `biomeWarpStrength` (quanto a fronteira ondula), `biomeSize` (tamanho das manchas). LIDO NO CÓDIGO.

### Lista de corte

- O tipo de mundo do UltraTerraForged usa a tabela pronta `minecraft:overworld`. LIDO NO CÓDIGO. O formato do jogo aceita, no mesmo lugar, uma lista escrita por extenso com cada bioma e sua faixa de clima. MEDIDO na régua 8, com o pack k.
- **Como ficou**: `ferramentas/biomas.py` pega a tabela que o próprio jogo emite (7.593 entradas, 53 biomas), troca cada bioma cortado pelo substituto da lista e grava o tipo de mundo. É o mesmo arquivo que declara a forma do mundo. Não pede mod. A lista fica em `packs/<pack>/corte-de-biomas.txt`.
- O Lithostitched, na versão para 1.21.1, não tem modificador de remover bioma. Tem de trocar clima, efeitos, criaturas e vegetação de um bioma. LIDO NO CÓDIGO.
- Mods de bioma baseados em TerraBlender montam a tabela por regiões e tendem a fugir desse controle. É motivo para deixá-los por último. APOSTA.
- **Quais biomas cortar é decisão do dono.** Ver a seção de decisões.

### Mods de bioma

| Mod | O que é | Dependência | Licença | Avaliação |
| --- | --- | --- | --- | --- |
| **Geophilic** 3.7 | Refaz a vegetação de quase todo bioma de terra do jogo: árvores caídas, clareiras, pedras, tocos, moitas, musgo. Sem bioma, bloco nem item novo | nenhuma | Todos os direitos reservados | Menor risco. A página diz que só mexe nos arquivos de bioma do jogo e convive com mods de terreno. Não muda a lista de biomas, então a lista de corte continua simples. Em teste no pack g, rodada 32 |
| Regions Unexplored 0.6.3 | Biomas novos com árvores e blocos próprios | Lithostitched | MIT | Candidato a biomas novos. Pede régua |
| Nature's Spirit 2.3.2 | Biomas novos com blocos próprios | Lithostitched | licença própria | Candidato. Pede régua |
| Terralith 2.6.2 | Quase 100 biomas só com blocos do jogo | Lithostitched | Stardust Labs | Refaz também o relevo. Pode brigar com o gerador do pack |
| Expanded Ecosphere 3.4.7 | Quase 200 biomas e todos os do jogo refeitos | Cristel Lib | CC BY-ND 4.0 | É gerador de mundo inteiro. Mesma dúvida |
| Biomes O' Plenty | Mais de 50 biomas | TerraBlender, GlitchCore | Todos os direitos reservados | Só beta para 1.21.1. TerraBlender |
| Oh The Biomes We've Gone | Mais de 50 biomas, muitos de fantasia | TerraBlender, CorgiLib, GeckoLib | Todos os direitos reservados | Foge do tom realista |
| Dynamic Trees 1.7.2 | Árvores que crescem e florestas que se espalham | nenhuma | MIT | Muda jogo e desempenho. Avaliar depois |

Todas as linhas: LIDO NA PÁGINA. O README do UltraTerraForged diz que mods de bioma, inclusive os de TerraBlender, têm seus biomas colocados no terreno dele. LIDO NO CÓDIGO. Nenhum foi medido aqui.

### Proposta

1. Medir o **Geophilic** na régua, no pack a. Ele não cria bioma, então nada muda na escolha de biomas nem no clima.
2. Depois da decisão do dono sobre a lista de corte, montar a lista de biomas e medir.
3. Só então medir **um** mod de biomas novos, em régua separada. O Regions Unexplored é o primeiro da fila por ser MIT.
4. Conforme a regra do repositório, nada disso entra com mundo em uso.

## 4. Horizonte desde o início

- O pack já tem o Distant Horizons 3.5.0 e o Chunksmith 5.2.2.
- O Chunksmith monta os dados de horizonte na mesma passada da pré-geração. Jogador que entra num servidor recebe o horizonte pronto sem ter andado pelo mundo. LIDO NA PÁGINA.
- Ele também sabe gerar só o horizonte: dentro de um raio os chunks são guardados, fora dele o chunk é gerado, vira horizonte e é descartado. LIDO NA PÁGINA.
- Hoje o pack pré-gera um raio de 768 blocos ao abrir um mundo novo. MEDIDO nas rodadas 28 a 30: o mundo abre, a espera no computador do dono não foi medida.
- **Com mundo finito, a proposta muda**: gerar o planeta inteiro uma vez, antes de jogar, com horizonte junto. Depois disso não existe mais geração de terreno durante o jogo, e o horizonte mostra o mundo todo desde o primeiro minuto. O custo é o da tabela de tamanhos.
- **Turbo for Distant Horizons** 1.8.0 (MIT, versão de 01/01/2027). Desenha o terreno distante direto do ruído do mundo, sem gerar chunk. Segundo o autor, o horizonte inteiro aparece cerca de 3 segundos depois de entrar num mundo novo e vai ganhando detalhe. Árvores e estruturas saem das regras e da seed do próprio jogo. LIDO NA PÁGINA.
  - Pede Distant Horizons 3.3.3 ou mais novo, e o README diz que 3.4 e 3.5 funcionam. O pack está com o 3.5.0. Isso fecha a dúvida do problema 3. LIDO NO CÓDIGO.
  - Conferido pelo autor com FreeTerraForged e ReTerraForged: From the Ashes, da mesma família do gerador do pack: alturas dentro de 4 blocos em 98% a 99% das colunas, sem desenhar a erosão. O UltraTerraForged não está na lista. LIDO NO CÓDIGO.
  - Mundo cujo terreno o mod não consegue ler fica com o Distant Horizons sozinho, e o mod avisa no chat. Por isso a experiência é segura. LIDO NO CÓDIGO.
  - Riachos do Streams Reflowing não saem do ruído. De longe eles não devem aparecer até o chunk de verdade existir. APOSTA.
  - Em teste no pack t, rodada 32.
- Dois aceleradores de geração citados no README do UltraTerraForged existem para 1.21.1 no CurseForge, ambos em beta: Bye Pregen (1,9 milhão de downloads) e Generator Accelerator 2 (32 mil). LIDO NA PÁGINA. NÃO TESTEI.
- O Distant Horizons SeedGen fica fora: o Exotic Worlds o declara não suportado.

## 5. Ordem proposta

1. Fechar a experiência do toro (rodada 31) e decidir forma e tamanho.
2. Fechar a experiência do tempo por zona (rodada 31) e levar ao pack a.
3. Régua do Geophilic.
4. Lista de corte de biomas, depois da decisão do dono.
5. Mundo final: tipo de mundo próprio com forma, tamanho, clima e lista de biomas num datapack só. Pré-geração inteira com horizonte.
6. Simple Clouds no computador do dono.

## 6. Decisões do dono

1. **Forma**. Toro (dá a volta nos dois sentidos) ou cilindro (só leste e oeste, com fim de mundo nos polos). Recomendação: toro.
2. **Tamanho**. Depende do arranjo de continentes (seção "Continentes"). Com sete continentes do tamanho de hoje o mundo teria perto de 36.000 blocos de lado. Com 16.384, os continentes ficam com menos da metade do tamanho. O dono pediu para não gerar mundo grande agora: a decisão fica para depois de ver os planetas de teste da rodada 34.
3. **Biomas a cortar**. DECIDIDO em 01/01/2027: ficam todos os do jogo. Corte só para bioma fantasioso de mod.
4. **Nuvens**. Ficar só com o tempo por zona ou testar também o Simple Clouds no computador do dono. Recomendação: testar, com e sem shader.
5. **Correntes marítimas**. Só clima de costa ou também empurrar barco. Recomendação: deixar para a etapa de mods próprios.

## Resultados medidos

### Planeta em toro (pack m, seed 11, 3.072 blocos de lado)

Gerado e medido inteiro duas vezes: na rodada 31 e na régua 8. Os dois resultados batem.

| Medida | Planeta em toro | Mundo aberto do pack a, mesma área |
| --- | --- | --- |
| Diferença de altura entre a borda norte e a borda sul | 0,8 bloco | 20,5 blocos |
| Diferença de altura entre a borda leste e a borda oeste | 1,0 bloco | 25,9 blocos |
| Diferença de altura entre duas linhas vizinhas no meio do mapa | 0,3 bloco | 0,3 bloco |
| Bioma diferente de um lado para o outro da emenda norte-sul | 5,8% das colunas | 100% |
| Bioma diferente de um lado para o outro da emenda leste-oeste | 8,3% das colunas | 94,3% |
| Bioma diferente entre duas linhas vizinhas no meio | 0,2% | 0,1% |

- **O mundo fecha.** O chão continua de uma borda para a outra. Na imagem do mapa repetido lado a lado os continentes atravessam a emenda inteiros. MEDIDO.
- **Existe uma costura fina de bioma.** Na emenda o bioma troca em 6% a 8% das colunas, contra 0,2% no resto do mapa. O relevo não quebra, mas a cor da grama ou o tipo de árvore pode mudar numa linha. Falta ver de perto, no jogo, se aparece. MEDIDO o número, NÃO TESTEI a aparência.
- **O pré-gerador funciona no toro.** O Chunksmith gerou os 36.864 chunks do planeta a partir do centro. Ritmo de 12,5 e 15,0 chunks por segundo nas duas passadas, contra 17,1 do pack a na mesma régua. Pasta de regiões com 365 MB. MEDIDO.
- **Clima.** A nota de calor por latitude mostra uma faixa fria, a cerca de um quarto do caminho a partir da borda norte, e calor na borda norte-sul e na metade sul. É uma onda por volta, como o código indicava. Mas neste tamanho as faixas saem tortas: há neve em mais de uma latitude e deserto em duas. O mod encolhe a escala do clima para caber num mundo pequeno, e o ruído pesa mais. MEDIDO.
- **Polos.** Com uma faixa fria e uma quente por volta, o desenho "frio nas pontas, quente no meio" sai pondo o centro do mapa na faixa quente. Neste planeta a faixa quente está na emenda norte-sul. Num mundo definitivo o ajuste é escolher onde fica o centro, ou deslocar a onda. APOSTA, a medir num mundo maior.
- **Água e rios.** 46% do planeta é água, 42% mar. O rio mais longo tem 793 blocos, e nenhuma meta de rio, campo ou travessia da régua foi atingida. O autor do mod avisa que mundo pequeno ganha rio menor. Este tamanho serviu para provar o mecanismo, não serve para jogar. MEDIDO.
- **Campo de cogumelos.** Ocupa 3,6% do planeta, numa mancha grande no meio do mar. É um argumento a favor de cortá-lo. MEDIDO.
- **Cliente.** O jogo abriu e entrou num mundo com o mod. Na rodada 31 o teste estourou o limite de tempo sem queda. NÃO TESTEI a travessia da emenda andando nem o horizonte do Distant Horizons por cima da emenda.

### Lista de corte de biomas (pack k contra pack a, seed 11, mesma área)

| Bioma | Pack a | Pack k |
| --- | --- | --- |
| Bosque de cerejeiras (`cherry_grove`) | 0,55% | 0 |
| Campina (`meadow`), o substituto | 1,00% | 1,55% |
| Ermo erodido (`eroded_badlands`) | 3,21% | 0 |
| Ermo (`badlands`), o substituto | 2,51% | 5,73% |

- O substituto ocupou exatamente o lugar do cortado. Todos os outros biomas ficaram iguais, com diferença abaixo de 0,01 ponto. MEDIDO.
- Rio mais longo, campo, travessia e água ficaram idênticos nos dois packs. O corte não mexe no relevo. MEDIDO.
- Os outros três cortes da lista de prova (campo de cogumelos, picos de gelo, selva de bambu) não existiam nesta área, então não foram postos à prova aqui.

### Clima vivo, vento, horizonte e vegetação (rodadas 31 e 32)

| Experiência | Resultado |
| --- | --- |
| LocalizedWeather (pack c) | Servidor, cena de chuva e cena de noite passaram na rodada 31. Na rodada 32, dentro do pack a, servidor, cliente e cena de noite passaram, e a cena de chuva travou ao fechar o mundo. Uma falha em cinco entradas. Voltou para o pack c |
| Windy (pack w) | O cliente abriu e entrou no mundo |
| Turbo for Distant Horizons (pack t) | O cliente abriu e entrou no mundo com o Distant Horizons 3.5.0 e o terreno do pack. A parte do chat que a foto mostra não tem o aviso de terreno ilegível. Se o horizonte saiu certo, NÃO TESTEI |
| Geophilic 3.8 (pack g) | Régua 9, três seeds contra o pack a: rio, campo, travessia, vilas e relevo idênticos. A vegetação muda de fato: cerca de um terço do mapa visto de cima fica diferente. A pré-geração cai de 16,7 para 15,2 chunks por segundo e a pasta de regiões cresce 10% |

### O que o computador do dono ainda precisa mostrar

- A emenda vista de perto e atravessada a pé.
- A frente de chuva chegando, o céu escurecendo de um lado, o vento.
- O horizonte com o Turbo, com e sem pré-geração.
- O tempo de pré-geração num computador de jogo.
