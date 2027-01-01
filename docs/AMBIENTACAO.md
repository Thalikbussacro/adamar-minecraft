# Ambientação: pesquisa e escolha de mods

Atualização de 01/01/2027, 18h: o dono esclareceu que os mods citados eram exemplos e mudou o foco para o mundo. Clima, nuvens, vento, biomas e mundo que dá a volta estão em `docs/MUNDO_VIVO.md`. A adaptação de estruturas, criaturas e itens ao cenário está em `docs/ADAPTACAO.md`.

Pedido do dono em 01/01/2027: pesquisar a fundo mods de ambientação, os pequenos detalhes que somam, e deixar armas e ofícios para depois. Dois mods foram citados por ele: Weather Glass e Streams Reflowing.

Este documento guarda a pesquisa inteira: o que entrou, o que espera teste ou decisão, e o que foi descartado, com o motivo. A situação de cada camada fica em `docs/ESTADO.md`.

## Como a pesquisa foi feita

- **Sonda de mods** (`ferramentas/sonda.py`, fluxo `sonda de mods`): consulta o Modrinth, o GitHub e o CurseForge pelo GitHub Actions, sem mexer no pack. Cada ficha traz licença, lado (cliente ou servidor), versões para 1.21.1 NeoForge e dependências, lidas na fonte.
- **Quatro sondas em 01/01/2027**. As três primeiras fizeram 83 buscas por termo (som, partícula, chuva, neve, névoa, céu, luz, água, bicho, corpo, câmera, casa) e 151 fichas de projeto. Ao todo, 413 projetos diferentes passaram pela triagem. A quarta leu o texto das páginas dos escolhidos, para conferir funções, opções e avisos de convivência.
- **Busca na internet** para achar os dois mods citados e listas de packs de imersão para 1.21.1 NeoForge.
- O que não saiu de fonte lida está marcado como A CONFERIR.

## Critérios de escolha

1. Detalhe pequeno, que não muda regra de jogo. O que muda regra fica numa lista à parte, para decisão do dono.
2. Um mod por efeito. Nada de chuva em dobro, folha em dobro ou vagalume em dobro.
3. Visual coerente com o jogo e com um cenário medieval de pouca magia.
4. Preferência por mod que roda só no cliente, tem licença aberta, foi atualizado em 2026 e tem versão estável para 1.21.1 NeoForge.
5. Nada entra sem abrir em servidor e em cliente de teste. O que o teste não vê fica como NÃO TESTEI até o dono olhar.

## Os dois mods citados pelo dono

| Mod | O que faz | Onde está | Licença | Situação |
| --- | --- | --- | --- | --- |
| **Weather Glass** | Chuva, neve e geada nas janelas: gota que escorre no vidro, floco que gruda, geada que cresce das bordas, bafo no vidro gelado. Pixel art. Só cliente | CurseForge (0.6.3, de 25/12/2026) e Modrinth (0.4.0, de 24/10/2026) | MIT no Modrinth, "Custom" no CurseForge | No pack a, camada `c8-ar`, versão 0.6.3. As gotas e a geada no vidro aparecem nas fotos do teste |
| **Streams Reflowing** | Riachos que seguem o relevo, descem, formam lagos e chegam ao rio ou ao mar, sobre qualquer gerador de terreno. Faz a água continuar correndo por cima de bloco de água parada, o que dá corredeira e queda | Modrinth, 2.17.5 estável (há 3.0.0 em pré-lançamento) | Todos os direitos reservados | No pack a, camada `c2d-riachos`. Medido pela régua 7 antes de entrar |

Notas lidas nas páginas:

- **Weather Glass**: autor duffopuffo. Sem dependência no NeoForge. Declara convivência com Sodium, Iris, Continuity e com o Particle Rain (as gotas do Particle Rain saem do vidro e ficam as do Weather Glass). A página avisa que parte do código foi escrita com IA e ainda está em revisão.
- **Streams Reflowing**: autor NiceJohn. A página declara convivência com todos os geradores testados, menos Terrain Diffusion e Tellus. **Não cita o UltraTerraForged.** Recomenda pré-gerar o mundo. Avisa que a primeira carga pode ficar parada em 0% por cerca de um minuto. Tem níveis de qualidade de "Potato" a "Max", que só pesam na geração. O mod mexe no terreno, então só vale para chunks novos: precisa ser decidido antes de existir mundo em uso.

## O que entra, por grupo

Um grupo por rodada. A coluna Lado diz onde o mod precisa estar: C só no cliente, S só no servidor, CS nos dois.

### Som (camada `c7-som`)

