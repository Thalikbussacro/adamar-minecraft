# Diário das rodadas

## WorldGenesis 0.3.2. 02/01/2027

- Três candidatos, 200 seeds por candidato, critérios preservados. Selecionado 77/100 e 72/100; terceira amostra 768, 77/100. Atlas atualizado, compilação e comparação pareada OK localmente. CI de jogo solicitada nesta rodada. Ver [evidências](WORLDGENESIS.md).

## WorldGenesis 0.3.1. 02/01/2027

- Compilação e 100 seeds conferidas na CI. 67/100 passaram por todos os critérios.
- Servidor dedicado e cliente da variante abriram com o atlas ativo. Spawn observado perto da origem. Ver [relatório e limites](WORLDGENESIS.md).
- Aguardar as demais réguas da rodada antes de publicar o comparador real de superfície.

## 02/01/2027. Integração WorldGenesis

Criada variante de a com adaptador 0.3.1 e atlas fixo da seed "11". Rodada anterior 35 conferida no ramo de relatórios, seis resultados OK. Verificar o cliente e o servidor da nova variante separadamente.


Da mais nova para a mais antiga. Cada entrada diz o que entrou, o que saiu no relatório e o que foi corrigido.

## Rodada 35. 01/01/2027 21:50

- **Segunda leva de planetas de teste**, para o arranjo de continentes:
  - n5: três por três células, um quarto pulado, variação de tamanho e desvio no máximo. Em três seeds, para ver quanto o arranjo muda de uma seed para outra.
  - n6: o n5 com mais terra em cada célula (limiares de oceano e costa a 40% do valor).
  - bt: planeta de referência com o terreno reserva (Tectonic), em que o continente sai de ruído. É só comparação de desenho. A escolha do gerador não muda.
- **Saíram**: os packs n1 a n4. Os mapas e as medidas ficam no ramo de relatórios.
- **Resultado**: não lido. O dono escolheu o caminho só por parâmetro e pediu pausa às 21h45. Os relatórios ficam em `ci-relatorios`, na pasta do commit `8a6d27a`, para a retomada.

## Rodada 34. 01/01/2027 20:30

- **Retorno do dono** (20h20): todos os biomas do jogo ficam. O mundo deve ter cerca de sete continentes de tamanhos diferentes, sem cara de arquipélago. Mundo grande não é para gerar agora.
- **Leitura do código**: o número de continentes num mundo que dá a volta sai do lado do mundo dividido por quatro vezes o `continentScale`, com piso de duas células por eixo. O planeta de teste tinha quatro continentes iguais por isso.
- **Entrou**: quatro planetas de teste (packs n1 a n4), 3.072 blocos de lado, seed 11, com três por três e quatro por quatro células de continente, parte delas pulada e variação de tamanho diferente.
- **Medição**: conta as massas de terra e o tamanho de cada uma, ligando as bordas opostas quando o mundo dá a volta.
- **Saiu**: o pack k. A prova do corte de biomas está na régua 8.
- **Resultado**: três dos quatro planetas fecharam. O n3 foi interrompido pela rodada 35.
  - n1 (três por três, um quarto pulado): sete massas de terra, a maior com 2,2 vezes a menor, 63% de mar.
  - n2 (quatro por quatro, 55% pulado): oito massas pequenas, 79% de mar.
  - n4 (o mesmo, com variação e desvio no máximo): seis massas, a maior com 2,6 vezes a menor, 80% de mar.
  - A quantidade de continentes obedece ao parâmetro. O tamanho varia pouco, porque o gerador faz um continente por célula e nunca junta dois. Leitura em `docs/MUNDO_VIVO.md`, seção "Continentes".
- **Régua 9** (pack a contra pack g, Geophilic, seeds 11 a 13): medidas de terreno idênticas nos dois. A vegetação muda em cerca de um terço do mapa. A pré-geração cai de 16,7 para 15,2 chunks por segundo.

## Rodada 33. 01/01/2027 20:10

- **Clima vivo volta para o pack c.** Na rodada 32 a cena de chuva do pack a travou ao fechar o mundo, com o LocalizedWeather dentro. O pack a volta ao conteúdo de antes.
- **Testes**: pack a em quatro entradas no mundo (servidor, cliente, chuva, noite). Pack c em três (cliente, chuva, neve), para ver se o travamento se repete.
- **Régua 9**, pedida num fluxo à parte: pack a contra o pack g (Geophilic) em três seeds. A medição do pack g na rodada 32 foi interrompida por esta rodada.
- **Resultado**: os oito testes passaram. O pack a, de volta ao conteúdo de antes, passou em servidor, cliente, chuva e noite. O pack c, com o clima vivo, passou em cliente, chuva e neve: o travamento não se repetiu. Até aqui é um travamento em oito entradas no mundo com o mod. A causa segue sem explicação, e o mod segue no pack c.

## Rodada 32. 01/01/2027 19:10

- **Clima vivo na base** (camada `c15-clima-vivo`): LocalizedWeather, já testado como pack c. O pack c deixa de existir. O pack a fica igual ao pack c testado.
- **Experiência do vento visível, pack w**: o pack a com o Windy (partículas de vento, só no cliente).
- **Experiência da vegetação, pack g**: o pack a com o Geophilic. Servidor e a mesma área da régua na seed 11.
- **Experiência do horizonte pelo ruído, pack t**: o pack a com o Turbo for Distant Horizons, só no cliente.
- **Sonda 6**: vento, aceleradores de horizonte, mar, vegetação e controle por script. O que ela trouxe está em `docs/MUNDO_VIVO.md` e `docs/ADAPTACAO.md`.
- **Cliente de teste**: deixa de executar os testes que os mods trazem embutidos (problema 29), e o limite da etapa sobe de 15 para 22 minutos.
- **Resultado parcial** (19h55):
  - Montagem: LocalizedWeather, Windy, Turbo for Distant Horizons e Geophilic 3.8 entraram sem erro.
  - Pack a com o clima vivo: servidor passou, 32 mods. Clientes em andamento.
  - Pack base: servidor e cliente passaram.
  - Pack w (vento): cliente passou. Pack t (horizonte pelo ruído): cliente passou. Pack g (vegetação): servidor passou, mundo em andamento.
