# Painel do projeto

Atualizado em 01/01/2027 18:16, horário de Brasília. Gerado por `ferramentas/painel.py` a partir de `docs/painel.json`.

## Onde estamos

**O pack a está pronto para o primeiro teste do dono dentro do jogo. O trabalho agora é o mundo: forma, clima, biomas e horizonte.** O dono mudou a direção em 01/01/2027: mundo finito que dá a volta, polos frios, clima que se vê chegar, biomas realistas com lista de corte e horizonte desde o início. Criaturas, armas e estruturas ficam para depois, já com a forma de adaptar ao cenário definida. A pesquisa está em `docs/MUNDO_VIVO.md` e a proposta de adaptação em `docs/ADAPTACAO.md`. Duas experiências estão rodando ao lado do pack a, sem mexer nele: o pack m (mundo em toro, com o Exotic Worlds) e o pack c (tempo por zona, com o LocalizedWeather). O pack a segue com terreno do UltraTerraForged no preset "Adamar", riachos do Streams Reflowing, coleta manual, inventário com tamanho de item, sobrevivência, campo e sete camadas de ambientação. Nada disso foi jogado ainda.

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
| c7-som | AmbientSounds 6.4.1, Sound Physics Remastered 1.5.5, The Sound of Walking 2.1.0, Cool Rain Reforged 1.0.2 | base, a, b | OK na rodada 21 |
| c8-ar | Weather Glass 0.6.3, Particle Rain 4.0.5, Particular Reforged 1.6.3, Wakes Reforged 1.4.2, Cosy Critters 0.3.3, Footsteps Trail 1.5.6 | base, a, b | OK nas rodadas 22 e 23. Gotas no vidro vistas na foto |
| c9-luz | Sodium Dynamic Lights 2.0.2, True Darkness Biomes 1.1, Firelight 1.0.4, Swinging Lanterns 2.3.0, Stellar View 0.5.3 | base, a, b | OK na rodada 23. Céu e escuro vistos na foto |
| c10-corpo | First-person Model 2.8.0, Camera Overhaul 2.1.2, 3D Skin Layers 1.12.0, Munch 1.0.6, Entity Model Features 3.3.17, pacote Fresh Animations 1.11.3 | base, a, b | OK nas rodadas 24 e 25 |
| c11-mundo-vivo | Snow Under Trees 1.7, Sit 1.4 | base, a, b | OK na rodada 25 |
| c12-shader | Iris 1.8.14-beta.1, shader Complementary Reimagined r5.10.1, desligado de fábrica | base, a, b | OK na rodada 26. NÃO TESTEI com o shader ligado |
| c2d-riachos | Streams Reflowing 2.17.5 | a | Adotado na rodada 28, depois da régua 7. Servidor e cliente de teste abrem |
| c13-folhas | Rustling Leaves 2.9.4 | base, a, b | OK na rodada 30. Um teste embutido do mod reprova na cena de chuva (problema 29) |
| c14-mundo-redondo | Exotic Worlds 1.7.9, toro de 3.072 blocos | m (experiência) | Em teste na rodada 31 |
| c15-clima-vivo | LocalizedWeather 1.4.3 | c (experiência) | Em teste na rodada 31 |
| c2c-terreno-reterraforged | Reserva de terreno | a criar | Sem identificador no Modrinth |
| c3b-turbo | Turbo for Distant Horizons | a criar | A fazer, como teste |

Situações possíveis: A fazer, Na rodada N, OK (abriu em servidor e em cliente de teste), FALHA, Aceito em jogo (o dono jogou e aprovou).

## Última rodada

Rodada 31: abertas as experiências do mundo redondo (pack m) e do clima vivo (pack c). O teste do pack m gera e mede o planeta inteiro de um toro de 3.072 blocos. A rodada 30 pôs as folhas (Rustling Leaves) no pack a e passou em seis de sete testes. O sétimo reprovou por um teste embutido do próprio mod, com o jogo funcionando.

## Próximos passos

1. Ler a rodada 31: mapa do planeta em toro, faixas de clima, emenda, e se o tempo por zona convive com os mods de chuva do pack.
2. Levar ao dono as decisões de forma, tamanho, biomas a cortar e nuvens (`docs/MUNDO_VIVO.md`, seção 6).
3. Medir o Geophilic na régua e montar a lista de corte de biomas.
4. Pôr de pé o mod de dados do pack, com o tipo de mundo como primeiro uso (`docs/ADAPTACAO.md`, seção 4).
5. Receber o retorno do dono sobre o pack a dentro do jogo, pelo roteiro de 15 minutos do `docs/JOGAR.md`.
6. Criaturas, armas, ofícios e estruturas ficam para depois, por pedido do dono.

## Depende do dono

- Instalar o Prism Launcher e abrir o pack a, seguindo `docs/JOGAR.md`. É o primeiro teste dentro do jogo.
- Seguir o roteiro de 15 minutos do `docs/JOGAR.md` e mandar as notas.
- Decidir forma e tamanho do mundo, biomas a cortar, nuvens e correntes: `docs/MUNDO_VIVO.md`, seção 6.
- Decidir dimensões, estruturas do próprio jogo, aldeões e ruínas: `docs/ADAPTACAO.md`, seção 9.
- Responder as cinco perguntas do fim do `docs/AMBIENTACAO.md`: riachos, noite escura, shader, música e regras pequenas de mundo.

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
