# Diário das rodadas

Da mais nova para a mais antiga. Cada entrada diz o que entrou, o que saiu no relatório e o que foi corrigido.

## Rodada 4. 01/01/2027 09:01

- **Ramo**: `main`.
- **Entrou**:
  - Reorganização: três packs lado a lado (`packs/base`, `packs/a`, `packs/b`) no lugar de ramos. Motivo em `docs/DECISOES.md`.
  - Camada `c4-itens-inventario` nos três packs: CreativeCore, ItemPhysic, DayZ Inventory e YOSBR.
  - Pack a: UltraTerraForged e World Preview. Servidor com `level-type=ultraterraforged:ultraterraforged`.
  - Pack b: Lithostitched, Tectonic, Dynamic Waters e World Preview.
  - Amostra pequena do mundo gerado pelo servidor, para desenvolver o leitor de mapas.
- **Resultado**: aguardando.

## Rodada 3. 01/01/2027 08:55

- **Ramo**: `main`.
- **Entrou**: correções da rodada 2, sem mod novo. Distant Horizons só no cliente. Configuração do Chunksmith no pack (pré-geração ao abrir o mundo com raio de 2.048 blocos e horizonte a partir de 1.024). Sobreposição de teste que desliga essa pré-geração no cliente de teste. Limite de 15 minutos para o passo que abre o jogo. Rodada nova passa a cancelar a anterior do mesmo ramo.
- **Resultado**: passou nas quatro etapas em cerca de 2 minutos. Servidor sem erro no log. Cliente entrou no mundo com o Chunksmith instalado.
- **Correção**: nenhuma.

## Rodada 2. 01/01/2027 08:41

- **Ramo**: `main`.
- **Entrou**: camada `c3-pregeracao` (Chunksmith 5.2.2). Relatórios mais curtos, sem o ruído esperado de um executor sem conta e sem som.
- **Resultado**: montagem OK, servidor OK, cliente preso.
  - Servidor: carregou em 9,8 segundos. O Chunksmith escreveu um aviso grande no log: com ele, o Distant Horizons não deve ficar no servidor dedicado.
  - Cliente: não terminou em 12 minutos. Causa lida no código do Chunksmith: a pré-geração ao abrir o mundo vem ligada, com raio de 4.096 blocos, cerca de 205 mil chunks, e segura a entrada atrás de uma tela de progresso.
- **Correção**: rodada 3.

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