- **Resultado final**: nove testes passaram e um falhou.
  - Pack a com o clima vivo: servidor, cliente e cena de noite passaram. **A cena de chuva falhou**: o jogo entrou no mundo, tirou as fotos e, ao fechar, parou em "Saving worlds" até o limite de 22 minutos. Problema 35.
  - Pack m: o cliente passou, agora com o limite maior e sem os testes embutidos.
  - A medição do pack g foi interrompida pela rodada 33 e refeita na régua 9.

## Rodada 31. 01/01/2027 18:25

- **Direção nova do dono** (17h56): os mods citados eram exemplos. Mobs, armas e estruturas ficam para depois, porque vão precisar ser adaptados ao cenário. Foco em terreno, chunks e horizonte desde o início, biomas realistas com lista de corte, clima vivo e mundo finito que dá a volta, com polos frios e meio quente.
- **Sonda 5**: mundo que dá a volta, clima, biomas, horizonte e controle do que é gerado. O resultado vai para `docs/MUNDO_VIVO.md`.
- **Experiência do mundo redondo, pack m**: o pack a com o Exotic Worlds, num toro de 3.072 blocos de lado. O teste gera e mede o mundo inteiro, para ver a emenda e as faixas de clima.
- **Experiência do clima vivo, pack c**: o pack a com o LocalizedWeather (tempo por zona, tempestade que anda com o vento).
- **Teste de servidor**: aceita datapack que precisa existir antes da criação do mundo (`packs/<pack>/datapacks-do-mundo/`) e ajustes por pack no teste de mundo (`packs/<pack>/teste-de-mundo.env`).
- **Resultado parcial** (18h30):
  - Pack c, clima vivo: servidor, cliente na chuva e cliente de noite passaram.
  - Pack a e pack base: servidor e cliente passaram.
  - Pack m, cliente: o jogo abriu e entrou no mundo, mas o teste estourou o limite de 15 minutos. A criação do mundo levou cerca de 11 minutos, e os testes embutidos do Rustling Leaves ainda estavam rodando. Não houve queda.
  - Pack m, planeta inteiro (`m mundo-11`): passou. 36.990 chunks em 2.963 segundos, mapa completo.
- **Instalação em Windows**: o pack a inteiro instalou num Windows limpo (51 mods, 161 MB, 8 segundos). O fluxo de teste foi refeito para publicar o relatório por um Linux.
- **Régua 8**, pedida num fluxo à parte para não interromper a rodada: pack a contra o pack k (lista de corte de biomas) e o pack m, na seed 11. A medição ganhou calor por latitude, conferência da emenda e a lista inteira de biomas.
- **Resultado final** (fechado às 19h03; lido às 19h50, ver a nota abaixo):
  - **O mundo em toro fecha.** Na emenda o chão muda 0,8 a 1,0 bloco de altura, contra 20 a 26 num mundo aberto. O bioma troca em 6% a 8% das colunas da emenda.
  - **A lista de corte de biomas funciona.** No pack k, cerejeiras e ermo erodido sumiram e os substitutos ocuparam o lugar. Rios, campo e travessia ficaram idênticos aos do pack a.
  - **O clima do pack segue a latitude.** No pack a, mundo aberto, a nota de calor cai de 2,8 no norte para 1,0 no sul em 3.072 blocos.
  - Números e leitura em `docs/MUNDO_VIVO.md`, seção "Resultados medidos".
- **Erro meu de acompanhamento**: entre 19h00 e 19h50 a consulta ao ramo de relatórios foi feita com um comando que não atualizava a cópia local. Os resultados estavam publicados e eu lia uma cópia velha. Custou 45 minutos de espera à toa e levou a uma explicação errada ao dono ("o teste está lento"). Correção: buscar sempre com a referência completa, `git fetch origin "+refs/heads/ci-relatorios:refs/remotes/origin/ci-relatorios"`, que é o que o roteiro de espera já fazia.

## Rodada 30. 01/01/2027 17:44

- **Entrou**: camada `c13-folhas` no pack base (Rustling Leaves): folhas com física, que caem de cada árvore, juntam no chão, boiam na água e voam com a rajada. As folhas do Particular foram desligadas, para não cair folha em dobro.
- **Fluxo**: mudança em `comum/` e em `presets/` passa a abrir rodada. Antes só abria junto com outra mudança.
- **Cena nova**: `folhas`, com quatro árvores num tablado. Roda no pack base, que entra no mundo mais rápido.
- **Resultado**: seis testes passaram e um falhou. Servidor e clientes dos packs a e base abriram com o Rustling Leaves. O pack a está com 31 mods no servidor e 51 arquivos no cliente de teste.
  - **Falha no `a cliente-chuva`**: o jogo abriu, entrou no mundo e tirou as fotos. O que reprovou foi um teste do próprio Rustling Leaves, que vem dentro do arquivo do mod e que o jogo de teste executa: folha flutuando na água saiu da água. Nas cenas sem chuva o mesmo teste passou. Anotado como problema 29.
  - O Rustling Leaves traz testes próprios dentro do arquivo do mod, e o jogo de teste rodou todos: aparecem na foto como estruturas de teste com feixe verde, que é o sinal de teste aprovado.

## Rodada 29. 01/01/2027 17:32

- **Relatório do servidor**: passa a mostrar o contexto da primeira exceção do log.
- **Teste de instalação em Windows** pedido de novo, agora com o pack a completo.
- **Resultado**: passou. Os seis testes abriram. O servidor do pack a levou 534 segundos para abrir o mundo desta vez: o tempo varia bastante de uma execução para outra (de 223 a 534 segundos até agora).
  - A exceção vista na rodada 28 não apareceu de novo. Era do fim da execução, quando o teste desliga o servidor logo depois da carga.
  - O teste de instalação em Windows ficou na fila dos executores e ainda não tinha saído quando a rodada fechou.

## Rodada 28. 01/01/2027 17:20