| Mod | O que faz | Licença | Versão | Lado |
| --- | --- | --- | --- | --- |
| AmbientSounds | Som de fundo por bioma, hora e altura: pássaros, vento, grilos, mar, caverna | LGPL-3.0 | 6.4.1 | C |
| Sound Physics Remastered | Eco em caverna e som abafado atrás de parede | GPL-3.0 | 1.5.5 (o autor só publica como beta para 1.21.1) | C |
| The Sound of Walking | Passos diferentes por tipo de chão. É a continuação ativa do Presence Footsteps para NeoForge | MIT | 2.1.0 | C |
| Cool Rain Reforged | Chuva com som diferente conforme o bloco em que bate | Todos os direitos reservados | 1.0.2 | CS |

### Ar: chuva, partículas e bichos de enfeite (camada `c8-ar`)

| Mod | O que faz | Licença | Versão | Lado |
| --- | --- | --- | --- | --- |
| Weather Glass | Chuva, neve e geada no vidro, bafo no vidro gelado, areia na janela depois de tempestade no deserto (citado pelo dono) | MIT no Modrinth, "Custom" no CurseForge | 0.6.3, do CurseForge | C |
| Particle Rain | Chuva e neve em partículas, inclinadas pelo vento, mais densas na tempestade. Tempestade de areia em bioma seco. Neblina depois da chuva. Ondinha onde a chuva bate na água | MIT | 4.0.5 | C |
| Particular Reforged | Respingo e cascata na água, vagalumes ao anoitecer, pólen, neve que cai das folhas, bafo no frio, poeira ao correr, arbusto seco rolando no deserto, brasa de fogueira e fornalha, poeira de caverna, arco-íris depois da chuva | LGPL-3.0 | 1.6.3 | C |
| Wakes Reforged | Esteira e respingo de quem anda ou navega na água | GPL-3.0 | 1.4.2 | CS |
| Cosy Critters & Creepy Crawlies | Bandos de pássaros que pousam e levantam voo quando alguém chega, mariposas em volta de luz ao ar livre, aranhinhas saindo de teia. Só visual | MIT | 0.3.3 | C |
| Footsteps Trail | Pegadas que somem, marcadas em areia, neve e lama | Todos os direitos reservados | 1.5.6 | C |

### Luz, céu e noite (camada `c9-luz`)

| Mod | O que faz | Licença | Versão | Lado |
| --- | --- | --- | --- | --- |
| Sodium Dynamic Lights | Tocha e lanterna na mão iluminam em volta | MIT | 2.0.2 | C |
| True Darkness Biomes | Noite e caverna escuras de verdade, conforme a lua e o bioma | LGPL-3.0 | 1.1 | C |
| Firelight | Luz de tocha, lanterna, vela e fogueira que tremula, cada chama no seu ritmo | MIT | 1.0.4 | C |
| Swinging Lanterns & More | Lanterna, sino, placa pendurada, corrente e estandarte balançam, mais forte com chuva e trovoada. Reagem a empurrão e a flecha | Todos os direitos reservados | 2.3.0 | C |
| Stellar View | Céu noturno com Via Láctea, estrelas mais vivas, estrela cadente, chuva de meteoros e planetas | CC BY-NC-SA 4.0 | 0.5.3 | C |

### Corpo, câmera e bichos animados (camada `c10-corpo`)

| Mod | O que faz | Licença | Versão | Lado |
| --- | --- | --- | --- | --- |
| First-person Model | O corpo do personagem aparece em primeira pessoa | MIT | 2.8.0 | C |
| Not Enough Animations | Gestos da primeira pessoa aparecem na terceira (comer, mapa, remo). Exigido pelo First-person Model | Licença protetiva do autor | 1.12.8 | C |
| Camera Overhaul | A câmera inclina de leve ao virar, correr e cair | GPL-3.0 | 2.1.2 | C |
| 3D Skin Layers | Camada externa da skin em relevo | Licença protetiva do autor | 1.12.0 | C |
| Munch | Cada mordida tira um pedaço da comida. A bebida esvazia | MIT | 1.0.6 | C |
| Entity Model Features e Entity Texture Features | Base para o pacote de animação abaixo | LGPL-3.0 | 3.3.17 e 7.2.11 | C |
| Fresh Animations (pacote de recursos) | Animais e criaturas com animação mais viva. Vem ligado numa instância nova | Termos de uso do autor | 1.11.3 | C |

### Mundo vivo (camada `c11-mundo-vivo`)

