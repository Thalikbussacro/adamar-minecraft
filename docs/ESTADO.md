# Painel do projeto

Atualizado em 01/01/2027 13:54, horário de Brasília. Gerado por `ferramentas/painel.py` a partir de `docs/painel.json`.

## Onde estamos

**Etapa 2: gerador escolhido e rios afinados. Falta validar com seeds novas e o dono jogar.** O pack a é o pack do projeto: UltraTerraForged com o preset "Adamar", de rio grande, mais a configuração da etapa 4. O pack b fica de reserva e o base de controle.

## Situação das camadas

| Camada | Conteúdo | Ramo | Situação |
| --- | --- | --- | --- |
| c1-desempenho | Sodium 0.8.15, Lithium 0.15.4, FerriteCore, ModernFix, spark, Distant Horizons 3.5.0 | base, a, b | OK na rodada 1 |
| c3-pregeracao | Chunksmith 5.2.2 | base, a, b | OK na rodada 3 |
| c4-itens-inventario | CreativeCore 2.13.59, ItemPhysic 1.8.19, DayZ Inventory 2.1.0, YOSBR 0.1.2.1 | base, a, b | OK na rodada 4 |
| c2a-terreno-ultraterraforged | UltraTerraForged 1.0.5, com o preset "Adamar" em `presets/` | a | Gerador escolhido pelo dono. Rios afinados nas réguas 4 e 5 |
| c2b-terreno-tectonic | Lithostitched, Tectonic, Dynamic Waters, World Preview 1.5.9 | b | Reserva. OK na rodada 9 |
| c2c-terreno-reterraforged | Reserva de terreno | a criar | Sem identificador no Modrinth |
| c3b-turbo | Turbo for Distant Horizons | a criar | A fazer, como teste |

Situações possíveis: A fazer, Na rodada N, OK (abriu em servidor e em cliente de teste), FALHA, Aceito em jogo (o dono jogou e aprovou).

## Última rodada

Réguas 4 e 5: duas afinações dos rios do UltraTerraForged. O preset do projeto ficou com rio principal de 25 a 40 blocos de largura, afluentes e riachos, curso contínuo mediano de 2.810 blocos e nenhum nascimento no oceano. As variantes de teste saíram do repositório. A régua 6 valida o pack a com dez seeds novas.

## Próximos passos

1. Ler a régua 6, de validação.
2. Entregar o pack a para o dono abrir no Prism Launcher (`docs/JOGAR.md`).
3. Com o retorno do dono, fechar as etapas 2, 3 e 4 e abrir a etapa 5.

## Depende do dono

- Dizer se o rio grande agrada ou se prefere a alternativa mais estreita (a5).
- Instalar o Prism Launcher e abrir o pack a, seguindo `docs/JOGAR.md`. É o primeiro teste dentro do jogo.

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
