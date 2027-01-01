# Painel do projeto

Atualizado em 01/01/2027 09:56, horário de Brasília. Gerado por `ferramentas/painel.py` a partir de `docs/painel.json`.

## Onde estamos

**Etapa 2 em andamento: comparação dos geradores de terreno.** As camadas das etapas 1, 3 e 4 estão montadas e abrem em servidor e em cliente de teste nos três packs. Ainda não há versão para jogar.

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

Rodada 6: a medição de mundo passou a cobrir rio, campo, travessia e vilas, e foi testada nos três packs com a seed 1. Em seguida foi pedida a primeira régua: dez seeds, três packs, 3.072 por 3.072 blocos por mundo. O resultado sai em [REGUA.md](https://github.com/Thalikbussacro/adamar-minecraft/blob/ci-relatorios/REGUA.md), no ramo `ci-relatorios`.

## Próximos passos

1. Ler a primeira régua e registrar o resultado em `docs/REGUA.md` e `docs/MEDIDAS.md`.
2. Levar os mapas e as medidas ao dono para a escolha do gerador.
3. Enquanto isso, montar a camada de sobrevivência e campo no pack base, que vale para qualquer gerador.

## Depende do dono

- Olhar os mapas da régua quando ela fechar e dizer qual mundo agrada mais. A nota ajuda, mas a escolha é de gosto.
- Mais à frente: instalar o Prism Launcher no computador para jogar.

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
