# Diário das rodadas

Da mais nova para a mais antiga. Cada entrada diz o que entrou, o que saiu no relatório e o que foi corrigido.

## Rodada 2. 01/01/2027 08:41

- **Ramo**: `main`.
- **Entrou**: camada `c3-pregeracao` (Chunksmith). Relatórios mais curtos, sem o ruído esperado de um executor sem conta e sem som.
- **Resultado**: aguardando.

## Rodada 1. 01/01/2027 08:35

- **Ramo**: `main`.
- **Entrou**: esqueleto do repositório, fluxo `montar e testar`, camada `c0-buscas` (só pesquisa) e camada `c1-desempenho` (Sodium, Lithium, FerriteCore, ModernFix, spark, Distant Horizons).
- **Objetivo**: provar que o fluxo funciona do começo ao fim. Montar, subir servidor, abrir cliente e publicar relatório.
- **Resultado**: passou nas quatro etapas, em cerca de 2 minutos e meio.
  - Montagem: 6 mods adicionados, nenhuma falha. Versões escolhidas pelo packwiz: Sodium 0.8.15, Lithium 0.15.4, FerriteCore 7.0.3, ModernFix 5.29.2, spark 1.10.124, Distant Horizons 3.5.0.
  - Servidor: carregou em 6,7 segundos, 20 TPS, nenhum erro no log.
  - Cliente: o jogo abriu, criou um mundo, entrou e fechou. Os três erros do log são esperados no executor: sem conta da Microsoft, sem placa de som e sem Realms.
  - Buscas: achados no Modrinth os identificadores `chunksmith`, `turbo-for-distant-horizons`, `dayz-inventory`, `yosbr-neo`, `streams-reflowing`, `thirst-was-taken` e `spoiled`. Não achados: Four Winds Roadworks, Cinematic: Beginning e ReTerraForged: From the Ashes.
- **Correção**: nenhuma necessária no fluxo.

## Antes das rodadas. 01/01/2027

- O ambiente de nuvem do agente não alcança Modrinth, CurseForge, o Maven do NeoForge nem os servidores da Mojang. Conferido duas vezes.
- Decisão de rodar a parte de rede no GitHub Actions. Ver `docs/DECISOES.md`.
- O dono criou o repositório e aceitou o EULA da Mojang para o servidor de teste.
- O roteiro de montagem foi testado fora do jogo, com um packwiz de mentira: acrescenta, não repete o que já entrou, registra falha e gera a lista de mods.
