# Painel do projeto

Atualizado em 01/01/2027 14:45, horário de Brasília. Gerado por `ferramentas/painel.py` a partir de `docs/painel.json`.

## Onde estamos

**O pack a está pronto para o primeiro teste do dono dentro do jogo.** Terreno do UltraTerraForged com o preset "Adamar", validado em dez seeds novas. Coleta manual, inventário com tamanho de item e teclas configurados. Primeiro lote de sobrevivência dentro. Nada disso foi jogado ainda.

## Situação das camadas

| Camada | Conteúdo | Ramo | Situação |
| --- | --- | --- | --- |
| c1-desempenho | Sodium 0.8.15, Lithium 0.15.4, FerriteCore, ModernFix, spark, Distant Horizons 3.5.0 | base, a, b | OK na rodada 1 |
| c3-pregeracao | Chunksmith 5.2.2 | base, a, b | OK na rodada 3 |
| c4-itens-inventario | CreativeCore 2.13.59, ItemPhysic 1.8.19, DayZ Inventory 2.1.0, YOSBR 0.1.2.1 | base, a, b | OK na rodada 4 |
| c2a-terreno-ultraterraforged | UltraTerraForged 1.0.5, com o preset "Adamar" em `presets/` | a | Gerador escolhido pelo dono. Rios afinados nas réguas 4 e 5 |
| c2b-terreno-tectonic | Lithostitched, Tectonic, Dynamic Waters, World Preview 1.5.9 | b | Reserva. OK na rodada 9 |
| c5-sobrevivencia | Cold Sweat 2.4.5, Thirst Was Taken 2.1.5, First Aid New 1.3.8, Survivalist Essentials 6.3.1.5 | base, a, b | OK na rodada 19. Cliente testado sem o First Aid New |
| c6-campo | GlitchCore 2.1.0.2, Serene Seasons 10.1.0.9, Farmer's Delight 1.3.5, Spoiled 6.3.0 | base, a, b | OK na rodada 20 |
| c2c-terreno-reterraforged | Reserva de terreno | a criar | Sem identificador no Modrinth |
| c3b-turbo | Turbo for Distant Horizons | a criar | A fazer, como teste |

Situações possíveis: A fazer, Na rodada N, OK (abriu em servidor e em cliente de teste), FALHA, Aceito em jogo (o dono jogou e aprovou).

## Última rodada

Rodada 20: o segundo lote da etapa 7 entrou (estações, cozinha e colheita, comida que estraga). O pack a abre em servidor e em cliente de teste com 18 mods. Antes disso, a régua 6 validou o preset de terreno em dez seeds novas: rio longo e campo longo em 9 de 10.

## Próximos passos

1. Receber o retorno do dono sobre o pack dentro do jogo.
2. Terceiro lote da etapa 7: ofícios, armas e armaduras. Plantio com genética e pesca, quando houver mod escolhido.
3. Etapas 5 e 6 (menu, HUD, chegada) dependem de direção visual do dono.

## Depende do dono

- Instalar o Prism Launcher e abrir o pack a, seguindo `docs/JOGAR.md`. É o primeiro teste dentro do jogo.
- Dizer se o rio grande agrada, se o aviso do First Aid New incomoda e como ficaram as teclas (Tab, E, P).

## Como acompanhar

| O quê | Onde |
| --- | --- |
| Situação em uma tela | este arquivo |
| O que aconteceu em cada rodada | `docs/DIARIO.md` |
| Caminho inteiro, etapa por etapa | `docs/ROTEIRO.md` |
| Problemas abertos e resolvidos | `docs/PROBLEMAS.md` |
| Decisões e motivos | `docs/DECISOES.md` |
| Mods que estão no pack | `docs/MODS.md` |
| Medidas por rodada | `docs/MEDIDAS.md` |
| Relatório bruto de cada rodada | ramo `ci-relatorios` |
| Execuções do teste automático | aba Actions do repositório |
