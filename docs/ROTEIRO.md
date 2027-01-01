# Roteiro

As quinze etapas do plano, com a situação de cada uma. O detalhe de cada etapa está na seção 10 do documento de pesquisa.

| Etapa | Nome | Código próprio | O que se vê no fim | Situação |
| --- | --- | --- | --- | --- |
| 0 | Bancada | Não | Repositório criado e teste automático funcionando | Em andamento |
| 1 | Desempenho e horizonte | Não | Jogo original com horizonte distante | Em andamento |
| 2 | Mundo | Não | Gerador de terreno escolhido por régua comum | Gerador escolhido pelo dono, rios afinados e preset validado em dez seeds novas (`docs/REGUA.md`). Falta o dono aprovar dentro do jogo Em 01/01/2027 o dono pediu mundo finito que dá a volta, clima por latitude, clima vivo e lista de corte de biomas: pesquisa em `docs/MUNDO_VIVO.md`, experiências nos packs m e c |
| 3 | Criação de mundo com prévia e pré-geração | Não | Ver o mapa, criar, entrar com horizonte pronto | Montada: prévia do próprio gerador e pré-geração de 1.024 blocos ao entrar. NÃO TESTEI dentro do jogo |
| 4 | Itens no chão, tecla de coleta e inventário | Não | Item deitado no chão, E para pegar, Tab para a vizinhança | Montada e configurada. Servidor e cliente de teste abrem. NÃO TESTEI as teclas nem a coleta dentro do jogo |
| 5 | Cara nova | Não (arte sim) | Menu, carregamento e HUD com identidade própria | A parte de som, luz e ambiente foi adiantada a pedido do dono e está no pack (`docs/AMBIENTACAO.md`). Menu, carregamento e HUD esperam a direção visual do dono |
| 6 | Introdução, versão sem código | Não | Primeira entrada com portal, texto e queda | A fazer |
| 7 | Sobrevivência e campo com mods prontos | Não | Fome, sede, frio, ferimento, plantio e forja jogáveis | Adiantada a pedido do dono. Dois lotes dentro: sobrevivência (temperatura, sede, ferimento, começo de jogo) e campo (estações, cozinha, comida que estraga). Carregam em servidor e cliente de teste. NÃO TESTEI dentro do jogo |
| 8 | Mundo habitado | Não | Estradas, construções de teste, fauna, gente | A fazer |
| 9 | Primeiro código | Sim | Projeto de mods e testes automáticos | A fazer |
| 10 | Chegada e Gênese próprias | Sim | Criação de mundo e introdução com a cara do projeto | A fazer |
| 11 | Inventário e Sobrevivência próprios | Sim | Regras do dono no lugar dos mods prontos | A fazer |
| 12 | Servidor e amigos | Não | Amigos entram e recebem o pack sozinhos | A fazer |
| 13 | Conteúdo do cenário | Sim e dados | Ruínas, vilas, masmorras, história | A fazer. O caminho de adaptação dos mods ao cenário está proposto em `docs/ADAPTACAO.md` |
| 14 | Port para a linha 26 | Sim | Mesma experiência na versão nova | A fazer |

## O que o teste automático prova e o que não prova

| Conferência | Teste automático | Computador do dono |
| --- | --- | --- |
| O mod existe e tem versão para 1.21.1 NeoForge | Sim | |
| As dependências fecham | Sim | |
| O servidor carrega com o pack | Sim | |
| O jogo abre e entra num mundo | Sim | |
| Erros e avisos no log | Sim | |
| Aparência do mundo, rios, estepes | Em parte: mapa visto de cima e medidas de rio, campo e travessia | Sim |
| Vilas encaixadas no terreno | Sim, pela régua | Sim |
| FPS e travadas | Não | Sim |
| Menus, teclas, cena de chegada | Não | Sim |

A primeira prova do projeto são as etapas 0 a 4. Ela só fica **aceita** quando o dono jogar.
