# Problemas

Abertos em cima, resolvidos embaixo. Cada linha diz onde apareceu e o que foi feito.

## Abertos

| # | Problema | Onde apareceu | Próximo passo |
| --- | --- | --- | --- |
| 2 | Four Winds Roadworks, Cinematic: Beginning e ReTerraForged: From the Ashes não apareceram na busca do Modrinth com filtro de 1.21.1 e NeoForge | Rodada 1 | Procurar pelo identificador do CurseForge quando a camada de cada um entrar |
| 3 | O Turbo for Distant Horizons pedia a linha 3.3 do Distant Horizons, e o pack está com a 3.5.0 | Leitura do README | Testar na camada `c3b-turbo` |
| 7 | UltraTerraForged não está no Modrinth. Vem da release do GitHub, por endereço direto. Sem atualização automática pelo packwiz | Rodada 4 | Trocar para a plataforma quando a página for aprovada |
| 8 | Licença do ItemPhysic diverge: LGPL-2.1-only no Modrinth, LGPL versão 3 no arquivo do repositório | Rodada 4 | Só importa se houver derivado. Conferir com o autor nesse caso |
| 10 | No pack a, a seed 3 põe o ponto de nascimento no meio do oceano (99% de água em 3.072 blocos) | Régua 1 | Se o pack a for escolhido, ver se a configuração do gerador ou a busca de nascimento resolve |
| 11 | No pack b, em 5 de 10 seeds mais da metade da área em volta do nascimento é mar | Régua 1 | Se o pack b for escolhido, ajustar as opções de continente do Tectonic |
| 13 | No cliente de teste do pack base, o Distant Horizons 3.5.0 registra `LodQuadTree shouldn't be updating renderSections below the expected detail level`. O jogo segue | Rodada 9 | Ver se aparece no computador do dono. O executor do GitHub não tem placa de vídeo |
| 14 | As teclas entregues pelo YOSBR (inventário em Tab, coleta em E, lista de jogadores em P). O defeito que fazia o jogo ignorar o arquivo foi achado e corrigido (problema 19). O teste automático agora prova que o arquivo é lido sem erro. NÃO TESTEI as teclas em si | Rodadas 13, 25 e 26 | Conferir no computador do dono, numa instância nova |
| 15 | A coleta por tecla do ItemPhysic não consulta o tamanho de item do DayZ Inventory. NÃO TESTEI o que acontece com item que não cabe | Rodada 13 | Conferir no jogo. Saídas previstas na etapa 4 do plano |
| 16 | O First Aid New mostra um aviso de tela cheia na primeira entrada de cada jogador num mundo, sobre a regra de nocaute, e não tem opção para desligar | Rodada 17 | Decidir com o dono se o aviso fica. No teste automático a tela é fechada sozinha |
| 17 | O Cold Sweat 2.4.5 registra um erro na carga: a integração dele com o mod de sede pede a versão 3.0.0, e o pack usa o Thirst Was Taken 2.1.5. O jogo segue, sem o frio e o calor mexerem na sede | Rodadas 17 e 18 | Ver no jogo se faz falta. Trocar o mod de sede tiraria a barra de sede do painel do DayZ Inventory |
| 18 | O teste de cliente roda sem o First Aid New, porque o aviso dele só fecha com clique. O lado cliente do mod fica sem teste automático | Rodada 19 | Conferir no computador do dono |
| 6 | A pré-geração ao abrir o mundo segura o jogador até acabar. O raio desceu de 2.048 para 1.024 e depois para 768 blocos (cerca de 9.400 chunks). NÃO TESTEI o tempo num computador de jogo | Rodadas 3, 16 e 28 | Medir no computador do dono e ajustar o raio |
| 20 | Com o Streams Reflowing, agora no pack a, a criação do mundo demora: de 223 a 482 segundos até o servidor de teste abrir, contra 19 a 52 sem o mod. O mod planeja os riachos da área inicial antes de liberar o mundo. Depois disso a pré-geração anda a cerca de 18 chunks por segundo, contra 22 | Rodada 21 e régua 7 | Medir no computador do dono. Se pesar, baixar o nível de precisão do mod (`terrainAccuracyLevel`) ou tirar a camada `c2d-riachos` |
| 21 | O instalador do packwiz pergunta a versão dele à API do GitHub, sem conta. Nos executores do GitHub a pergunta às vezes volta 403. No cliente de teste foi contornado. O servidor de teste (imagem itzg) ainda faz a pergunta e pode falhar de vez em quando | Rodada 22 | Se um teste de servidor falhar com 403, repetir a rodada. No computador do dono não acontece |
| 22 | O True Darkness Biomes registra um erro na primeira abertura: procura o arquivo `darkness-biomes.json`, que ele mesmo cria depois. O jogo segue | Rodada 23 | Nenhum. Fica anotado para não confundir ao ler o log |
| 23 | O Distant Horizons avisa no chat, a cada entrada, que o coletor de lixo G1 do Java pode causar engasgos, e recomenda o ZGC | Rodada 23, visto na foto de tela | O `docs/JOGAR.md` manda pôr `-XX:+UseZGC -XX:+ZGenerational` nos argumentos do Java da instância. NÃO TESTEI o efeito |
| 24 | O pacote Fresh Animations vem ligado pelas opções de fábrica, pelo nome do arquivo. Quando a versão do pacote mudar, o nome muda e o pacote desliga sozinho numa instância nova | Rodada 25 | Ao atualizar o pacote, corrigir o nome em `comum/config/yosbr/options.txt` |
| 25 | As fotos do teste não mostram paisagem: o jogo de teste sai antes de desenhar os chunks de longe, e a renderização é por software. Horizonte, FPS e beleza seguem sem conferência automática | Rodada 26 | Depende do dono olhar. Uma cena mais longa exigiria mod de teste com código |
| 26 | A cópia da pasta `config` em cada teste faz o ramo de relatórios crescer alguns megabytes por rodada | Rodada 21 | Limpar o ramo `ci-relatorios` de tempos em tempos, guardando as réguas |
| 29 | O jogo de teste executa os testes que alguns mods trazem dentro do próprio arquivo. Um teste do Rustling Leaves (folha que flutua na água) reprovou na cena de chuva do pack a e derrubou o resultado, com o jogo funcionando | Rodada 30 | Desligar a execução de testes embutidos no cliente de teste (`-DMcRuntimeGameTest=false`) na próxima rodada que mexer em ferramenta. Ver no jogo se folha caída na água some com chuva |
| 31 | O Streams Reflowing tem suporte só parcial no Exotic Worlds, e a tabela do autor não diz o que quebra na emenda do mundo | Leitura da documentação, rodada 31 | Ver no mapa do planeta inteiro se rios e riachos atravessam a emenda |

