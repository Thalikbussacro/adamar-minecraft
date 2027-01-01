# Diário das rodadas

Da mais nova para a mais antiga. Cada entrada diz o que entrou, o que saiu no relatório e o que foi corrigido.

## Rodada 1. 01/01/2027 08:35

- **Ramo**: `main`.
- **Entrou**: esqueleto do repositório, fluxo `montar e testar`, camada `c0-buscas` (só pesquisa) e camada `c1-desempenho` (Sodium, Lithium, FerriteCore, ModernFix, spark, Distant Horizons).
- **Objetivo**: provar que o fluxo funciona do começo ao fim. Montar, subir servidor, abrir cliente e publicar relatório.
- **Resultado**: aguardando.

## Antes das rodadas. 01/01/2027

- O ambiente de nuvem do agente não alcança Modrinth, CurseForge, o Maven do NeoForge nem os servidores da Mojang. Conferido duas vezes.
- Decisão de rodar a parte de rede no GitHub Actions. Ver `docs/DECISOES.md`.
- O dono criou o repositório e aceitou o EULA da Mojang para o servidor de teste.
- O roteiro de montagem foi testado fora do jogo, com um packwiz de mentira: acrescenta, não repete o que já entrou, registra falha e gera a lista de mods.
