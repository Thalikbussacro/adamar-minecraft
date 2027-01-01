# Painel do projeto

Atualizado em 01/01/2027 13:10, horário de Brasília. Gerado por `ferramentas/painel.py` a partir de `docs/painel.json`.

## Onde estamos

**Etapa 2: o dono escolheu o UltraTerraForged e a afinação dos rios está rodando.** Pedido do dono: riacho, rio médio e rio largo, e não só o rio fino em cânion. A configuração da etapa 4 (coleta por tecla, tamanho de item, teclas) já está nos packs. Ainda não há versão jogada pelo dono.

## Situação das camadas

| Camada | Conteúdo | Ramo | Situação |
| --- | --- | --- | --- |
| c1-desempenho | Sodium 0.8.15, Lithium 0.15.4, FerriteCore, ModernFix, spark, Distant Horizons 3.5.0 | base, a, b | OK na rodada 1 |
| c3-pregeracao | Chunksmith 5.2.2 | base, a, b | OK na rodada 3 |
| c4-itens-inventario | CreativeCore 2.13.59, ItemPhysic 1.8.19, DayZ Inventory 2.1.0, YOSBR 0.1.2.1 | base, a, b | OK na rodada 4 |
| c2a-terreno-ultraterraforged | UltraTerraForged 1.0.5 | a, a2, a3, a4 | Gerador escolhido pelo dono. World Preview retirado na rodada 14 |
| c2b-terreno-tectonic | Lithostitched, Tectonic, Dynamic Waters, World Preview 1.5.9 | b | Reserva. OK na rodada 9 |
| c2c-terreno-reterraforged | Reserva de terreno | a criar | Sem identificador no Modrinth |
| c3b-turbo | Turbo for Distant Horizons | a criar | A fazer, como teste |

Situações possíveis: A fazer, Na rodada N, OK (abriu em servidor e em cliente de teste), FALHA, Aceito em jogo (o dono jogou e aprovou).

## Última rodada

Rodadas 10 a 14: decisão do gerador registrada, preset de fábrica lido, três variações de rio criadas (a2, a3, a4), configuração da etapa 4 entregue e World Preview retirado dos packs com UltraTerraForged. Todos os testes passaram. A régua 4 compara as variações de rio em seis seeds.

## Próximos passos

1. Ler a régua 4 e levar ao dono os mapas das variações de rio.
2. Fechar o preset do projeto e validar com dez seeds novas.
3. Consolidar um pack só para o dono abrir no Prism Launcher (`docs/JOGAR.md`).

## Depende do dono

- Quando a régua 4 fechar: olhar os mapas e dizer qual variação de rio agrada.
- Depois: instalar o Prism Launcher e abrir o pack, para conferir o que o teste automático não vê.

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