## Resolvidos

| # | Problema | Causa | Correção | Rodada |
| --- | --- | --- | --- | --- |
| 30 | O teste de instalação em Windows do pack inteiro falhava em meio minuto sem publicar relatório (commits `34a1944` e `36da64c`) | A instalação em si estava boa. O que falhava era a publicação do relatório feita de dentro do Windows, que baixava o ramo de relatórios inteiro. O motivo exato não foi lido no log | O fluxo passou a entregar o relatório a um Linux, que publica, e a mostrar o motivo quando o repositório não baixa. Refeito no commit `0c16dab`: pack a inteiro instalado, 51 mods, 161 MB, 8 segundos | Rodada 31 |
| 1 | O fluxo do GitHub Actions nunca tinha rodado | Era novo | Passou inteiro na primeira tentativa | 1 |
| 4 | Cliente de teste preso ao entrar no mundo | O Chunksmith pré-gera 4.096 blocos de raio ao abrir um mundo novo, por padrão | Sobreposição de teste desliga a pré-geração só no teste. O pack passa a entregar raio de 2.048 | 2 e 3 |
| 12 | O teste de cliente do pack a deu OK sem nenhum mod instalado | O instalador do pack falhou e o roteiro de teste seguiu em frente. A causa da falha do instalador não ficou no relatório | O teste agora para se a instalação falhar, confere a quantidade de mods na pasta, no cliente e no servidor, e mostra o fim do log de instalação | 7 e 8 |
| 9 | Exceção do NeoForge no cliente do pack a, a cada recarga de dados da prévia | World Preview 1.5.9 junto com o UltraTerraForged | World Preview retirado dos packs com UltraTerraForged, que já tem prévia própria | 5 a 14 |
| 5 | Aviso do Chunksmith no servidor | Distant Horizons instalado no servidor dedicado | Distant Horizons marcado como só de cliente em `camadas/ajustes.txt` | 2 e 3 |
| 19 | As opções de fábrica do pack (teclas e pacote de recursos) eram ignoradas pelo jogo, com "Failed to load options" | O arquivo `config/yosbr/options.txt` não tinha a linha `version:`. O jogo trata arquivo sem versão como antigo, tenta converter as teclas de número para nome e desiste do arquivo inteiro. O teste não via porque a ação de teste cria o `options.txt` antes do jogo | Linha `version:3955` no começo do arquivo. O teste passou a copiar as opções de fábrica como o YOSBR faz numa instância nova | 25 e 26 |
| 27 | Cliente de teste nem abriu depois da entrada das fotos de tela | A instalação do ImageMagick, em segundo plano, disputou a trava do `apt` com o passo que abre o jogo | Instalação feita antes, no preparo do teste | 21 |
| 28 | Instalação do pack no cliente de teste parou com erro 403 | Limite da API do GitHub por endereço, na pergunta de versão do instalador do packwiz | O teste baixa o instalador como arquivo comum e roda sem procurar atualização | 22 |
