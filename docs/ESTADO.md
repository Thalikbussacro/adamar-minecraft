# Painel do projeto

Atualizado em 01/01/2027 09:01, horário de Brasília. Gerado por `ferramentas/painel.py` a partir de `docs/painel.json`.

## Onde estamos

**Etapas 1 a 4 em montagem.** O teste automático funciona do começo ao fim. O pack base abre em servidor e em cliente de teste com desempenho, horizonte e pré-geração. Ainda não há versão para jogar.

## Situação das camadas

| Camada | Conteúdo | Ramo | Situação |
| --- | --- | --- | --- |
| c1-desempenho | Sodium 0.8.15, Lithium 0.15.4, FerriteCore, ModernFix, spark, Distant Horizons 3.5.0 | base, a, b | OK na rodada 1 |
| c3-pregeracao | Chunksmith 5.2.2 | base, a, b | OK na rodada 3 |
| c4-itens-inventario | CreativeCore, ItemPhysic, DayZ Inventory, YOSBR | base, a, b | Na rodada 4 |
| c2a-terreno-ultraterraforged | UltraTerraForged, World Preview | a | Na rodada 4 |
| c2b-terreno-tectonic | Lithostitched, Tectonic, Dynamic Waters, World Preview | b | Na rodada 4 |
| c2c-terreno-reterraforged | Reserva de terreno | a criar | Sem identificador no Modrinth |
| c3b-turbo | Turbo for Distant Horizons | a criar | A fazer, como teste |

Situações possíveis: A fazer, Na rodada N, OK (abriu em servidor e em cliente de teste), FALHA, Aceito em jogo (o dono jogou e aprovou).

## Última rodada

Rodada 4, em andamento: itens no chão e inventário no pack base, e os dois geradores de terreno nos packs a e b. A rodada 3 passou inteira.

## Próximos passos

1. Ler a rodada 4 e corrigir o que falhar.
2. Teste de mundo: pré-gerar uma área por seed em cada pack e publicar o mapa visto de cima.
3. Comparar os geradores com a régua da etapa 2 e levar os mapas ao dono.

## Depende do dono

- Nada neste momento.
- Mais à frente: olhar os mapas dos mundos e escolher o gerador de terreno. Instalar o Prism Launcher no computador para jogar.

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
