# Adaptação dos mods às regras do cenário

Proposta aberta em 01/01/2027, a pedido do dono: ter pronto o caminho para configurar ou modificar cada mod, de modo que ruínas, estruturas, criaturas e itens gerados sigam as regras de Ruínas de Adamar. A parte de mundo, clima e biomas está em `docs/MUNDO_VIVO.md`.

Nada aqui cria conteúdo do cenário. O cânone fica no cofre `RuinsOfAdamarObsidian`. Conteúdo novo vai para `docs/LORE_MINECRAFT.md`, marcado NÃO CANÔNICO, e espera aprovação.

## Marcas de origem

- **LIDO NA PÁGINA**: página do mod, lida pela sonda 5.
- **LIDO NO CÓDIGO**: código do mod, lido numa cópia local.
- **MEDIDO**: já rodou num teste deste repositório.
- **FORMATO DO JOGO**: recurso do Minecraft ou do NeoForge descrito na documentação deles, sem teste feito aqui.
- **NÃO TESTEI**: nada rodou.

## 1. O problema

Todo mod de conteúdo traz coisas que o cenário pode não ter: povos, materiais, monstros, magia, itens, construções. Pôr o mod e torcer não serve. A direção do dono é:

- primeiro o mundo (terreno, clima, biomas, horizonte);
- mods de criaturas, armas e estruturas depois, já com a forma de adaptar definida;
- conteúdo não canônico por último.

## 2. Princípios

1. O cenário manda. Nenhuma regra de lore é decidida neste repositório.
2. Usar sempre a alavanca mais leve que resolve: configuração, depois dados, depois script, depois mod próprio, e só então alterar código de terceiro.
3. Toda adaptação é texto no repositório, aplicada na montagem e testada em rodada. Nenhum passo manual no computador do dono.
4. Todo mod de conteúdo ganha uma ficha de adaptação antes de entrar (modelo na seção 7).
5. Configuração e datapack por cima de um mod valem com qualquer licença, porque nada do mod é redistribuído. Alterar o arquivo do mod só com licença que permita, com a origem registrada.
6. Mod que mexe em geração de mundo não entra com mundo em uso.

## 3. As alavancas

| Nível | Alavanca | O que controla | Mod necessário | Marca |
| --- | --- | --- | --- | --- |
| 1 | Configuração do próprio mod, em `comum/config/` | O que o autor deixou ligar, desligar e ajustar | nenhum | MEDIDO. Já usado em Chunksmith, ItemPhysic, DayZ Inventory, Particular e Iris |
| 2 | Dados do jogo em datapack | Etiquetas de bioma e de item, tabelas de saque, receitas, onde e com que distância cada estrutura nasce, peças e sorteio de peças das estruturas, processadores que trocam blocos, tipo de mundo e lista de biomas | nenhum | FORMATO DO JOGO. NÃO TESTEI, fora o tipo de mundo da rodada 31 |
| 3 | Modificadores do NeoForge, no mesmo datapack | Acrescentar e remover criaturas e vegetação por bioma. Criaturas de uma estrutura | nenhum | FORMATO DO JOGO. NÃO TESTEI |
| 4 | Modificadores do Lithostitched, no mesmo datapack | Tirar estruturas de um conjunto, acrescentar peças a estruturas de outros mods, aplicar processadores a peças, condição para a estrutura nascer, clima e efeitos de um bioma | Lithostitched 1.8.1 (MIT) | LIDO NO CÓDIGO |
| 5 | Structurify | Desligar estruturas, uma a uma ou todas. Distância e separação. Lista de biomas por estrutura. Exigir terreno plano | Structurify 2.0.43 (CC BY-NC-ND 4.0) e YACL | LIDO NA PÁGINA |
| 6 | Scripts do KubeJS com LootJS | Receitas, saque, esconder e remover itens, eventos de jogo | KubeJS 2101.7.2 (LGPL-3.0, pede Rhino) e LootJS 3.7.0 (LGPL-3.0) | LIDO NA PÁGINA |
| 7 | Controle de criaturas | Regras em arquivo para bloquear ou permitir nascimento conforme a condição, mudar atributos da criatura, o saque e a experiência. Lista de criaturas proibidas | In Control! (MIT, só beta para 1.21) ou Bad Mobs 21.1.1 (LGPL-2.1) | LIDO NA PÁGINA |
| 8 | Pacote de recursos do pack | Nomes, texturas, modelos e sons. Serve para dar a um item ou criatura o nome que o cenário usa | nenhum | MEDIDO em parte: o pack já entrega um pacote de recursos ligado de fábrica |
| 9 | Mod próprio | Tudo o que não é dado: regra de jogo, tela, criatura nova | código próprio | Previsto no plano, etapa de mods próprios |
| 10 | Alterar código de terceiro, por cópia modificada ou por mixin | Comportamento que o autor não expôs | só com licença livre | Último recurso. Custo de manutenção a cada atualização |

