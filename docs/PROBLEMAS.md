# Problemas

Abertos em cima, resolvidos embaixo. Cada linha diz onde apareceu e o que foi feito.

## Abertos

| # | Problema | Onde apareceu | Próximo passo |
| --- | --- | --- | --- |
| 2 | Four Winds Roadworks, Cinematic: Beginning e ReTerraForged: From the Ashes não apareceram na busca do Modrinth com filtro de 1.21.1 e NeoForge | Rodada 1 | Procurar pelo identificador do CurseForge quando a camada de cada um entrar |
| 3 | O Turbo for Distant Horizons pedia a linha 3.3 do Distant Horizons, e o pack está com a 3.5.0 | Leitura do README | Testar na camada `c3b-turbo` |
| 7 | UltraTerraForged não está no Modrinth. Vem da release do GitHub, por endereço direto. Sem atualização automática pelo packwiz | Rodada 4 | Trocar para a plataforma quando a página for aprovada |
| 8 | Licença do ItemPhysic diverge: LGPL-2.1-only no Modrinth, LGPL versão 3 no arquivo do repositório | Rodada 4 | Só importa se houver derivado. Conferir com o autor nesse caso |
| 9 | No cliente do pack a, o World Preview 1.5.9 dispara uma exceção do NeoForge ao recarregar dados para a prévia (`DataMapLoader`, resultado nulo). O jogo segue e entra no mundo | Rodadas 5 e 6 | Ver se aparece no pack b. Se a prévia do UltraTerraForged bastar, tirar o World Preview do pack a |
| 10 | No pack a, a seed 3 põe o ponto de nascimento no meio do oceano (99% de água em 3.072 blocos) | Régua 1 | Se o pack a for escolhido, ver se a configuração do gerador ou a busca de nascimento resolve |
| 11 | No pack b, em 5 de 10 seeds mais da metade da área em volta do nascimento é mar | Régua 1 | Se o pack b for escolhido, ajustar as opções de continente do Tectonic |
| 13 | No cliente de teste do pack base, o Distant Horizons 3.5.0 registra `LodQuadTree shouldn't be updating renderSections below the expected detail level`. O jogo segue | Rodada 9 | Ver se aparece no computador do dono. O executor do GitHub não tem placa de vídeo |
| 6 | Os números da pré-geração ao abrir o mundo (raio de 2.048, horizonte a partir de 1.024) são um ponto de partida. NÃO TESTEI o tempo que levam | Rodada 3 | Medir no computador do dono e ajustar |

## Resolvidos

| # | Problema | Causa | Correção | Rodada |
| --- | --- | --- | --- | --- |
| 1 | O fluxo do GitHub Actions nunca tinha rodado | Era novo | Passou inteiro na primeira tentativa | 1 |
| 4 | Cliente de teste preso ao entrar no mundo | O Chunksmith pré-gera 4.096 blocos de raio ao abrir um mundo novo, por padrão | Sobreposição de teste desliga a pré-geração só no teste. O pack passa a entregar raio de 2.048 | 2 e 3 |
| 12 | O teste de cliente do pack a deu OK sem nenhum mod instalado | O instalador do pack falhou e o roteiro de teste seguiu em frente. A causa da falha do instalador não ficou no relatório | O teste agora para se a instalação falhar, confere a quantidade de mods na pasta, no cliente e no servidor, e mostra o fim do log de instalação | 7 e 8 |
| 5 | Aviso do Chunksmith no servidor | Distant Horizons instalado no servidor dedicado | Distant Horizons marcado como só de cliente em `camadas/ajustes.txt` | 2 e 3 |