- **Decisão**: o Streams Reflowing entra no pack a. Foi citado pelo dono, rodou sem erro em nove seeds e no cliente de teste, e não mexe no relevo nem nos rios grandes.
- **Saiu**: o pack a8. Ele era o pack a com o Streams Reflowing, e os dois ficaram iguais.
- **Ajuste**: a pré-geração ao entrar no mundo desce de 1.024 para 768 blocos de raio, para compensar a espera nova na criação do mundo.
- **Teste novo**: cliente do pack base, que não era testado desde a rodada 9.
- **Resultado**: passou. Os oito testes abriram.
  - Pack a, com o Streams Reflowing: 30 mods no servidor e 50 arquivos no cliente de teste. O servidor levou 333 segundos para abrir o mundo. Cada cliente de teste levou cerca de seis minutos até entrar.
  - Pack base: servidor e cliente abriram. O cliente do pack base entra no mundo em menos de um minuto.
  - O log do servidor do pack a traz duas linhas de `RejectedExecutionException`, sem nível de erro, depois da carga. A rodada 29 mostra o contexto, para saber de quem são.
  - **Régua 7 fechada**: 20 mundos de 20. Pack a com 48 pontos de 60, pack a8 com 50. Resumo em `docs/REGUA.md`.

## Rodada 27. 01/01/2027 17:10

- **Cenas**: sai a de dia, entra a do corpo em primeira pessoa, e a dos bichos vai para um tablado.
- **Teste novo**: cliente do pack a8, para ver se o jogo entra num mundo com o Streams Reflowing e em quanto tempo.
- **Resultado**: passou. Os nove testes abriram.
  - **Cliente do pack a8**: entrou no mundo. A tela de carregamento mostra o progresso do Streams Reflowing ("has woven your waterways"). Levou cerca de cinco minutos no executor, contra menos de dois do pack a.
  - **Cena dos bichos**: vaca, ovelha, porco, galinha, cavalo, raposa e lobo aparecem com as poses do Fresh Animations, sem modelo quebrado.
  - **Cena do corpo**: a sombra do personagem aparece no chão em primeira pessoa, sinal de que o corpo está sendo desenhado. O corpo em si fica atrás da barra de itens na foto.
  - **Régua 7, nove seeds de dez**: nenhum erro do Streams Reflowing. Água doce sobe de 1,0 a 2,1 pontos da área em todas as seeds. Rio longo, campo e travessia ficam praticamente iguais. Criação do mundo: de 223 a 482 segundos, contra 19 a 52. Pré-geração: cerca de 18 chunks por segundo, contra 22.

## Rodada 26. 01/01/2027 17:00

- **Correção**: linha `version:3955` nas opções de fábrica, para as teclas e o pacote de animação valerem.
- **Entrou**: camada `c12-shader` no pack base (Iris e o shader Complementary Reimagined), com o shader desligado de fábrica. A tecla K liga.
- **Resultado**: passou. Servidor dos packs a e base e os seis clientes de teste abriram. O pack a está com 29 mods no servidor e 49 arquivos no cliente de teste.
  - **As opções de fábrica agora carregam**: o erro "Failed to load options" sumiu do log, e o chat escondido pedido nas cenas passou a valer, o que só acontece com o arquivo lido.
  - **O Iris 1.8.14 aceita o Sodium 0.8.15** do pack. O jogo abre com o shader desligado.
  - Fotos boas das cenas de noite, chuva e neve. A cena de dia não mostra terreno distante, porque o jogo de teste sai antes de desenhar os chunks de longe: foi retirada. A cena dos bichos ficou dentro de um barranco escuro: passa a usar um tablado no alto.
  - **Primeiro mundo da régua 7** (pack a8, seed 16): 21,4 chunks por segundo na pré-geração, contra 22,9 do pack a. Água doce sobe de 3,5% para 5,5% da área. O maior curso passa de 4.068 para 4.666 blocos. Relevo, campo e rios grandes ficam iguais.

## Rodada 25. 01/01/2027 16:56

- **Entrou**: camada `c11-mundo-vivo` no pack base (Snow Under Trees, Sit).
- **Ligado**: o pacote Fresh Animations passa a vir ligado numa instância nova, pelas opções de fábrica.
- **Ajuste**: ondinha de chuva na água fica só com o Particle Rain. No Particular ela foi desligada.
- **Cenas**: duas novas (`neve`, `bichos`) e as três antigas melhoradas.
- **Resultado**: passou, e achou um defeito sério.
  - Servidor dos packs a e base e os seis clientes de teste abriram. O pack a está com 29 mods no servidor e 48 arquivos no cliente de teste.
  - **Defeito nas opções de fábrica**: o teste passou a copiar o `config/yosbr/options.txt` para o `options.txt`, como o YOSBR faz numa instância nova. O jogo respondeu "Failed to load options". Sem a linha `version:` no começo, o jogo trata o arquivo como de versão antiga, tenta converter as teclas de número para nome, não consegue e ignora o arquivo inteiro. **As teclas Tab, E e P nunca valeram**, e o pacote de animação não ligaria. Correção na rodada 26: linha `version:3955` no começo do arquivo.
  - As cenas de chuva e de neve mostram a parede com janela, as gotas e a geada do Weather Glass e a lanterna acesa. A cena dos bichos mostra os animais no pasto.

## Rodada 24. 01/01/2027 16:42

- **Entrou**: camada `c10-corpo` no pack base (First-person Model, Camera Overhaul, 3D Skin Layers, Munch, Entity Model Features e o pacote de recursos Fresh Animations).
- **Cenas para as fotos**: o teste de cliente ganhou três cenas (`dia`, `noite`, `chuva`), preparadas por um mod só de dados que existe apenas no teste. Cada cena é um teste próprio, em paralelo. O método está em `ferramentas/ci/cenas/LEIAME.md`.
- **Resultado**: passou. Servidor dos packs a e base e os quatro clientes de teste abriram. O pack a está com 27 mods no servidor e 46 arquivos no cliente de teste.
  - **As três cenas renderam**. Na chuva, as gotas do Weather Glass aparecem na parede de vidro. Na noite, aparecem o céu estrelado do Stellar View, o escuro do True Darkness e a fogueira acesa. No dia, a vista do alto mostra a mata e o céu.
  - As fotos ainda saem com os avisos do chat por cima. A rodada 25 esconde o chat nas cenas e aumenta a janela para 1280 x 720.
  - A montagem demorou 7 minutos para começar: a régua 7 ocupava os executores.

