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
| 14 | As teclas entregues pelo YOSBR (inventário em Tab, coleta em E, lista de jogadores em P) não podem ser conferidas no teste automático. NÃO TESTEI | Rodada 13 | Conferir no computador do dono, numa instância nova |
| 15 | A coleta por tecla do ItemPhysic não consulta o tamanho de item do DayZ Inventory. NÃO TESTEI o que acontece com item que não cabe | Rodada 13 | Conferir no jogo. Saídas previstas na etapa 4 do plano |
| 16 | O First Aid New mostra um aviso de tela cheia na primeira entrada de cada jogador num mundo, sobre a regra de nocaute, e não tem opção para desligar | Rodada 17 | Decidir com o dono se o aviso fica. No teste automático a tela é fechada sozinha |
| 17 | O Cold Sweat 2.4.5 registra um erro na carga: a integração dele com o mod de sede pede a versão 3.0.0, e o pack usa o Thirst Was Taken 2.1.5. O jogo segue, sem o frio e o calor mexerem na sede | Rodadas 17 e 18 | Ver no jogo se faz falta. Trocar o mod de sede tiraria a barra de sede do painel do DayZ Inventory |
| 18 | O teste de cliente roda sem o First Aid New, porque o aviso dele só fecha com clique. O lado cliente do mod fica sem teste automático | Rodada 19 | Conferir no computador do dono |
| 6 | A pré-geração ao abrir o mundo segura o jogador até acabar. O raio desceu de 2.048 para 1.024 blocos (cerca de 16.600 chunks) para a espera da primeira entrada ficar em poucos minutos. NÃO TESTEI o tempo num computador de jogo | Rodadas 3 e 16 | Medir no computador do dono e ajustar o raio |

## Resolvidos

| # | Problema | Causa | Correção | Rodada |
| --- | --- | --- | --- | --- |
| 1 | O fluxo do GitHub Actions nunca tinha rodado | Era novo | Passou inteiro na primeira tentativa | 1 |
| 4 | Cliente de teste preso ao entrar no mundo | O Chunksmith pré-gera 4.096 blocos de raio ao abrir um mundo novo, por padrão | Sobreposição de teste desliga a pré-geração só no teste. O pack passa a entregar raio de 2.048 | 2 e 3 |
| 12 | O teste de cliente do pack a deu OK sem nenhum mod instalado | O instalador do pack falhou e o roteiro de teste seguiu em frente. A causa da falha do instalador não ficou no relatório | O teste agora para se a instalação falhar, confere a quantidade de mods na pasta, no cliente e no servidor, e mostra o fim do log de instalação | 7 e 8 |
| 9 | Exceção do NeoForge no cliente do pack a, a cada recarga de dados da prévia | World Preview 1.5.9 junto com o UltraTerraForged | World Preview retirado dos packs com UltraTerraForged, que já tem prévia própria | 5 a 14 |
| 5 | Aviso do Chunksmith no servidor | Distant Horizons instalado no servidor dedicado | Distant Horizons marcado como só de cliente em `camadas/ajustes.txt` | 2 e 3 |
