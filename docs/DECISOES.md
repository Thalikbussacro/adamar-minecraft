# Decisões

## 02/01/2027. Núcleo WorldGenesis 0.3.2

Selecionar primeiro candidato de qualidade entre três ensaios pareados; manter ponte UltraTerraForged 0.3.1 e formato WGA3, incrementar versão de mundo para 2. Não mudar critérios de aprovação. Atlas entregue deve ser idêntico ao exportado pela prévia. Nenhum mod de terceiros novo. Não promover à main.

## 02/01/2027. WorldGenesis experimental

Usar [WorldGenesis 0.3.1](../packs/worldgenesis/README.md), código próprio com direitos reservados conforme neoforge.mods.toml. Manter [UltraTerraForged 1.0.5](https://github.com/Pandaismyname1/ultraterraforged/blob/1.0.5+1.21.1/LICENSE) como dependência MIT, sem incorporar suas classes. Testar o atlas e o início da busca de spawn na origem sem alterar o preset de a.


Uma entrada por decisão, da mais nova para a mais antiga.

## 01/01/2027. Continentes: só parâmetro por agora, e pausa

- **Decisão do dono** (21h45): seguir o caminho 1 do `docs/MUNDO_VIVO.md`, seção "Caminhos para o desenho natural". O arranjo dos continentes sai só de parâmetro do preset: três por três células, um quarto pulado, variação de tamanho e desvio no máximo, com a seed escolhida pelo mapa.
- **Pausa**: o trabalho de mundo para aqui. O dono vai rodar o pack a no computador dele.
- **O que ficou rodando e não foi lido**: a rodada 35 (commit `8a6d27a`), com o planeta n5 em três seeds, o n6 e o planeta de referência com o Tectonic. Os relatórios ficam no ramo `ci-relatorios`, na pasta desse commit.
- **Ao retomar**: ler a rodada 35, escolher arranjo e seed com o dono, e só então falar de tamanho de mundo. O caminho 2 (código próprio para o desenho dos continentes) fica anotado para a etapa de código.

## 01/01/2027. Decisões do dono: biomas, continentes e mundo grande

- **Biomas**: ficam todos os do jogo, cerejeiras incluídas. São biomas que existem na vida real. Corte só para bioma fantasioso, se algum mod trouxer. Decisão do dono às 20h20.
  - O mecanismo de corte (`ferramentas/biomas.py`) fica guardado, provado na régua 8. O pack k, que só existia para a prova, sai.
- **Continentes**: o mundo deve ter cerca de sete continentes, de tamanhos diferentes, num arranjo que não pareça artificial. Nada de mapa cheio de ilhas do mesmo tamanho. Depois disso o mundo dá a volta.
- **Mundo grande**: não gerar agora. A medição do planeta de 8.192 blocos fica suspensa.
- **Efeito**: a pesquisa de continentes está em `docs/MUNDO_VIVO.md`, seção "Continentes". A rodada 34 gera quatro planetas pequenos, da mesma seed, com arranjos diferentes, só para ver a disposição das massas de terra.

## 01/01/2027. Clima vivo volta para o pack c

- **Decisão**: o LocalizedWeather sai da base e volta a ser experiência, no pack c. O pack a fica como estava antes da rodada 32.
- **Motivo**: na rodada 32, a cena de chuva do pack a com o mod travou ao fechar o mundo. O log para em "Saving worlds" e o teste só terminou pelo limite de tempo. As outras quatro entradas no mundo com o mod (duas na rodada 31, duas na 32) fecharam bem. Uma em cinco é demais para o pack que o dono vai abrir pela primeira vez.
- **Causa**: não achada. Pode ser o mod gravando o tempo das regiões na saída, pode ser coincidência. A rodada 33 repete a entrada no mundo três vezes no pack c e quatro no pack a para separar as duas coisas.
- **Para o dono ver o clima vivo**: abrir o pack c numa segunda instância, num mundo de teste. `docs/JOGAR.md`, seção "Pack c".

## 01/01/2027. Clima vivo entra na base (camada c15-clima-vivo)

- **Decisão**: o LocalizedWeather 1.4.3 (<https://modrinth.com/mod/localizedweather>, MIT) sai da experiência e entra na base, valendo para os packs a e b. O pack c deixa de existir. O Windy 1.1.1 (<https://modrinth.com/mod/windy>, LGPL-3.0, só no cliente), que põe partículas de vento no ar, é testado ao lado no pack w (camada `c15b-vento`) e entra na base se passar.
- **Motivo**: pedido do dono, e o pack c passou nos três testes da rodada 31 (servidor, cena de chuva, cena de noite). O código mostra que a chuva da zona vale no servidor e que o mod entrega ao cliente o nível de chuva que shader e mods de chuva leem.
- **O que muda para quem joga**: `/weather rain` e `/weather thunder` passam a valer só para a região onde o jogador está. `/localweather` mostra o tempo do lugar.
- **NÃO TESTEI**: a frente de chuva vista de longe, a convivência com estações e com a temperatura do corpo durante jogo de verdade.
- **Como desfazer**: tirar a linha `c15-clima-vivo` de `packs/base/ordem.txt`. O mundo não é afetado.

## 01/01/2027. Experiência do horizonte pelo ruído: Turbo for Distant Horizons no pack t (camada c3b-turbo)

- **Decisão**: abrir o pack t, igual ao pack a mais o Turbo for Distant Horizons 1.8.0 (<https://modrinth.com/mod/turbo-for-distant-horizons>), só no cliente. É experiência.
- **Motivo**: o dono pediu horizonte funcionando desde o início. O mod desenha o terreno distante direto do ruído do mundo, sem gerar chunk. Se funcionar com o terreno do pack, o horizonte aparece em segundos em vez de depender da pré-geração.
- **Licença**: MIT, lida na página do Modrinth e no repositório.
- **Risco anotado**: o UltraTerraForged não está na lista conferida pelo autor. Se o mod não ler o terreno, ele avisa no chat e não faz nada.
- **Situação**: em teste na rodada 32.

## 01/01/2027. Experiência da vegetação refeita: Geophilic no pack g (camada c16-vegetacao)

- **Decisão**: abrir o pack g, igual ao pack a mais o Geophilic 3.7 (<https://modrinth.com/mod/geophilic>). É experiência.
- **Motivo**: o dono pediu biomas realistas. O Geophilic refaz a vegetação dos biomas do jogo sem criar bioma nem bloco, então não mexe na escolha de biomas nem na lista de corte.
- **Licença**: todos os direitos reservados, lida na página do Modrinth. O pack só aponta para a página.
- **Regra**: mexe no que nasce em chunk novo. Não entra nem sai com mundo em uso.
- **Situação**: em teste na rodada 32, com a mesma seed e a mesma área da régua 8, para comparar com o pack a.

## 01/01/2027. Lista de corte de biomas pelo tipo de mundo (pack k)

- **Decisão**: o corte de biomas é feito pela tabela de biomas do tipo de mundo, sem mod. `ferramentas/biomas.py` pega a tabela que o próprio jogo emite, troca cada bioma cortado pelo substituto e grava o tipo de mundo. A lista fica em `packs/<pack>/corte-de-biomas.txt`.
- **Motivo**: o gerador do pack usa a tabela de biomas do jogo, e o formato aceita a tabela por extenso. O substituto herda a faixa de clima do cortado, então a transição entre biomas continua seguindo o clima.
- **Lista usada na prova** (pack k): campo de cogumelos, picos de gelo, bosque de cerejeiras, selva de bambu e ermo erodido. É ponto de partida. A lista definitiva é decisão do dono.
- **Situação**: em medição na régua 8. O pack k só existe para essa prova.

## 01/01/2027. Direção do dono: primeiro o mundo, depois o conteúdo

- **Decisão do dono** (17h56): os mods citados por ele eram exemplos. O foco passa a ser terreno, chunks e horizonte desde o início, biomas realistas com lista de corte, clima vivo e mundo finito que dá a volta, com polos frios e meio quente. Mods de criaturas, armas e estruturas ficam para depois, porque vão precisar de adaptação ao cenário. Conteúdo não canônico fica por último.
- **Efeito**: a pesquisa e a proposta estão em `docs/MUNDO_VIVO.md` (mundo, clima, biomas, horizonte) e em `docs/ADAPTACAO.md` (como adaptar mods às regras do cenário). As listas de armas, ofícios e estruturas do `docs/AMBIENTACAO.md` seguem guardadas.

## 01/01/2027. Experiência do mundo redondo: Exotic Worlds no pack m (camada c14-mundo-redondo)

- **Decisão**: abrir o pack m, igual ao pack a mais o Exotic Worlds 1.7.9+mc1.21.1 (<https://modrinth.com/mod/exotic-worlds>), num toro de 3.072 blocos de lado. É experiência. O pack a não muda.
- **Motivo**: o dono pediu mundo finito em que andar para frente leva ao outro lado. Foi o único mod achado que faz isso, e o autor declara suporte ao UltraTerraForged e ao Distant Horizons, e suporte parcial ao Streams Reflowing.
- **Licença**: PolyForm Shield 1.0.0, lida na página do Modrinth e no repositório. O pack só aponta para a página.
- **Como a forma é declarada**: por um datapack de tipo de mundo, em `packs/m/datapacks-do-mundo/`, que repete o tipo de mundo do UltraTerraForged e acrescenta a forma. O teste de servidor põe o datapack no mundo antes da criação.
- **Risco anotado**: mod novo, com cerca de 5 mil downloads. A forma do mundo não pode ser trocada depois de criado.
- **Situação**: em teste na rodada 31. Resultado em `docs/MUNDO_VIVO.md`.

## 01/01/2027. Experiência do clima vivo: LocalizedWeather no pack c (camada c15-clima-vivo)

- **Decisão**: abrir o pack c, igual ao pack a mais o LocalizedWeather 1.4.3+1.21.1-neoforge (<https://modrinth.com/mod/localizedweather>). É experiência. O pack a não muda.
- **Motivo**: o dono pediu ver a chuva chegando, a nuvem se formando e o vento. O mod troca o tempo global por zonas de 256 blocos, com tempestade que anda com o vento e é vista de longe. É o candidato mais leve entre os lidos.
- **Licença**: MIT, lida na página do Modrinth.
- **O que observar**: convivência com Weather Glass, Particle Rain, Cool Rain, Serene Seasons e Cold Sweat, que hoje leem o tempo global.
- **Situação**: em teste na rodada 31.

## 01/01/2027. Streams Reflowing no pack a (camada c2d-riachos)

- **Decisão**: o pack a passa a ter o Streams Reflowing 2.17.5 (<https://modrinth.com/mod/streams-reflowing>), com a configuração de fábrica.
- **Motivo**: o dono citou o mod, e já tinha pedido riachos além dos rios grandes quando escolheu o gerador. O UltraTerraForged faz os rios grandes. O Streams Reflowing acrescenta riachos que descem o relevo até o rio, lagos em várias alturas e correnteza.
- **O que foi medido** (régua 7, pack a contra pack a com o mod, seeds 11 a 20, 3.072 blocos de lado): nenhum erro do mod. Relevo, campo e rios grandes iguais. Água doce sobe de 1,0 a 2,1 pontos da área. O cliente de teste entra no mundo.
- **Custo**: a criação do mundo passa de menos de um minuto para 4 a 8 minutos no executor do teste. A pré-geração cai de cerca de 22 para 18 chunks por segundo. Num computador de jogo, NÃO TESTEI.
- **Licença**: todos os direitos reservados. O autor autoriza o uso em qualquer modpack. O pack só aponta para a página.
- **Regra que vale daqui em diante**: o mod mexe no terreno de chunk novo. Tirar ou atualizar com mundo em uso deixa emenda entre a parte antiga e a nova.
- **Como desfazer**: tirar a linha `c2d-riachos` de `packs/a/ordem.txt`. Vale para mundo novo.
- **Pré-geração inicial**: raio de 768 blocos, no lugar de 1.024, para a primeira entrada não ficar longa demais.

## 01/01/2027. Ambientação: os pequenos detalhes (camadas c7 a c13)

Pedido do dono: deixar armas e ofícios para depois e pesquisar a fundo mods de ambientação. A pesquisa inteira, com o que ficou de fora e por quê, está em `docs/AMBIENTACAO.md`. Licenças lidas na plataforma pela montagem automática.

| Camada | Mod | Versão | Licença | Para quê | Página |
| --- | --- | --- | --- | --- | --- |
| c7-som | AmbientSounds | 6.4.1 | LGPL-3.0 | Som de fundo por bioma, hora e altura | <https://modrinth.com/mod/ambientsounds> |
| c7-som | Sound Physics Remastered | 1.5.5 (beta) | GPL-3.0 | Eco em caverna e som abafado atrás de parede | <https://modrinth.com/mod/sound-physics-remastered> |
| c7-som | The Sound of Walking | 2.1.0 | MIT | Passos por tipo de chão | <https://modrinth.com/mod/the-sound-of-walking> |
| c7-som | Cool Rain Reforged | 1.0.2 | Todos os direitos reservados | Som da chuva conforme o bloco | <https://modrinth.com/mod/cool-rain-reforged> |
| c8-ar | Weather Glass | 0.6.3 | MIT no Modrinth, "Custom" no CurseForge | Chuva, neve e geada no vidro. Citado pelo dono | <https://www.curseforge.com/minecraft/mc-mods/weather-glass> |
| c8-ar | Particle Rain | 4.0.5 | MIT | Chuva e neve em partículas, com vento | <https://modrinth.com/mod/particle-rain> |
| c8-ar | Particular Reforged | 1.6.3 | LGPL-3.0 | Respingo, cascata, vagalume, folha caindo, bafo no frio, brasa, arco-íris | <https://modrinth.com/mod/particular-reforged> |
| c8-ar | Wakes Reforged | 1.4.2 | GPL-3.0 | Esteira de quem nada ou navega | <https://modrinth.com/mod/wakes-reforged> |
| c8-ar | Cosy Critters & Creepy Crawlies | 0.3.3 | MIT | Pássaros, mariposas e aranhinhas de enfeite | <https://modrinth.com/mod/cosy-critters> |
| c8-ar | Footsteps Trail | 1.5.6 | Todos os direitos reservados | Pegadas que somem | <https://modrinth.com/mod/footsteps-trail> |
| c9-luz | Sodium Dynamic Lights | 2.0.2 | MIT | Tocha e lanterna na mão iluminam em volta | <https://modrinth.com/mod/sodium-dynamic-lights> |
| c9-luz | True Darkness Biomes | 1.1 | LGPL-3.0 | Noite e caverna escuras de verdade | <https://modrinth.com/mod/true-darkness-biomes> |
| c9-luz | Firelight | 1.0.4 | MIT | Luz de chama que tremula | <https://modrinth.com/mod/firelight> |
| c9-luz | Swinging Lanterns & More | 2.3.0 | Todos os direitos reservados | Lanterna, sino, placa e estandarte balançam | <https://modrinth.com/mod/swinging-lanterns> |
| c9-luz | Stellar View | 0.5.3 | CC BY-NC-SA 4.0 | Céu noturno com Via Láctea e estrela cadente | <https://modrinth.com/mod/stellarview> |
| c10-corpo | First-person Model | 2.8.0 | MIT | Corpo visível em primeira pessoa | <https://modrinth.com/mod/first-person-model> |
| c10-corpo | Not Enough Animations | 1.12.8 | Licença protetiva do autor | Exigido pelo First-person Model. Gestos na terceira pessoa | <https://modrinth.com/mod/not-enough-animations> |
| c10-corpo | Camera Overhaul | 2.1.2 | GPL-3.0 | Câmera que inclina de leve | <https://modrinth.com/mod/cameraoverhaul> |
| c10-corpo | 3D Skin Layers | 1.12.0 | Licença protetiva do autor | Camada externa da skin em relevo | <https://modrinth.com/mod/3dskinlayers> |
| c10-corpo | Munch | 1.0.6 | MIT | Comida que some a cada mordida | <https://modrinth.com/mod/munch> |
| c10-corpo | Entity Model Features e Entity Texture Features | 3.3.17 e 7.2.11 | LGPL-3.0 | Base para o pacote de animação | <https://modrinth.com/mod/entity-model-features> |
| c10-corpo | Fresh Animations (pacote de recursos) | 1.11.3 | Termos de uso do autor | Animais e criaturas com animação mais viva | <https://modrinth.com/resourcepack/fresh-animations> |
| c11-mundo-vivo | Snow Under Trees | 1.7 | MIT | Neve debaixo das árvores | <https://modrinth.com/mod/snow-under-trees> |
| c11-mundo-vivo | Sit | 1.4 | MIT | Sentar em degrau e laje | <https://modrinth.com/mod/bl4cks-sit> |
| c12-shader | Iris | 1.8.14-beta.1 | LGPL-3.0 | Carrega shader. Vem desligado | <https://modrinth.com/mod/iris> |
| c12-shader | Complementary Reimagined (shader) | r5.10.1 | Licença própria | Shader no estilo do jogo. Vem desligado | <https://modrinth.com/shader/complementary-reimagined> |
| c13-folhas | Rustling Leaves | 2.9.4 | MIT | Folhas com física: caem, juntam no chão, boiam, voam com a rajada | <https://modrinth.com/mod/rustling-leaves> |

Bibliotecas que vieram junto, por exigência dos mods acima: YetAnotherConfigLib (The Sound of Walking), Sodium Options API e TxniLib (Sodium Dynamic Lights), Cloth Config (Camera Overhaul).

- **Origem do Weather Glass**: CurseForge, porque no Modrinth o mod parou na 0.4.0. O pack de conferência `p` mostrou, num Windows limpo, que o instalador baixa o arquivo sozinho.
- **Licenças fechadas, não comerciais ou com termos próprios** (Cool Rain Reforged, Footsteps Trail, Swinging Lanterns, Stellar View, Not Enough Animations, 3D Skin Layers, Fresh Animations, Complementary): o pack só aponta para a página. Nenhum arquivo nem código deles vai para o repositório ou para mod do projeto.
- **Subtle Effects ficou de fora**: os termos do autor proíbem que ferramenta de IA leia o projeto. Este pack é montado por agente de IA. Só entra por decisão do dono, e sem ajuste feito pelo agente.
- **Um mod por efeito**: chuva é do Particle Rain, folha é do Rustling Leaves, vagalume é do Particular, passos são do The Sound of Walking. No Particular ficaram desligadas a ondinha de chuva e a folha caindo (`comum/config/particular-common.toml`).
- **Shader desligado de fábrica**: ligar é escolha do dono, pela tecla K. Pesa na placa de vídeo e troca o escuro, o céu e as nuvens pelos do shader.
- **Opções de fábrica**: o arquivo `comum/config/yosbr/options.txt` passou a ter a linha `version:3955`. Sem ela o jogo ignorava o arquivo inteiro, teclas incluídas (problema 19). O que sobrepunha ficou de fora, com o motivo, em `docs/AMBIENTACAO.md`.

## 01/01/2027. Ferramentas novas do teste automático

- **Sonda de mods** (`ferramentas/sonda.py`): consulta as plataformas sem mexer no pack. Motivo: o ambiente do agente não alcança Modrinth nem CurseForge, e gastar uma rodada para descobrir que um identificador não existe custa minutos.
- **Fotos de tela e cenas** (`ferramentas/ci/fotografar.sh`, `ferramentas/ci/cenas/`): o teste de cliente fotografa o jogo. Cenas de dia, noite e chuva são preparadas por um mod só de dados que existe apenas no teste. Motivo: ambientação é visual, e sem foto o teste só dizia que o jogo abriu.
- **Configuração de fábrica guardada** (`ferramentas/ci/guardar-config.sh`): o relatório traz a pasta `config` que os mods gravam. Motivo: ajustar sem adivinhar nome de opção.
- **Teste de instalação em Windows** (fluxo `instalação em Windows`): roda o comando do `docs/JOGAR.md` num Windows limpo.
- **Montagem declarativa**: linha que sai de uma camada leva o mod embora. Motivo: trocar a origem de um mod exigia apagar arquivo à mão.

## 01/01/2027. Segundo lote da etapa 7: campo e comida (camada c6)

| Mod | Versão | Licença | Para quê | Página |
| --- | --- | --- | --- | --- |
| GlitchCore | 2.1.0.2 | Todos os direitos reservados | Biblioteca que o Serene Seasons exige | <https://modrinth.com/mod/glitchcore> |
| Serene Seasons | 10.1.0.9 | Todos os direitos reservados | Estações do ano, com efeito no clima e no plantio | <https://modrinth.com/mod/serene-seasons> |
| Farmer's Delight | 1.3.5 | MIT | Cozinha, colheita e comida com etapas | <https://modrinth.com/mod/farmers-delight> |
| Spoiled | 6.3.0 | MIT | Comida que estraga com o tempo | <https://modrinth.com/mod/spoiled> |

- **Licença fechada**: GlitchCore e Serene Seasons não podem ser redistribuídos nem alterados. O pack só aponta para a página deles, e o jogador baixa de lá. Nenhum código deles pode ir para mod do projeto.
- **Ainda de fora**: plantio com genética (AgriCraft ReReloaded não está no Modrinth) e pesca (candidatos listados na rodada 20, sem escolha).

## 01/01/2027. Primeiro lote de sobrevivência (camada c5)

- **Pedido do dono**: adiantar a entrada de mods enquanto a validação de terreno rodava.
- **Mods**, todos pelo Modrinth, com a licença como aparece na página do projeto:

| Mod | Versão | Licença | Para quê | Página |
| --- | --- | --- | --- | --- |
| Cold Sweat | 2.4.5 | GPL-3.0-or-later | Temperatura do corpo, roupa e isolamento | <https://modrinth.com/mod/cold-sweat> |
| Thirst Was Taken | 2.1.5 | MIT | Sede, água limpa e suja, cantil | <https://modrinth.com/mod/thirst-was-taken> |
| First Aid New | 1.3.8 | GPL-3.0-only | Vida por parte do corpo, ferimento e remédio | <https://modrinth.com/mod/first-aid-new> |
| Survivalist Essentials | 6.3.1.5 | MIT | Começo de jogo com pedra lascada e ferramenta improvisada | <https://modrinth.com/mod/survivalist-essentials> |

- **Versão estável por padrão**: a montagem passou a escolher a versão estável mais nova. Na primeira tentativa o Cold Sweat tinha entrado na beta 2.5.
- **Sede**: fica o Thirst Was Taken 2.1.5, porque é o mod de sede que o painel do DayZ Inventory reconhece. O Cold Sweat pede a versão 3.0.0 para ligar a integração dele, então frio e calor ainda não mexem na sede (problema 17).
- **First Aid New**: mostra um aviso de tela cheia na primeira entrada de cada jogador num mundo. Fica para o dono dizer se incomoda (problema 16).
- **Tocha que apaga**: sem mod escolhido. A busca só trouxe um mod de licença fechada.

## 01/01/2027. Preset de terreno do projeto

- **Decisão**: o pack a passa a levar o preset "Adamar", que é o preset de fábrica do UltraTerraForged com sete mudanças: leito do rio principal 20, vale 56, profundidade do leito 7, leito do afluente 8, vale do afluente 24, corte de até 80 blocos e nenhum continente pulado.
- **Motivo**: o dono pediu riacho, rio médio e rio largo. Nas réguas 4 e 5, essa foi a combinação com o rio mais largo e o maior curso contínuo. O corte fundo é o que impede a água de subir com o terreno. Zerar os continentes pulados tira o nascimento no meio do oceano.
- **Alternativa guardada**: variante `a5` (leito 16, vale 44, corte 64), com rio um pouco mais estreito. Está em `presets/historico.json`.
- **Consequência**: os packs a2 a a7 saíram do repositório. O pack b continua como reserva e o pack base como controle.
- **Pré-geração de entrada**: raio de 1.024 blocos, tudo gravado em disco, no lugar de 2.048 com horizonte só de LOD. A espera da primeira entrada fica menor (problema 6).

## 01/01/2027. World Preview sai dos packs com UltraTerraForged

- **Decisão**: tirar o World Preview (Unofficial Port) dos packs a, a2, a3 e a4. Ele fica no pack b.
- **Motivo**: o UltraTerraForged já traz a prévia do mundo na tela de criar mundo. Com os dois juntos, o cliente registrava uma exceção do NeoForge a cada recarga de dados da prévia (problema 9). O World Preview tinha entrado como instrumento de medida, e a régua automática tomou esse lugar.
- **Como**: apagar `mods/world-preview-fork.pw.toml` de cada pack, tirar a linha da camada `c2a` e do registro de linhas aplicadas.

## 01/01/2027. Configuração da etapa 4: coleta, inventário e teclas

- **Decisão**: entregar pela pasta `comum/` a coleta manual do ItemPhysic, o tamanho de item do DayZ Inventory e três teclas pelo YOSBR: inventário em Tab, coleta em E, lista de jogadores em P.
- **Motivo**: é o contrato de teclas do plano (Tab abre o inventário com a vizinhança, E coleta o item sob a mira). A lista de jogadores sai de Tab. P estava livre. Qualquer uma das três pode ser trocada pelo dono.
- **Lido no código**: o DayZ Inventory já desliga a coleta ao andar por cima (`autoPickup=false` é o padrão) e troca a tela de inventário. A tecla de coleta do ItemPhysic se chama `key.pickup.item` e vem sem tecla. O CreativeCore aceita arquivo de configuração parcial: o que não está no arquivo fica no padrão.
- **Ponto frágil conhecido**: a coleta por tecla do ItemPhysic põe o item direto no inventário, sem consultar o tamanho de item do DayZ Inventory. O DayZ Inventory devolve ao chão o item que não cabe. NÃO TESTEI dentro do jogo.

## 01/01/2027. Gerador de terreno: UltraTerraForged

- **Decisão do dono**: o pack a (UltraTerraForged) vira a base do terreno. O pack b (Tectonic com Dynamic Waters) fica de reserva. O pack base continua como controle.
- **Pedido do dono junto com a decisão**: os rios precisam ser variados. Riacho, rio médio e rio largo e grande, "normal", e não só o rio fino em cânion da configuração de fábrica.
- **Base da decisão**: régua 3 (`docs/REGUA.md`). O pack a atingiu campo longo em 8 de 10 seeds, tem 9% de mar em volta do nascimento contra 56% do pack b, gera 1,6 vez mais rápido, é um mod só, de licença MIT, e traz a prévia na tela de criar mundo. O pack b tem rios melhores de fábrica: mais largos e com mais desnível.
- **Consequência**: afinar os rios do UltraTerraForged num preset do projeto e medir de novo. As opções ficam em `rivers` no preset: largura do leito e da margem dos rios principais e dos afluentes, quantidade de rios, profundidade máxima do cânion, lagos.
- **Mod**: UltraTerraForged 1.0.5, <https://github.com/Pandaismyname1/ultraterraforged>, licença MIT lida no arquivo LICENSE do repositório. Ainda sem página no Modrinth (problema 7).

## 01/01/2027. Régua de mundo automática

- **Decisão**: a comparação de geradores da etapa 2 roda no GitHub Actions, num fluxo próprio (`régua de mundo`), pedido por `regua/pedido.txt`. Cada mundo é medido por `ferramentas/mapa.py`, sem abrir o jogo.
- **Motivo**: o plano previa seguir rio em modo espectador e traçar reta à mão, em dez seeds e três variantes. Medir pelos arquivos do mundo dá o mesmo número para todos e não ocupa o dono.
- **Como as metas viraram medida**: está em `docs/REGUA.md`, com cada definição. Rio longo, campo longo e travessia são automáticos (60 dos 100 pontos). Relevo e fidelidade da prévia continuam com o dono. Desempenho é medido, mas só vira ponto quando houver piso.
- **Mundo guardado**: a leitura de cada mundo fica guardada no GitHub. Mudar a medição não obriga a gerar de novo.
- **Limite**: a régua orienta. A escolha do gerador é do dono, olhando os mapas e depois o jogo.

## 01/01/2027. Três packs lado a lado, em vez de ramos

- **Decisão**: os geradores de terreno são comparados em três packs na mesma árvore: `packs/base`, `packs/a` e `packs/b`. As camadas comuns são compartilhadas.
- **Motivo**: o plano falava em um ramo por variante. Como a montagem grava metadados de volta no repositório, ramos paralelos dariam conflito a cada junção. Packs lado a lado rodam na mesma rodada e ficam sempre iguais no que é comum.
- **Efeito**: uma rodada testa os três. A diferença entre o resultado de `base` e o de uma variante aponta direto para a camada de terreno.

## 01/01/2027. Distant Horizons só no cliente

- **Decisão**: com o Chunksmith no pack, o Distant Horizons fica marcado como mod só de cliente.
- **Motivo**: aviso do próprio Chunksmith no log do servidor, na rodada 2. Ele monta os dados de horizonte no servidor e entrega ao cliente de cada jogador.
- **Fonte**: log do servidor de teste e código do Chunksmith (GPL-3.0).

## 01/01/2027. Pré-geração ao abrir o mundo

- **Decisão**: o pack entrega o Chunksmith com pré-geração ligada ao abrir um mundo novo, raio de 2.048 blocos e horizonte a partir de 1.024.
- **Motivo**: o padrão do mod é 4.096 blocos, cerca de 205 mil chunks, grande demais para uma primeira entrada. O pedido do dono é pré-gerar só o começo.
- **Situação**: ponto de partida. NÃO TESTEI o tempo. Ajustar no computador do dono.

## 01/01/2027. Montagem e teste pelo GitHub Actions

- **Decisão**: a parte de rede da montagem (conferir, baixar e abrir o jogo em teste) roda no GitHub Actions.
- **Motivo**: o ambiente de nuvem do agente não alcança Modrinth, CurseForge, o Maven do NeoForge nem os servidores da Mojang. O computador do dono não fica ligado o tempo todo.
- **Ferramentas reaproveitadas**: packwiz e packwiz-installer (MIT), imagem `itzg/minecraft-server` para o servidor, ação `headlesshq/mc-runtime-test` (MIT) para o cliente.
- **Limite**: o teste automático só prova que o pack abre e carrega um mundo. Aparência, FPS, menus e cenas dependem de placa de vídeo e são conferidos no computador do dono.

## 01/01/2027. Base

- **Decisão**: Minecraft 1.21.1, NeoForge 21.1.x, Java 21.
- **Motivo**: seção 4 do documento de pesquisa. É consenso dos quatro documentos comparados.