## Rodada 23. 01/01/2027 16:30

- **Entrou**: camada `c9-luz` no pack base (Sodium Dynamic Lights, True Darkness Biomes, Firelight, Swinging Lanterns, Stellar View).
- **Trocou**: Weather Glass passa da 0.4.0 do Modrinth para a 0.6.3 do CurseForge.
- **Montagem**: linha que sai de uma camada agora leva o mod embora sozinha. Antes era preciso apagar o arquivo à mão.
- **Resultado**: passou. Servidor dos packs a e base e cliente do pack a abriram com os cinco mods de luz e com o Weather Glass 0.6.3. O pack a está com 26 mods no servidor e 38 arquivos no cliente de teste.
  - **As fotos de tela saíram**: 25 fotos, 8 diferentes. Pela primeira vez dá para ver o jogo do teste. Na foto de dentro do mundo aparecem a barra de sede acima da fome, o medidor de temperatura e os avisos de primeira entrada.
  - Avisos vistos na foto: o Weather Glass escreve no chat uma nota sobre o Particle Rain, e o Distant Horizons recomenda trocar o coletor de lixo do Java (G1) pelo ZGC, para não engasgar. A troca entra no `docs/JOGAR.md`.
  - O True Darkness Biomes registra um erro na primeira abertura, por procurar um arquivo que ele mesmo cria depois. Não derruba o jogo.

## Rodada 22. 01/01/2027 16:22

- **Entrou**: camada `c8-ar` no pack base (Weather Glass 0.4.0, Particle Rain, Particular Reforged, Wakes Reforged, Cosy Critters, Footsteps Trail).
- **Pack de conferência, p**: só para ver se o Weather Glass 0.6.3 do CurseForge baixa sozinho pelo instalador. No Modrinth o mod parou na 0.4.0.
- **Régua 7 pedida**: pack a contra pack a8, nas seeds 11 a 20.
- **Saiu da rodada comum**: os testes do pack a8, que levam mais de seis minutos cada. O pack a8 segue montado, para a régua.
- **Resultado**: passou na segunda tentativa.
  - Primeira tentativa: a instalação do pack no cliente de teste parou com erro 403. O instalador do packwiz pergunta a versão à API do GitHub sem conta, e os executores do GitHub às vezes estouram o limite por endereço. Correção: o teste baixa o instalador como arquivo comum e roda sem procurar atualização. No computador do dono a pergunta é uma só por abertura e não estoura.
  - Segunda tentativa: servidor dos packs a e base e cliente do pack a abriram com os seis mods. O pack a está com 24 mods no servidor e 31 arquivos no cliente de teste.
  - **Weather Glass do CurseForge**: o pack p mostrou, num Windows limpo, que a versão 0.6.3 baixa sozinha pelo instalador. A camada `c8-ar` troca a origem na rodada 23.
  - **Fotos de tela**: o fotógrafo achou a tela do jogo, mas o comando de captura recusou a opção de recorte. Correção na rodada 23.

## Rodada 21. 01/01/2027 16:20

- **Pedido do dono**: deixar armas e ofícios para depois e pesquisar a fundo mods de ambientação, os pequenos detalhes que somam. Dois citados por ele: Weather Glass e Streams Reflowing.
- **Ferramenta nova, a sonda** (`ferramentas/sonda.py`, fluxo `sonda de mods`): consulta Modrinth, GitHub e CurseForge sem mexer no pack. Três sondas rodaram, com cerca de 250 projetos vistos. O resultado está em `docs/AMBIENTACAO.md`.
- **Entrou**: camada `c7-som` no pack base (AmbientSounds, Sound Physics Remastered, The Sound of Walking, Cool Rain Reforged).
- **Pack novo, a8**: o pack a com o Streams Reflowing (camada `c2d-riachos`), para medir pela régua o que o mod faz sobre o terreno do UltraTerraForged antes de decidir.
- **Olhos do teste**: o teste de cliente passa a fotografar a tela do jogo a cada 4 segundos e a guardar as fotos no relatório, em `telas/`. Também guarda a pasta `config` que os mods gravam, para ajustar sem adivinhar.
- **Teste de instalação em Windows** (fluxo `instalação em Windows`): roda num Windows limpo o mesmo comando do `docs/JOGAR.md`.
- **Resultado**: passou na segunda tentativa.
  - Primeira tentativa: o cliente de teste nem abriu. A instalação do ImageMagick, posta em segundo plano para as fotos, disputou a trava do `apt` com o passo que abre o jogo. Correção: instalar antes, no preparo.
  - Segunda tentativa: servidor dos packs a e base e cliente do pack a abriram com os quatro mods de som. O pack a está com 22 mods no servidor e 25 arquivos no cliente de teste.
  - **Pack a8 (Streams Reflowing 2.17.5)**: o servidor abriu sem erro novo, mas a criação do mundo levou 339 segundos, contra 58 do pack a. O mod planeja os riachos da área inicial antes de liberar o mundo.
  - **Instalação em Windows**: passou. 20 mods, 49 MB, 17 segundos na primeira vez e 2 segundos na abertura seguinte. Preset de terreno e teclas de fábrica chegaram.
  - **Fotos de tela**: não saiu nenhuma. Diagnóstico acrescentado na rodada 22.
  - A configuração de fábrica de todos os mods do servidor ficou guardada no relatório, em `config/`.

## Rodada 20. 01/01/2027 14:42

- **Ramo**: `main`.
- **Entrou**: camada `c6-campo` no pack base, que os packs a e b herdam. GlitchCore e Serene Seasons (estações do ano), Farmer's Delight (cozinha e colheita) e Spoiled (comida que estraga).
- **Resultado**: passou em 3 minutos. Servidor dos packs a e base e cliente do pack a abriram com os quatro mods.
  - Versões: GlitchCore 2.1.0.2, Serene Seasons 10.1.0.9, Farmer's Delight 1.3.5, Spoiled 6.3.0. Os autores de GlitchCore, Serene Seasons e Spoiled publicam tudo como beta, então não há versão estável para preferir.
  - O pack a está com 18 mods no servidor e 20 arquivos no cliente de teste.
  - Plantio com genética (AgriCraft ReReloaded) não aparece no Modrinth. Pesca tem candidatos listados no relatório, sem escolha ainda.

