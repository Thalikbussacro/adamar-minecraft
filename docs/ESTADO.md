# Painel do projeto

Atualizado em 01/01/2027 08:55, horário de Brasília. Gerado por `ferramentas/painel.py` a partir de `docs/painel.json`.

## Onde estamos

**Etapa 1 de 14: desempenho e horizonte.** O teste automático funciona do começo ao fim. O pack abre em servidor e em cliente de teste com a camada de desempenho. Ainda não há versão para jogar.

## Situação das camadas

| Camada | Conteúdo | Ramo | Situação |
| --- | --- | --- | --- |
| c1-desempenho | Sodium 0.8.15, Lithium 0.15.4, FerriteCore, ModernFix, spark, Distant Horizons 3.5.0 | main | OK na rodada 1 |
| c3-pregeracao | Chunksmith 5.2.2 | main | Servidor OK. Cliente em correção na rodada 3 |
| c4-itens-inventario | CreativeCore, ItemPhysic, DayZ Inventory, YOSBR | main | A fazer |
| c2a-terreno-ultraterraforged | Finalista A: UltraTerraForged, World Preview | variante-a | A fazer |
| c2b-terreno-tectonic | Finalista B: Lithostitched, Tectonic, Dynamic Waters, World Preview | variante-b | A fazer |
| c2c-terreno-reterraforged | Reserva de terreno | a criar | Sem identificador no Modrinth |
| c3b-turbo | Turbo for Distant Horizons | a criar | A fazer, como teste |

Situações possíveis: A fazer, Na rodada N, OK (abriu em servidor e em cliente de teste), FALHA, Aceito em jogo (o dono jogou e aprovou).

## Última rodada

Rodada 3, em andamento: correções da rodada 2. Na rodada 2 o servidor passou e o cliente ficou preso na pré-geração que o Chunksmith faz ao abrir um mundo novo.

## Próximos passos

1. Rodada 3: itens no chão e inventário em grade.
2. Rodada 4: ramos `variante-a` e `variante-b`, com os dois geradores de terreno.
3. Teste de mundo: pré-gerar uma área por seed e publicar o mapa visto de cima, para comparar os geradores.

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