Leitura da tabela:

- Os níveis 2, 3 e 4 moram no mesmo lugar e resolvem a maior parte do que o dono pediu para estruturas e ruínas.
- O nível 5 faz pela configuração parte do que o nível 2 faz por dados. É mais rápido de mexer, mas a licença não permite obra derivada e o mod pede uma biblioteca a mais. Fica como atalho, não como base.
- O nível 6 é o mais poderoso dos que não pedem código Java. Entra quando o primeiro mod de itens pedir.

## 4. Como os dados chegam ao jogo

Dado de datapack precisa de um portador, porque o datapack comum mora dentro da pasta de cada mundo.

| Caminho | Como funciona | A favor | Contra |
| --- | --- | --- | --- |
| **Mod de dados do pack**, montado na montagem | Um arquivo de mod sem código, só com dados e recursos, gerado a partir de texto do repositório | Nenhuma dependência nova. Vale para cliente e servidor. É a semente do mod próprio do cenário. A técnica já roda nos testes: as cenas de foto são um mod assim | Pede um lugar para publicar o arquivo gerado |
| Carregador de datapack global | Paxi 5.1.3 (LGPL-3.0, pede YUNG's API) ou Open Loader 21.1.5 (LGPL-2.1, pede Prickle e Bookshelf) leem pastas de datapack entregues pelo pack | Os dados viajam como texto, sem montagem | Dois ou três mods a mais |

Recomendação: mod de dados do pack. A escolha é técnica e fica comigo. O primeiro uso será o tipo de mundo (forma, tamanho e lista de biomas), que hoje só existe no teste de servidor da rodada 31. NÃO TESTEI no cliente.

## 5. Estruturas e ruínas

### Passos

1. **Inventário**. Listar toda estrutura que o pack gera hoje, com bioma, distância e origem. O Structurify emite essa lista por comando. Outra saída é ler o registro do jogo num teste de servidor. O resultado vira um documento gerado, como `docs/MODS.md`.
2. **Folha de regras**. O que o cenário diz sobre construções: quem construiu, com que material, em que época, em que clima, em que estado está hoje. Vem do cofre. Nada é inventado aqui.
3. **Decisão por estrutura**, uma destas:
   - manter;
   - cortar (tirar do conjunto ou esvaziar a lista de biomas);
   - mudar de lugar (trocar a etiqueta de bioma);
   - rarear ou adensar (distância e separação);
   - vestir de novo (processador que troca blocos por outros e envelhece a construção);
   - trocar o saque (tabela de saque própria);
   - trocar os moradores (criaturas e geradores de criatura).
4. **Estruturas próprias**. Para o que o cânone pede e nenhum mod tem. São construídas dentro do jogo, salvas como moldes e sorteadas em peças. É o único caminho que garante ruína fiel ao cenário.
5. **Medição**. A régua já mede construção de vila fora do chão. Ganha contagem de estruturas por tipo e por área.

### Catálogo de ruínas, só para consulta

Nenhum destes entra agora. Todas as linhas: LIDO NA PÁGINA.

| Mod | O que é | Licença | Observação |
| --- | --- | --- | --- |
| Philips Ruins | Ruínas antigas espalhadas pelo mundo. 9,3 milhões de downloads | Todos os direitos reservados | Só configuração e dados por cima |
| Hopo Better Underwater Ruins | Ruínas submersas novas | LGPL-3.0 ou posterior | Licença livre |
| Grim Kingdoms: Lost Structures & Ruins | Fortes, cidadelas e castelos. Tem edição sem itens próprios | Todos os direitos reservados | Traz criaturas próprias na edição completa |
| Forest Ruins | Ruínas em biomas de floresta | Todos os direitos reservados | |
| Moss Ruins | Ruínas em floresta de bétulas, em datapack | MIT | Licença livre |
| No More Ocean Ruins, No More Trail Ruins | Desligam ruínas do próprio jogo | GPL-3.0 ou posterior | O mesmo efeito sai por dados, sem mod |
| Petra, Stonehenge | Monumentos do mundo real | Todos os direitos reservados | Fora do cenário |

## 6. Criaturas, itens e armas

Ficam para depois, por ordem do dono. Quando entrarem, as alavancas por tipo de ajuste:

| Ajuste | Alavanca |
| --- | --- |
| Criatura que não existe no cenário | Remover o nascimento por bioma (nível 3) ou proibir (nível 7) |
| Criatura que existe só em certo lugar | Nível 3 para bioma, nível 7 para regra mais fina |
| Item que não existe no cenário | Tirar a receita e o saque (nível 2 ou 6) e esconder do livro de receitas (nível 6) |
| Item que existe com outro nome ou aparência | Nível 8 |
| Receita que não faz sentido | Nível 2 para trocar, nível 6 para trocar muitas de uma vez |
| Regra de jogo que o mod não expõe | Nível 9, ou nível 10 se a licença permitir |

## 7. Ficha de adaptação

Modelo a preencher antes de um mod de conteúdo entrar. As fichas ficam em `docs/adaptacao/<mod>.md`.

```
# <nome do mod>

- Link, versão e licença:
- O que o mod acrescenta: criaturas, itens, blocos, estruturas, regras
- O que o cenário aceita como está:
- O que precisa mudar, item por item, com a alavanca usada:
- O que é cortado:
- Ponto que depende do dono:
- Arquivos da adaptação no repositório:
- Situação: proposta, aplicada, testada em rodada, conferida pelo dono
```

## 8. Ordem proposta

1. Pôr o portador de dados de pé com um uso sem risco de lore: o tipo de mundo.
2. Gerar o inventário de estruturas do pack como está hoje.
3. Receber do dono a folha de regras, a partir do cânone.
4. Adaptar primeiro as estruturas do próprio jogo.
5. Só então trazer mods de conteúdo, um por rodada, cada um com a sua ficha.
6. Conteúdo não canônico por último, marcado como tal.

## 9. Decisões do dono

1. **Dimensões**. O cenário usa o Nether e o End, ou só o mundo principal. Muda portais em ruínas, fortalezas e boa parte do saque. Recomendação: decidir antes de mexer em estruturas.
2. **Estruturas do próprio jogo**. Três caminhos:
   - A: manter todas até o primeiro teste dentro do jogo e cortar com lista;
   - B: cortar já as que o dono apontar;
   - C: cortar todas e pôr só ruínas próprias.
   Recomendação: A para o primeiro teste, depois B.
3. **Aldeões**. Vila com aldeão que troca esmeralda, ou vila com outra regra. Recomendação: manter como está até haver mod próprio de povos.
4. **Ruínas de terceiros**. Vestir de novo ruínas de mods prontos ou construir só ruínas próprias. Recomendação: começar por próprias, poucas e boas, e usar as de terceiros só onde passarem na folha de regras.
