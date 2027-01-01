# Painel do projeto

Atualizado em 01/01/2027 12:34, horário de Brasília. Gerado por `ferramentas/painel.py` a partir de `docs/painel.json`.

## Onde estamos

**Etapa 2: a régua de mundo está pronta e a escolha do gerador está com o dono.** Trinta mundos foram gerados e medidos, dez seeds em cada gerador. As camadas das etapas 1, 3 e 4 abrem em servidor e em cliente de teste nos três packs. Ainda não há versão jogada pelo dono.

## Situação das camadas

| Camada | Conteúdo | Ramo | Situação |
| --- | --- | --- | --- |
| c1-desempenho | Sodium 0.8.15, Lithium 0.15.4, FerriteCore, ModernFix, spark, Distant Horizons 3.5.0 | base, a, b | OK na rodada 1 |
| c3-pregeracao | Chunksmith 5.2.2 | base, a, b | OK na rodada 3 |
| c4-itens-inventario | CreativeCore 2.13.59, ItemPhysic 1.8.19, DayZ Inventory 2.1.0, YOSBR 0.1.2.1 | base, a, b | OK na rodada 4 |
| c2a-terreno-ultraterraforged | UltraTerraForged 1.0.5, World Preview 1.5.9 | a | OK na rodada 5. Um erro do World Preview no cliente, sem parar o jogo |
| c2b-terreno-tectonic | Lithostitched, Tectonic, Dynamic Waters, World Preview 1.5.9 | b | OK na rodada 4 |
| c2c-terreno-reterraforged | Reserva de terreno | a criar | Sem identificador no Modrinth |
| c3b-turbo | Turbo for Distant Horizons | a criar | A fazer, como teste |

Situações possíveis: A fazer, Na rodada N, OK (abriu em servidor e em cliente de teste), FALHA, Aceito em jogo (o dono jogou e aprovou).

## Última rodada

Rodada 9 e régua 3: os seis testes passaram com a contagem de mods conferida, e os trinta mundos foram medidos com a medição final. Pontos das metas automáticas, de 60: base 5, a 26, b 22. Nenhuma vila flutuando. Resultado em `docs/REGUA.md` e, com os mapas, em [REGUA.md](https://github.com/Thalikbussacro/adamar-minecraft/blob/ci-relatorios/REGUA.md) no ramo `ci-relatorios`.

## Próximos passos

1. Receber do dono a escolha do gerador, ou o pedido de afinar os dois e comparar de novo.
2. Afinar o gerador escolhido: rios mais largos no a, ou menos mar no b.
3. Montar a camada de sobrevivência (`c5-sobrevivencia`), que vale para qualquer gerador.

## Depende do dono

- Olhar os dois quadros de mapas e escolher o gerador de terreno. A nota orienta, a escolha é de gosto.
- Se quiser ver dentro do jogo antes: `docs/JOGAR.md` (NÃO TESTEI no Windows).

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