## Rodada 19. 01/01/2027 14:36

- **Ramo**: `main`. Roda junto com a régua 6.
- **Entrou**: nenhum mod. O teste de cliente passa a tirar da pasta de mods os que prendem o jogo numa tela (`ferramentas/ci/fora-do-teste-de-cliente.txt`), e diz no relatório quais saíram.
- **Resultado**: passou. Cliente do pack a OK sem o First Aid New, servidores dos packs a e base OK com os quatro mods de sobrevivência. O único erro no log é o aviso do Cold Sweat sobre o mod de sede (problema 17).

## Rodada 18. 01/01/2027 14:19

- **Ramo**: `main`. Roda junto com a régua 6.
- **Entrou**: nenhum mod novo. Cold Sweat na versão estável, no lugar da beta.
  - A montagem passa a preferir a versão estável mais nova de cada mod. A opção `canal=` muda isso numa linha.
  - O teste de cliente fecha sozinho a tela que um mod abrir na primeira entrada no mundo.
- **Resultado**: servidor OK nos dois packs. Cliente do pack a falhou de novo por tempo.
  - O Cold Sweat estável (2.4.5) entrou, e o aviso sobre o mod de sede continua: a integração dele pede a versão 3.0.0 do mod de sede, e o pack usa a 2.1.5, que é a que o painel do DayZ Inventory reconhece. Fica registrado como problema 17.
  - Fechar a tela do First Aid New não adianta: o aviso volta até alguém clicar em confirmar.
- **Correção**: na rodada 19, o First Aid New sai da pasta de mods só no teste de cliente. O servidor de teste continua carregando o mod.

## Rodada 17. 01/01/2027 14:01

- **Ramo**: `main`. Roda junto com a régua 6.
- **Pedido do dono**: adiantar a entrada de mods enquanto a validação de terreno roda.
- **Entrou**: camada `c5-sobrevivencia` no pack base, que os packs a e b herdam. Cold Sweat (temperatura do corpo), Thirst Was Taken (sede), First Aid New (ferimento por parte do corpo) e Survivalist Essentials (começo de jogo com pedra lascada e ferramenta improvisada).
- **Resultado**: os quatro mods entraram e o servidor carregou nos packs a e base. O teste de cliente do pack a falhou por tempo.
  - Versões: Cold Sweat 2.5-b01a (beta), Thirst Was Taken 2.1.5, First Aid New 1.3.8, Survivalist Essentials 6.3.1.5.
  - Um erro no log: o Cold Sweat 2.5 beta só liga a integração com o mod de sede a partir da versão 3.0.0 dele, e o pack tem a 2.1.5. O jogo segue sem a integração.
  - O cliente ficou parado no aviso de tela cheia que o First Aid New mostra na primeira entrada de cada jogador num mundo, explicando a regra de nocaute. O mod não tem opção para desligar o aviso. Não é defeito do jogo: é o teste que espera a tela fechar.
- **Correção**: na rodada 18, o teste de cliente fecha sozinho qualquer tela que abrir depois da entrada no mundo, e a montagem passa a preferir a versão estável de cada mod. O Cold Sweat volta para a estável.

## Régua 6. 01/01/2027 14:00

- **Ramo**: `main`.
- **Pedido**: pack a, seeds 11 a 20 de `camadas/seeds-validacao.txt`, raio de 1.536. Dez mundos novos.
- **Objetivo**: saber se o preset do projeto é bom em seeds que não foram vistas na afinação. É o passo 9 da etapa 2 do plano.
- **Resultado**: os dez mundos foram criados e medidos. O preset se manteve nas seeds novas.
  - Rio longo: 9 de 10 seeds. Mediana de 4.096 blocos de curso contínuo, com 38 de largura.
  - Campo longo: 9 de 10 seeds.
  - Travessia: 5 de 10 seeds. É o critério mais fraco: 1,8 paredão a cada 1.000 blocos e 8% das caminhadas em água larga.
  - Pontos das metas automáticas: 48 de 60. Na régua 3, com outras seeds, a fábrica do mesmo gerador tinha feito 26.
  - Nenhum mundo com nascimento no mar. Doze vilas por mundo, na mediana. 1.635 construções conferidas, 1% fora do chão, nenhuma sobre água.
  - Pré-geração a 22,9 chunks por segundo no executor.
  - Um erro de log em dez servidores: mensagem do jogo original sobre uma sala de monstros.
- **Critério do plano**: as metas de rio e de campo pediam sete de dez seeds, e deram nove. Falta a parte do dono: aprovar o visual.

## Rodada 16. 01/01/2027 13:54

- **Ramo**: `main`.
- **Entrou**: nenhum mod. O pack a recebe o preset do projeto. Os packs a2 a a7 saem.
  - Pré-geração de entrada com raio de 1.024 blocos, para a primeira entrada não demorar.
  - Dez seeds de validação em `camadas/seeds-validacao.txt`.
- **Teste desta rodada**: servidor e cliente dos três packs.
- **Resultado**: os seis testes passaram, com 0 erros. O servidor do pack a criou o `server-preset.json` com leito 20, vale 56, corte 80 e nenhum continente pulado.

## Régua 5. 01/01/2027 13:14

- **Ramo**: `main`.
- **Pedido**: packs a, a4, a5, a6 e a7, seeds 1 a 6, raio de 1.536. Os mundos de a e a4 estão guardados. São dezoito mundos novos.
- **Objetivo**: rio largo sem perder o curso contínuo, com corte fundo e vale largo.
- **Resultado**: os 30 mundos foram medidos. Com corte de 32 ou mais, o rio ficou largo e contínuo ao mesmo tempo.
  - Largura mediana do maior rio: 16 na fábrica, 29 no `a5` e no `a7`, 30 no `a6`.
  - Maior curso em que a água nunca sobe, mediana: 2.287 na fábrica, 2.564 no `a5`, 2.810 no `a6`, 2.545 no `a7`. Na seed 1 o rio contínuo foi de 3.438 para mais de 6.000 blocos.
  - Nenhuma das seis seeds nasceu no oceano. A seed 3 agora nasce numa costa.
  - Ritmo de pré-geração, vilas e encaixe das construções não mudaram.