| Mod | O que faz | Licença | Versão | Lado |
| --- | --- | --- | --- | --- |
| Snow Under Trees | Neve também debaixo das árvores, nos biomas de neve | MIT | 1.7 | S |
| Sit | Sentar em degrau e laje | MIT | 1.4 | CS |

A regra "chuva apaga fogueira" saiu deste grupo e foi para a lista de decisão do dono, por ser regra de jogo.

### Folhas com física (camada `c13-folhas`)

| Mod | O que faz | Licença | Versão | Lado |
| --- | --- | --- | --- | --- |
| Rustling Leaves | Cada árvore solta a própria folha. As folhas caem, juntam no chão, boiam na água e seguem a correnteza, voam com a rajada. Pinheiro solta agulha, cerejeira solta pétala. Com o Serene Seasons, flor na primavera e folha no outono. Dá para atravessar um monte de folhas e juntar com enxada | MIT | 2.9.4 | C, opcional no servidor |

Entrou depois da primeira leva, no lugar das folhas do Particular, que foram desligadas.

### Shader, instalado e desligado (camada `c12-shader`)

| Mod | O que faz | Licença | Versão | Lado |
| --- | --- | --- | --- | --- |
| Iris | Carrega pacotes de shader. A tecla K liga e desliga, a tecla O abre a lista | LGPL-3.0 | 1.8.14-beta.1 | C |
| Complementary Reimagined (shader) | Sombra, reflexo na água e luz volumétrica, no estilo do jogo | Licença própria | r5.10.1 | C |

O jogo abre sem shader. Ligar é escolha do dono: pesa na placa de vídeo, e com shader ligado o escuro, o céu e as nuvens passam a ser os do shader. NÃO TESTEI com o shader ligado: o teste automático não tem placa de vídeo. A convivência do shader com o Distant Horizons é A CONFERIR no jogo.

## O que as fotos do teste já mostraram

O teste de cliente fotografa o jogo em cenas preparadas (`ferramentas/ci/cenas/`). Visto nas fotos da rodada 26:

- **Chuva**: gotas do Weather Glass na janela, lanterna acesa pendurada.
- **Neve**: geada e flocos no vidro, ao anoitecer.
- **Noite**: céu estrelado do Stellar View, escuro do True Darkness, fogueira com fumaça, tocha no chão iluminando em volta, lanterna acesa no poste.
- **Interface**: barra de sede acima da fome e medidor de temperatura entre a vida e a fome.

O que as fotos não mostram: som, movimento (balanço, tremor da chama, folha caindo), paisagem distante e FPS. Isso depende do dono olhar.

## Candidatos que esperam teste ou decisão do dono

| Candidato | Por que interessa | O que falta |
| --- | --- | --- |
| Subtle Effects | Faíscas em tocha, vela e fogueira, ronco de quem dorme, coração batendo com pouca vida, estômago roncando com fome, rastro de lesma, fumaça redesenhada | Os termos do autor proíbem que ferramenta de IA leia o projeto (repositório, arquivo do mod, código). Este pack é montado por agente de IA, então o mod fica de fora até o dono decidir. Se entrar, entra como está, e o ajuste fica por conta do dono, dentro do jogo. Exige Fzzy Config e Kotlin for Forge |
| Fog e ATMOSPHERICS | Névoa de manhã, de chuva e de caverna. Céu e névoa por bioma | Névoa por cima do horizonte do Distant Horizons costuma dar emenda visível. Só com o dono olhando |
| Better Clouds | Nuvens mais bonitas, no estilo do jogo | Mesma dúvida com o Distant Horizons |
| Snow! Real Magic e Immersive Seasons | Neve que acumula, cobre blocos e toma o mundo no inverno do Serene Seasons | Mudam o inverno inteiro. Decisão de jogo |
| Puddles & Floods | Poças na chuva e rio que sobe na margem | Exige a camada de compatibilidade com Fabric (Forgified Fabric API) |
| Panda's Falling Trees | A árvore cai inteira ao ser cortada | Muda o ritmo de conseguir madeira. Decisão de jogo |
| Rain should extinguish campfires | A chuva apaga fogueira descoberta | Regra de jogo pequena. Decisão de jogo |
| Supplementaries e Amendments | Muitos objetos de casa e de vila: corda, arandela, placa de caminho, bandeira, fole, relógio, lanterna na parede | Mod grande, com itens fora do tom. Precisa de limpeza por roteiro |
| Toni's Immersive Lanterns, Beltborne Lanterns | Lanterna presa ao cinto, com luz e balanço | Precisam de espaço de cinto. Conferir com o inventário em grade |
| Sleep Tight, Comforts | Saco de dormir, rede, sono com regras | Regra de jogo. Combina com a chegada do forasteiro |
| Map Atlases | Mapa de papel em atlas, no lugar de minimapa | Já estava no plano. Entra com a etapa de interface |
| Música: MedievalMusic, Reactive Music | Trilha medieval ou música que reage ao que acontece | É gosto. O dono escolhe |
| HUD que some: Hudless, Auto Hide HUD | A interface só aparece quando precisa | Entra com a direção visual da etapa 5 |
| Punchy | Mãos e gestos em primeira pessoa | Conferir convivência com o First-person Model |
| Continuity: NeoForged | Vidro com textura ligada, sem a moldura em cada bloco | Precisa de pacote de recursos ligado. Combina com o Weather Glass |
| Flutter | Vagalumes à noite e borboletas de dia | Vagalume em dobro com o Particular. Serve se o Particular não agradar |

