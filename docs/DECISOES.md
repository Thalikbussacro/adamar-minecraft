# Decisões

Uma entrada por decisão, da mais nova para a mais antiga.

## 01/01/2027. Montagem e teste pelo GitHub Actions

- **Decisão**: a parte de rede da montagem (conferir, baixar e abrir o jogo em teste) roda no GitHub Actions.
- **Motivo**: o ambiente de nuvem do agente não alcança Modrinth, CurseForge, o Maven do NeoForge nem os servidores da Mojang. O computador do dono não fica ligado o tempo todo.
- **Ferramentas reaproveitadas**: packwiz e packwiz-installer (MIT), imagem `itzg/minecraft-server` para o servidor, ação `headlesshq/mc-runtime-test` (MIT) para o cliente.
- **Limite**: o teste automático só prova que o pack abre e carrega um mundo. Aparência, FPS, menus e cenas dependem de placa de vídeo e são conferidos no computador do dono.

## 01/01/2027. Base

- **Decisão**: Minecraft 1.21.1, NeoForge 21.1.x, Java 21.
- **Motivo**: seção 4 do documento de pesquisa. É consenso dos quatro documentos comparados.