- **Decisão técnica**: o preset do projeto fica com as mudanças da `a6`. A `a5` é a alternativa se o dono preferir rio mais estreito.

## Rodada 15. 01/01/2027 13:10

- **Ramo**: `main`.
- **Entrou**: nenhum mod. Três variações novas de rio, todas sem continente pulado.
  - `a5`: leito 16, vale 44, corte de até 64 blocos.
  - `a6`: leito 20, vale 56, corte de até 80 blocos, o limite do gerador.
  - `a7`: leito 16, vale 44, corte de fábrica (32), para separar o efeito da largura.
- **Teste desta rodada**: servidor do `a5`.
- **Resultado**: passou, com 0 erros.

## Rodada 14. 01/01/2027 12:34

- **Ramo**: `main`. Roda junto com a régua 4.
- **Saiu**: World Preview dos packs a, a2, a3 e a4. O UltraTerraForged já tem prévia própria, e os dois juntos davam erro no cliente.
- **Resultado**: passou. O cliente do `a2` abriu e entrou no mundo com 0 erros no log. Problema 9 resolvido.

## Rodada 13. 01/01/2027 12:29

- **Ramo**: `main`. Roda junto com a régua 4.
- **Entrou**: nenhum mod. Configuração da etapa 4, pela pasta `comum/`, para todos os packs.
  - ItemPhysic com coleta manual: andar por cima não coleta, a tecla de coleta pega o item sob a mira.
  - DayZ Inventory com tamanho de item ligado.
  - Teclas pelo YOSBR: inventário em Tab, coleta em E, lista de jogadores em P.
- **Resultado**: os três testes passaram. O servidor carregou a coleta manual e o tamanho de item. O cliente carregou a dica com a tecla. As teclas do YOSBR não dão para conferir no teste automático, porque o executor já cria o `options.txt` antes: NÃO TESTEI.

## Rodada 12. 01/01/2027 12:25

- **Ramo**: `main`. Roda junto com a régua 4.
- **Entrou**: nenhum mod. O teste de cliente passa a trazer de volta os arquivos que o pack pedir. No pack base, a pasta `config` do servidor e do cliente e o `options.txt`, para escrever a configuração da etapa 4 (coleta por tecla, inventário, teclas) a partir do que os mods gravam.
- **Resultado**: passou. Vieram os arquivos padrão do ItemPhysic, do DayZ Inventory e do YOSBR. O `options.txt` do cliente de teste vem quase vazio, então os nomes das teclas foram lidos no código dos mods.

## Régua 4. 01/01/2027 12:24

- **Ramo**: `main`.
- **Pedido**: packs a, a2, a3 e a4, seeds 1 a 6, raio de 1.536. Os seis mundos do pack a já estão guardados. São dezoito mundos novos.
- **Objetivo**: escolher a configuração de rio do UltraTerraForged que dê riacho, rio médio e rio largo, como o dono pediu.
- **Resultado**: os 24 mundos foram medidos.
  - A largura mediana do maior rio subiu de 16 (fábrica) para 23 no `a2` e 36 no `a3`.
  - O maior curso em que a água nunca sobe caiu: 2.287 na fábrica, 1.340 no `a2`, 906 no `a3`. A causa está no código do gerador: com corte raso, onde o terreno sobe a água sobe junto.
  - No `a4`, sem continente pulado, nenhuma seed nasceu no meio do oceano.
- **Correção**: régua 5, com corte fundo e vale largo no lugar do corte raso, e sem continente pulado.

## Rodada 11. 01/01/2027 12:20

- **Ramo**: `main`.
- **Entrou**: nenhum mod. Três variações do pack a, para afinar os rios a pedido do dono.
  - `a2`, rio largo: leito do rio principal de 8 para 16 de meia largura, vale de 20 para 36, cânion de 32 para 16 de profundidade máxima.
  - `a3`, rio grande e menos rios: leito 24, vale 52, cânion 12, seis rios principais por continente em vez de oito, mais lagos.
  - `a4`, igual ao `a2`, sem continente pulado, para ver se o nascimento no meio do oceano some.
  - Ferramenta `ferramentas/preset.py` e pasta `presets/`, com o preset de fábrica e a lista de mudanças de cada variação.
- **Teste desta rodada**: servidor e cliente do `a2`, para confirmar que o gerador lê o preset do pack.
- **Resultado**: passou. O servidor criou o `server-preset.json` a partir do preset do pack, com leito 16, vale 36 e cânion 16. O cliente abriu e entrou num mundo com o preset do pack.

## Rodada 10. 01/01/2027 12:15

- **Ramo**: `main`.
- **Decisão do dono**: o gerador de terreno é o UltraTerraForged (pack a), com o pedido de rios variados: riacho, rio médio e rio largo. Registrado em `docs/DECISOES.md`.
- **Entrou**: nenhum mod. O teste de servidor passa a trazer de volta os arquivos que o pack pedir. No pack a, a pasta `config/ultraterraforged`, para ler o preset de fábrica e escrever o preset do projeto a partir dele.
- **Resultado**: passou em 2 minutos e meio. O preset de fábrica veio no relatório e está em `presets/fabrica-ultraterraforged.json`.

## Rodada 9 e régua 3. 01/01/2027 11:59

- **Ramo**: `main`.
- **Entrou**: nenhum mod. Publicação da régua num envio só, e repetição da rodada 8, que não chegou aos testes.
- **Régua 3**: mesmos trinta mundos guardados, mesma medição da régua 2.
- **Resultado**: tudo passou.
  - Rodada 9: os seis testes deram OK, agora com a contagem de mods conferida (servidor 9, 10 e 12. Cliente 12, 14 e 16).
  - Régua 3: os trinta mundos foram medidos de novo e publicados num envio só, em menos de 2 minutos.
  - Metas atingidas, de 10 seeds. Rio longo: base 2, a 3, b 5. Campo longo: base 0, a 8, b 4. Travessia: base 0, a 2, b 1. Pontos automáticos, de 60: base 5, a 26, b 22.
  - Erro novo no cliente do pack base: o Distant Horizons reclama do nível de detalhe ao montar o horizonte. O jogo segue. Pode ser efeito do executor sem placa de vídeo. Registrado em `docs/PROBLEMAS.md`.