## Descartados, com o motivo

| Mod | Motivo |
| --- | --- |
| Presence Footsteps | O original não tem NeoForge. O port para NeoForge só tem beta de novembro de 2025. Ficou o The Sound of Walking |
| Dynamic Surroundings, Dynamic Surroundings Rebirth, DynamicFX | Fazem de uma vez som de bioma, passos, chuva e névoa. Sobrepõem o conjunto escolhido, peça por peça |
| Atmosfera Neo, Euphonium, MAtmos | Som de fundo. Sobrepõem o AmbientSounds |
| Effectual, Immersive Particles, Falling Leaves, Falling Leaves Plus | Folha caindo, respingo e partícula de ambiente. Sobrepõem o Particular |
| Squall, WeatherRefind, Rainy Atmosphere | Chuva em partículas. Sobrepõem o Particle Rain |
| Immersive Storms, Visuality, Eating Animation, Hourglass, Decorative Blocks, Immersive Weathering (original), Butterflies | Sem versão para 1.21.1 NeoForge |
| Immersive Weathering: Renewed | Só beta, de maio de 2026. Muda blocos do mundo com o tempo |
| AutoHUD, LambDynamicLights | Exigem Fabric API. O segundo é incompatível com o Sodium Dynamic Lights |
| Weather Storms & Tornadoes, ProtoManly's Weather | Tornados e tempestades destrutivas. Fora do tom |
| Simple Clouds | Só beta, de agosto de 2025, com licença restritiva |
| More Darkness | Fechado e com menos uso. Ficou o True Darkness Biomes, aberto |
| Starlit | Mod de 30/12/2026, com poucos downloads. Ficou o Stellar View para o céu |
| Auroras | Mexe no desenho do céu junto com o Stellar View. Fica para depois de o dono ver o céu novo |
| Doodles e Firefly Lights (do autor do Weather Glass) | O primeiro não tem arquivo para 1.21.1 NeoForge. O segundo não foi achado pela sonda |
| Breath & Sweat, Make Bubbles Pop, Windy, Hear the Wind | Efeito já coberto, versão só beta ou ganho pequeno demais para o risco |

## Sobreposições a ajustar depois da primeira entrada

- **Particular e Particle Rain**: os dois desenham ondinha onde a chuva bate na água. Ficou a do Particle Rain.
- **Particular e Rustling Leaves**: os dois soltam folha das árvores. Ficou a do Rustling Leaves.
- **Particular e Streams Reflowing**: os dois fazem espuma em queda d'água. O Streams Reflowing já trata disso: com o Particular instalado, ele põe a espuma do Particular ao pé das próprias quedas e desliga a detecção do Particular na água dos riachos.
- **Particle Rain e Weather Glass**: o Weather Glass já tira do vidro as gotas do Particle Rain.
- **Sodium Dynamic Lights e True Darkness Biomes**: com a noite escura, a luz na mão passa a fazer diferença. O True Darkness Biomes não tem opção de nível de escuro: só liga, desliga e escolhe biomas. Se pesar, a saída é tirar o mod ou trocar por outro.
- **Shader ligado** muda a conta: o shader desenha o próprio céu, a própria luz e as próprias nuvens, e parte destes mods deixa de aparecer.

## Perguntas para o dono

1. Streams Reflowing: entrou no pack a. Os riachos e lagos agradam? A espera a mais na criação do mundo incomoda?
2. Noite escura de verdade agrada, ou fica pesada?
3. Shader: já vem instalado e desligado. Ligado (tecla K), agrada e o FPS aguenta?
4. Música medieval: quer trilha nova ou fica a do jogo?
5. Regras pequenas de mundo: chuva apaga fogueira, árvore cai inteira, neve acumula no inverno. Quais entram?
