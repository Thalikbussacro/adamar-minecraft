# Painel do projeto

Atualizado em 02/01/2027 11:13, horário de Brasília. Gerado por `ferramentas/painel.py` a partir de `docs/painel.json`.

## Onde estamos

**WorldGenesis 0.3.1 abriu em servidor dedicado e cliente de teste em 02/01/2027.** Atlas ativo e entrada junto à origem comprovados. O ensaio fica na branch variante-worldgenesis. A [evidência](WORLDGENESIS.md) registra as limitações. **Em pausa, a pedido do dono, desde 01/01/2027 às 21h45. O pack a está pronto e o dono vai rodá-lo no computador dele.** O que ficou provado da direção nova: o mundo em toro fecha na emenda com o terreno do pack, a lista de corte de biomas funciona sem mod, o clima do pack segue a latitude, e a quantidade de continentes sai por parâmetro. Decisões do dono: todos os biomas do jogo ficam, cerca de sete continentes, arranjo só por parâmetro por agora, mundo grande depois. O tempo por região (LocalizedWeather) está no pack c, de teste, por um travamento ao fechar o mundo em oito entradas. Vento visível, horizonte em segundos e vegetação refeita também estão em packs de teste. Pesquisa e resultados em `docs/MUNDO_VIVO.md`. Adaptação ao cenário em `docs/ADAPTACAO.md`. Nada foi jogado ainda.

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
| c14-mundo-redondo | Exotic Worlds 1.7.9, toro de 3.072 blocos | m (experiência) | Passou: planeta inteiro gerado e medido duas vezes (rodada 31 e régua 8). O chão fecha na emenda. Decisão de forma e tamanho com o dono |
| c15-clima-vivo | LocalizedWeather 1.4.3 | c (experiência) | Um travamento ao fechar o mundo em oito entradas com o mod (problema 35). Fica no pack c até repetir mais testes |
| c15b-vento | Windy 1.1.1, só no cliente | w (experiência) | Cliente abriu na rodada 32. Entra na base na próxima rodada |
| c16-vegetacao | Geophilic 3.8 | g (experiência) | Régua 9: terreno idêntico ao do pack a, vegetação diferente em um terço do mapa, pré-geração 9% mais lenta. Falta o dono ver no jogo |
| c2c-terreno-reterraforged | Reserva de terreno | a criar | Sem identificador no Modrinth |
| c3b-turbo | Turbo for Distant Horizons 1.8.0, só no cliente | t (experiência) | Cliente abriu na rodada 32. Falta ver no jogo se ele lê o terreno do pack |
| corte de biomas | `ferramentas/biomas.py`, provado na régua 8 | guardado | O dono decidiu manter todos os biomas do jogo. Serve para bioma fantasioso de mod |
| arranjo de continentes | Planetas de teste com parâmetros de continente diferentes | n5, n6 e bt (experiência) | Rodada 34: a quantidade obedece ao parâmetro (7 continentes), o tamanho varia pouco. Rodada 35 em andamento |

Situações possíveis: A fazer, Na rodada N, OK (abriu em servidor e em cliente de teste), FALHA, Aceito em jogo (o dono jogou e aprovou).

## Última rodada

WorldGenesis 0.3.1 (commit 00abd815), montagem OK, núcleo e Java OK, servidor e cliente OK nos testes da variante. Demais réguas da rodada ainda executavam às 11h11. Rodada 35 enviada e não lida: planeta n5 em três seeds, n6 e um planeta de referência com o terreno reserva. Os relatórios ficam no ramo `ci-relatorios`, pasta do commit `8a6d27a`. Rodada 34: sete continentes saem por parâmetro, de tamanhos parecidos. Rodada 33: o pack a passou em servidor, cliente, chuva e noite.

## Próximos passos

1. Concluir as réguas em curso e medir a correspondência do atlas com os blocos do WorldGenesis, sem promover à main.
2. Receber o retorno do dono sobre o pack a dentro do jogo, pelo roteiro de 15 minutos do `docs/JOGAR.md`.
3. Ao retomar o mundo: ler a rodada 35, escolher arranjo de continentes e seed com o dono, depois o tamanho do mundo.
4. Pôr de pé o mod de dados do pack, com o tipo de mundo (forma, tamanho e continentes) como primeiro uso.
5. Levar o vento (Windy) para a base e decidir sobre o horizonte pelo ruído e a vegetação refeita depois de o dono ver no jogo.
6. Repetir o teste do clima vivo antes de voltar a pôr no pack a (problema 35).
7. Criaturas, armas, ofícios e estruturas ficam para depois, por pedido do dono.

## Depende do dono

- Abrir o pack a pelo Prism Launcher, seguindo `docs/JOGAR.md`. É o primeiro teste dentro do jogo.
- Seguir o roteiro de 15 minutos do `docs/JOGAR.md` e mandar as notas, com o tempo da primeira entrada no mundo.
- Se quiser ver o clima vivo: abrir o pack c numa segunda instância, num mundo de teste (`docs/JOGAR.md`, seção "Pack c").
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