- **Correção**: nenhuma. O próximo passo é a escolha do gerador pelo dono, com os mapas em mãos.

## Rodada 8 e régua 2. 01/01/2027 11:53

- **Ramo**: `main`.
- **Entrou**: nenhum mod.
  - Teste: falha de instalação do pack deixa de passar. Contagem de mods conferida no cliente e no servidor.
  - Medição: maior curso em que a água nunca sobe, e mar reconhecido pela largura. Retrato de cada gerador no relatório da régua.
  - Pasta `comum/`, com a configuração que vale para todos os packs. A montagem copia para cada pack.
  - `docs/JOGAR.md`, com o passo a passo para abrir um pack no Prism Launcher. NÃO TESTEI no Windows.
  - Camada `c5-sobrevivencia` escrita, ainda fora dos packs.
- **Régua 2**: mesmos trinta mundos, sem gerar de novo, com a medição corrigida.
- **Resultado**: o mundo guardado funcionou, e a medição dos trinta mundos foi refeita em 5 minutos. A publicação falhou em parte: trinta trabalhos terminaram juntos e disputaram o ramo de relatórios. Onze relatórios de mundo não entraram, e a montagem da rodada 8 falhou ao publicar, o que pulou os testes.
- **Correção**: na rodada 9 cada trabalho da régua entrega o relatório ao resumo, e o resumo publica tudo num envio só. A publicação adiantada fica só para quando o mundo é gerado na hora.

## Rodada 7. 01/01/2027 11:53

- **Ramo**: `main`. Rodou junto com a régua 1.
- **Entrou**: nenhum mod. Conferência de servidor e cliente nos três packs depois das mudanças de roteiro.
- **Resultado**: cinco testes certos e um OK falso. No cliente do pack a, o instalador do pack falhou e o jogo abriu sem nenhum mod. O teste não percebeu.
- **Correção**: na rodada 8 o teste para quando a instalação falha e confere a quantidade de mods na pasta.

## Régua 1. 01/01/2027 09:56

- **Ramo**: `main`. Fluxo novo: `régua de mundo`.
- **Pedido**: dez seeds, três packs (base, a, b), raio de 1.536 blocos, geradores na configuração de fábrica. São trinta mundos de 3.072 por 3.072 blocos.
- **Entrou**:
  - Fluxo `régua de mundo`, pedido por `regua/pedido.txt`, com um trabalho por mundo e um resumo no fim.
  - Relatório `REGUA.md` na raiz do ramo `ci-relatorios`, com a tabela por critério, as medidas por seed e o mosaico dos mapas.
  - Método e definições em `docs/REGUA.md`.
- **Resultado**: os trinta mundos foram criados, pré-gerados e medidos, sem erro no log de nenhum servidor. Levou 1 hora e 55 minutos, porque o GitHub roda vinte trabalhos por vez.
  - Nenhum gerador deixou construção de vila flutuando ou afundada além do que o jogo original já deixa (0% a 2%).
  - Pré-geração, mediana: base 13,2, a 21,2 e b 12,9 chunks por segundo.
  - No pack a, a seed 3 nasceu no meio do oceano, num bioma de ilha de cogumelos com 99% de água em volta.
  - No pack b, em metade das seeds mais da metade da área em volta do nascimento é mar.
- **Correção**: a leitura dos trinta mundos mostrou dois defeitos na medição, corrigidos na régua 2.
  - Mar em bioma que não é de oceano contava como água doce. O mar passou a ser reconhecido também pela largura.
  - O maior caminho pela rede de água subia por um rio e descia por outro. A medida passou a ser o maior curso em que a água nunca sobe.

## Rodada 6. 01/01/2027 09:37

- **Ramo**: `main`.
- **Entrou**: nenhum mod. Rodada de acerto da medição de mundo.
  - `ferramentas/mapa.py` passa a ter duas etapas. `ler` grava um resumo compacto do mundo (`mundo.npz`). `analisar` mede e desenha a partir do resumo, sem precisar gerar o mundo de novo.
  - Medidas novas, ligadas à régua da etapa 2: maior curso de água doce seguido pelo leito, melhor reta de 1.500 blocos sobre campo plano, caminhadas retas sorteadas, contagem de estruturas e encaixe das casas de vila no terreno.
  - Imagem nova `analise.jpg`, que mostra por cima do mapa o que foi medido.
  - O mapa agora cobre só a área pré-gerada, com escala, e a grama ganha o tom do bioma.
  - O relatório do cliente mostra as linhas seguintes ao primeiro erro.
- **Resultado**: os quatro testes passaram. A medição funcionou nos três mundos da seed 1, num quadrado de 1.536 blocos.
  - Pack a (UltraTerraForged): rio de cerca de 2.900 blocos pelo leito, em cânion, com 9 de largura. Três vilas, 45 construções, nenhuma fora do chão. Pré-geração a 27,9 chunks por segundo.
  - Pack b (Tectonic com Dynamic Waters): rio de cerca de 2.700 blocos, com 25 de largura e 77 de desnível. Uma vila, 7 construções, nenhuma fora do chão. 13,7 chunks por segundo.
  - Base (jogo original): maior rio com cerca de 1.060 blocos, ao nível do mar, com 35 de largura. Uma vila, 18 construções, nenhuma fora do chão. 18,7 chunks por segundo.
  - Erro novo no cliente do pack a: exceção do NeoForge ao recarregar dados, chamada pelo World Preview 1.5.9. O jogo segue. Registrado em `docs/PROBLEMAS.md`.
- **Correção**: com os mundos da rodada em mãos, a medição foi acertada sem gerar de novo. O chão deixou de contar tronco de árvore, o rio passou a aceitar falha de até 2 blocos, e paredão e água larga ganharam definição mais próxima do que atrapalha quem anda.

