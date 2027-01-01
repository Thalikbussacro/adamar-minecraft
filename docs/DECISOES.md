# Decisões

Uma entrada por decisão, da mais nova para a mais antiga.

## 01/01/2027. Régua de mundo automática

- **Decisão**: a comparação de geradores da etapa 2 roda no GitHub Actions, num fluxo próprio (`régua de mundo`), pedido por `regua/pedido.txt`. Cada mundo é medido por `ferramentas/mapa.py`, sem abrir o jogo.
- **Motivo**: o plano previa seguir rio em modo espectador e traçar reta à mão, em dez seeds e três variantes. Medir pelos arquivos do mundo dá o mesmo número para todos e não ocupa o dono.
- **Como as metas viraram medida**: está em `docs/REGUA.md`, com cada definição. Rio longo, campo longo e travessia são automáticos (60 dos 100 pontos). Relevo e fidelidade da prévia continuam com o dono. Desempenho é medido, mas só vira ponto quando houver piso.
- **Mundo guardado**: a leitura de cada mundo fica guardada no GitHub. Mudar a medição não obriga a gerar de novo.
- **Limite**: a régua orienta. A escolha do gerador é do dono, olhando os mapas e depois o jogo.

## 01/01/2027. Três packs lado a lado, em vez de ramos

- **Decisão**: os geradores de terreno são comparados em três packs na mesma árvore: `packs/base`, `packs/a` e `packs/b`. As camadas comuns são compartilhadas.
- **Motivo**: o plano falava em um ramo por variante. Como a montagem grava metadados de volta no repositório, ramos paralelos dariam conflito a cada junção. Packs lado a lado rodam na mesma rodada e ficam sempre iguais no que é comum.
- **Efeito**: uma rodada testa os três. A diferença entre o resultado de `base` e o de uma variante aponta direto para a camada de terreno.

## 01/01/2027. Distant Horizons só no cliente

- **Decisão**: com o Chunksmith no pack, o Distant Horizons fica marcado como mod só de cliente.
- **Motivo**: aviso do próprio Chunksmith no log do servidor, na rodada 2. Ele monta os dados de horizonte no servidor e entrega ao cliente de cada jogador.
- **Fonte**: log do servidor de teste e código do Chunksmith (GPL-3.0).

## 01/01/2027. Pré-geração ao abrir o mundo

- **Decisão**: o pack entrega o Chunksmith com pré-geração ligada ao abrir um mundo novo, raio de 2.048 blocos e horizonte a partir de 1.024.
- **Motivo**: o padrão do mod é 4.096 blocos, cerca de 205 mil chunks, grande demais para uma primeira entrada. O pedido do dono é pré-gerar só o começo.
- **Situação**: ponto de partida. NÃO TESTEI o tempo. Ajustar no computador do dono.

## 01/01/2027. Montagem e teste pelo GitHub Actions

- **Decisão**: a parte de rede da montagem (conferir, baixar e abrir o jogo em teste) roda no GitHub Actions.
- **Motivo**: o ambiente de nuvem do agente não alcança Modrinth, CurseForge, o Maven do NeoForge nem os servidores da Mojang. O computador do dono não fica ligado o tempo todo.
- **Ferramentas reaproveitadas**: packwiz e packwiz-installer (MIT), imagem `itzg/minecraft-server` para o servidor, ação `headlesshq/mc-runtime-test` (MIT) para o cliente.
- **Limite**: o teste automático só prova que o pack abre e carrega um mundo. Aparência, FPS, menus e cenas dependem de placa de vídeo e são conferidos no computador do dono.

## 01/01/2027. Base

- **Decisão**: Minecraft 1.21.1, NeoForge 21.1.x, Java 21.
- **Motivo**: seção 4 do documento de pesquisa. É consenso dos quatro documentos comparados.
