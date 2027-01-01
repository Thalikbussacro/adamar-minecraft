# Decisões

Uma entrada por decisão, da mais nova para a mais antiga.

## 01/01/2027. Segundo lote da etapa 7: campo e comida (camada c6)

| Mod | Versão | Licença | Para quê | Página |
| --- | --- | --- | --- | --- |
| GlitchCore | 2.1.0.2 | Todos os direitos reservados | Biblioteca que o Serene Seasons exige | <https://modrinth.com/mod/glitchcore> |
| Serene Seasons | 10.1.0.9 | Todos os direitos reservados | Estações do ano, com efeito no clima e no plantio | <https://modrinth.com/mod/serene-seasons> |
| Farmer's Delight | 1.3.5 | MIT | Cozinha, colheita e comida com etapas | <https://modrinth.com/mod/farmers-delight> |
| Spoiled | 6.3.0 | MIT | Comida que estraga com o tempo | <https://modrinth.com/mod/spoiled> |

- **Licença fechada**: GlitchCore e Serene Seasons não podem ser redistribuídos nem alterados. O pack só aponta para a página deles, e o jogador baixa de lá. Nenhum código deles pode ir para mod do projeto.
- **Ainda de fora**: plantio com genética (AgriCraft ReReloaded não está no Modrinth) e pesca (candidatos listados na rodada 20, sem escolha).

## 01/01/2027. Primeiro lote de sobrevivência (camada c5)

- **Pedido do dono**: adiantar a entrada de mods enquanto a validação de terreno rodava.
- **Mods**, todos pelo Modrinth, com a licença como aparece na página do projeto:

| Mod | Versão | Licença | Para quê | Página |
| --- | --- | --- | --- | --- |
| Cold Sweat | 2.4.5 | GPL-3.0-or-later | Temperatura do corpo, roupa e isolamento | <https://modrinth.com/mod/cold-sweat> |
| Thirst Was Taken | 2.1.5 | MIT | Sede, água limpa e suja, cantil | <https://modrinth.com/mod/thirst-was-taken> |
| First Aid New | 1.3.8 | GPL-3.0-only | Vida por parte do corpo, ferimento e remédio | <https://modrinth.com/mod/first-aid-new> |
| Survivalist Essentials | 6.3.1.5 | MIT | Começo de jogo com pedra lascada e ferramenta improvisada | <https://modrinth.com/mod/survivalist-essentials> |

- **Versão estável por padrão**: a montagem passou a escolher a versão estável mais nova. Na primeira tentativa o Cold Sweat tinha entrado na beta 2.5.
- **Sede**: fica o Thirst Was Taken 2.1.5, porque é o mod de sede que o painel do DayZ Inventory reconhece. O Cold Sweat pede a versão 3.0.0 para ligar a integração dele, então frio e calor ainda não mexem na sede (problema 17).
- **First Aid New**: mostra um aviso de tela cheia na primeira entrada de cada jogador num mundo. Fica para o dono dizer se incomoda (problema 16).
- **Tocha que apaga**: sem mod escolhido. A busca só trouxe um mod de licença fechada.

## 01/01/2027. Preset de terreno do projeto

- **Decisão**: o pack a passa a levar o preset "Adamar", que é o preset de fábrica do UltraTerraForged com sete mudanças: leito do rio principal 20, vale 56, profundidade do leito 7, leito do afluente 8, vale do afluente 24, corte de até 80 blocos e nenhum continente pulado.
- **Motivo**: o dono pediu riacho, rio médio e rio largo. Nas réguas 4 e 5, essa foi a combinação com o rio mais largo e o maior curso contínuo. O corte fundo é o que impede a água de subir com o terreno. Zerar os continentes pulados tira o nascimento no meio do oceano.
- **Alternativa guardada**: variante `a5` (leito 16, vale 44, corte 64), com rio um pouco mais estreito. Está em `presets/historico.json`.
- **Consequência**: os packs a2 a a7 saíram do repositório. O pack b continua como reserva e o pack base como controle.
- **Pré-geração de entrada**: raio de 1.024 blocos, tudo gravado em disco, no lugar de 2.048 com horizonte só de LOD. A espera da primeira entrada fica menor (problema 6).

## 01/01/2027. World Preview sai dos packs com UltraTerraForged

- **Decisão**: tirar o World Preview (Unofficial Port) dos packs a, a2, a3 e a4. Ele fica no pack b.
- **Motivo**: o UltraTerraForged já traz a prévia do mundo na tela de criar mundo. Com os dois juntos, o cliente registrava uma exceção do NeoForge a cada recarga de dados da prévia (problema 9). O World Preview tinha entrado como instrumento de medida, e a régua automática tomou esse lugar.
- **Como**: apagar `mods/world-preview-fork.pw.toml` de cada pack, tirar a linha da camada `c2a` e do registro de linhas aplicadas.

## 01/01/2027. Configuração da etapa 4: coleta, inventário e teclas

- **Decisão**: entregar pela pasta `comum/` a coleta manual do ItemPhysic, o tamanho de item do DayZ Inventory e três teclas pelo YOSBR: inventário em Tab, coleta em E, lista de jogadores em P.
- **Motivo**: é o contrato de teclas do plano (Tab abre o inventário com a vizinhança, E coleta o item sob a mira). A lista de jogadores sai de Tab. P estava livre. Qualquer uma das três pode ser trocada pelo dono.
- **Lido no código**: o DayZ Inventory já desliga a coleta ao andar por cima (`autoPickup=false` é o padrão) e troca a tela de inventário. A tecla de coleta do ItemPhysic se chama `key.pickup.item` e vem sem tecla. O CreativeCore aceita arquivo de configuração parcial: o que não está no arquivo fica no padrão.
- **Ponto frágil conhecido**: a coleta por tecla do ItemPhysic põe o item direto no inventário, sem consultar o tamanho de item do DayZ Inventory. O DayZ Inventory devolve ao chão o item que não cabe. NÃO TESTEI dentro do jogo.

## 01/01/2027. Gerador de terreno: UltraTerraForged

- **Decisão do dono**: o pack a (UltraTerraForged) vira a base do terreno. O pack b (Tectonic com Dynamic Waters) fica de reserva. O pack base continua como controle.
- **Pedido do dono junto com a decisão**: os rios precisam ser variados. Riacho, rio médio e rio largo e grande, "normal", e não só o rio fino em cânion da configuração de fábrica.
- **Base da decisão**: régua 3 (`docs/REGUA.md`). O pack a atingiu campo longo em 8 de 10 seeds, tem 9% de mar em volta do nascimento contra 56% do pack b, gera 1,6 vez mais rápido, é um mod só, de licença MIT, e traz a prévia na tela de criar mundo. O pack b tem rios melhores de fábrica: mais largos e com mais desnível.
- **Consequência**: afinar os rios do UltraTerraForged num preset do projeto e medir de novo. As opções ficam em `rivers` no preset: largura do leito e da margem dos rios principais e dos afluentes, quantidade de rios, profundidade máxima do cânion, lagos.
- **Mod**: UltraTerraForged 1.0.5, <https://github.com/Pandaismyname1/ultraterraforged>, licença MIT lida no arquivo LICENSE do repositório. Ainda sem página no Modrinth (problema 7).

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