## Rodada 5. 01/01/2027 09:09

- **Ramo**: `main`.
- **Entrou**:
  - UltraTerraForged 1.0.5 no pack a, pela release `1.0.5+1.21.1` do GitHub. O roteiro de montagem ganhou a origem `gh`, que escolhe o arquivo da release por tag.
  - Primeiro teste de mundo (`mundo-1`) nos três packs: servidor com a seed 1, pré-geração de 768 blocos de raio pelo Chunksmith e mapa visto de cima.
  - Leitor de mapas `ferramentas/mapa.py`: lê os arquivos de região sem abrir o jogo, desenha o terreno e os biomas e mede água, rios, área plana e campo. Testado nas amostras da rodada 4.
  - Dez seeds fixas em `camadas/seeds.txt`.
- **Resultado**: aguardando.

## Rodada 4. 01/01/2027 09:01

- **Ramo**: `main`.
- **Entrou**:
  - Reorganização: três packs lado a lado (`packs/base`, `packs/a`, `packs/b`) no lugar de ramos. Motivo em `docs/DECISOES.md`.
  - Camada `c4-itens-inventario` nos três packs: CreativeCore, ItemPhysic, DayZ Inventory e YOSBR.
  - Pack a: UltraTerraForged e World Preview. Servidor com `level-type=ultraterraforged:ultraterraforged`.
  - Pack b: Lithostitched, Tectonic, Dynamic Waters e World Preview.
  - Amostra pequena do mundo gerado pelo servidor, para desenvolver o leitor de mapas.
- **Resultado**: os seis testes passaram em cerca de 2 minutos, com uma falha de montagem.
  - Base: CreativeCore 2.13.59, ItemPhysic 1.8.19, DayZ Inventory 2.1.0 e YOSBR 0.1.2.1 entraram. Servidor e cliente sem erro.
  - Pack b: Lithostitched, Tectonic, Dynamic Waters e World Preview 1.5.9 entraram. Servidor e cliente sem erro. Os avisos de classe não encontrada são pontos de integração com mods que não estão no pack.
  - Pack a: **o UltraTerraForged não entrou.** O projeto não existe no Modrinth com o identificador esperado. O README dele dizia que a página aguardava moderação. Os testes do pack a passaram sem o gerador, então não valem para o terreno.
  - Licença do ItemPhysic: o Modrinth informa LGPL-2.1-only. O arquivo de licença do repositório, lido na pesquisa, é LGPL versão 3. Fica registrado.
- **Correção**: rodada 5 traz o UltraTerraForged da release do GitHub.

## Rodada 3. 01/01/2027 08:55

- **Ramo**: `main`.
- **Entrou**: correções da rodada 2, sem mod novo. Distant Horizons só no cliente. Configuração do Chunksmith no pack (pré-geração ao abrir o mundo com raio de 2.048 blocos e horizonte a partir de 1.024). Sobreposição de teste que desliga essa pré-geração no cliente de teste. Limite de 15 minutos para o passo que abre o jogo. Rodada nova passa a cancelar a anterior do mesmo ramo.
- **Resultado**: passou nas quatro etapas em cerca de 2 minutos. Servidor sem erro no log. Cliente entrou no mundo com o Chunksmith instalado.
- **Correção**: nenhuma.

## Rodada 2. 01/01/2027 08:41

- **Ramo**: `main`.
- **Entrou**: camada `c3-pregeracao` (Chunksmith 5.2.2). Relatórios mais curtos, sem o ruído esperado de um executor sem conta e sem som.
- **Resultado**: montagem OK, servidor OK, cliente preso.
  - Servidor: carregou em 9,8 segundos. O Chunksmith escreveu um aviso grande no log: com ele, o Distant Horizons não deve ficar no servidor dedicado.
  - Cliente: não terminou em 12 minutos. Causa lida no código do Chunksmith: a pré-geração ao abrir o mundo vem ligada, com raio de 4.096 blocos, cerca de 205 mil chunks, e segura a entrada atrás de uma tela de progresso.
- **Correção**: rodada 3.

## Rodada 1. 01/01/2027 08:35

- **Ramo**: `main`.
- **Entrou**: esqueleto do repositório, fluxo `montar e testar`, camada `c0-buscas` (só pesquisa) e camada `c1-desempenho` (Sodium, Lithium, FerriteCore, ModernFix, spark, Distant Horizons).
- **Objetivo**: provar que o fluxo funciona do começo ao fim. Montar, subir servidor, abrir cliente e publicar relatório.
- **Resultado**: passou nas quatro etapas, em cerca de 2 minutos e meio.
  - Montagem: 6 mods adicionados, nenhuma falha. Versões escolhidas pelo packwiz: Sodium 0.8.15, Lithium 0.15.4, FerriteCore 7.0.3, ModernFix 5.29.2, spark 1.10.124, Distant Horizons 3.5.0.
  - Servidor: carregou em 6,7 segundos, 20 TPS, nenhum erro no log.
  - Cliente: o jogo abriu, criou um mundo, entrou e fechou. Os três erros do log são esperados no executor: sem conta da Microsoft, sem placa de som e sem Realms.
  - Buscas: achados no Modrinth os identificadores `chunksmith`, `turbo-for-distant-horizons`, `dayz-inventory`, `yosbr-neo`, `streams-reflowing`, `thirst-was-taken` e `spoiled`. Não achados: Four Winds Roadworks, Cinematic: Beginning e ReTerraForged: From the Ashes.
- **Correção**: nenhuma necessária no fluxo.

## Antes das rodadas. 01/01/2027

- O ambiente de nuvem do agente não alcança Modrinth, CurseForge, o Maven do NeoForge nem os servidores da Mojang. Conferido duas vezes.
- Decisão de rodar a parte de rede no GitHub Actions. Ver `docs/DECISOES.md`.
- O dono criou o repositório e aceitou o EULA da Mojang para o servidor de teste.
- O roteiro de montagem foi testado fora do jogo, com um packwiz de mentira: acrescenta, não repete o que já entrou, registra falha e gera a lista de mods.
