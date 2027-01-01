# CLAUDE.md

Pack de mods e, mais tarde, mods próprios para jogar o cenário Ruínas de Adamar no Minecraft Java. Plano completo no documento `adamar-minecraft-pesquisa-e-implementacao-claude-v2.md`.

## Regras

- Ler `docs/ESTADO.md` e `docs/DECISOES.md` antes de qualquer tarefa. Trabalhar só na etapa atual.
- Não declarar que funciona sem ter rodado. O que não rodou é NÃO TESTEI.
- Acrescentar um grupo de mods por rodada. Ler o relatório da rodada antes de abrir a seguinte.
- Registrar todo mod novo em `docs/DECISOES.md`, com link, licença lida na fonte e motivo. `docs/MODS.md` é gerado.
- Não embutir `.jar` de terceiro no repositório. Referenciar pela plataforma.
- Não copiar código de mod de terceiro sem conferir a licença e registrar a origem.
- Manter regra de jogo em classes sem import do Minecraft. Manter números em dados.
- Escrever teste para toda regra nova. Rodar build e testes antes de concluir.
- Fazer commits pequenos, um assunto por commit. Não fazer force push.
- Gravar seed sempre como texto, entre aspas.
- Entregar só as teclas que o projeto muda. Não entregar `options.txt` inteiro.
- Não atualizar gerador de terreno nem mod de rios com mundo em uso.
- Não inventar nome, povo, história ou texto do cenário. Conteúdo novo vai para `docs/LORE_MINECRAFT.md`, marcado NÃO CANÔNICO, e espera aprovação.
- Não usar personagens dos jogadores nem segredos de campanha.
- Usar só arte CC0 ou de licença livre para uso comercial, registrada em `CREDITS.md`.
- Perguntar ao dono só o que for decisão de produto ou de criação, com opções e recomendação.

## Documentos de progresso

Pedido do dono: documentar o progresso sempre, em mais de um arquivo, para o agente se orientar e para o dono saber do andamento.

- Atualizar `docs/ESTADO.md` a cada rodada. É o painel: etapa atual, situação das camadas, última rodada, próximos passos.
- Acrescentar uma entrada em `docs/DIARIO.md` a cada rodada, com o que entrou, o resultado e a correção.
- Manter `docs/PROBLEMAS.md` com o que está aberto e o que foi resolvido.
- Registrar decisão em `docs/DECISOES.md` e medida em `docs/MEDIDAS.md`.
- Atualizar `docs/ROTEIRO.md` quando uma etapa mudar de situação.

## Como uma rodada funciona

- As listas de mods ficam em `camadas/`. Cada pack de `packs/` tem um `ordem.txt` com as camadas que usa. Uma linha `@base` traz as camadas do pack base.
- `camadas/testes.txt` diz quais testes rodar, no formato `<pack> <teste>`.
- `ferramentas/ci/config-teste/` guarda a configuração que só vale no cliente de teste.
- O push abre o fluxo `montar e testar`. O relatório sai no ramo `ci-relatorios`.
- A comparação de geradores de terreno é a régua de mundo. Mudar `regua/pedido.txt` abre o fluxo `régua de mundo`. O método está em `docs/REGUA.md`. O resultado sai em `REGUA.md`, na raiz do ramo `ci-relatorios`.
- Mudar só a medição: editar `ferramentas/mapa.py` e mudar `regua/medir-de-novo.txt`. Os mundos já lidos são reaproveitados.
- Ao mudar mod, versão ou configuração de terreno de um pack, trocar o número em `packs/<pack>/versao-do-mundo.txt`. Sem isso a régua mede o mundo antigo.
- O teste de servidor só roda se existir o arquivo `ferramentas/eula-aceito`, criado quando o dono aceitar o EULA da Mojang.
- O ambiente de nuvem do agente não alcança Modrinth, CurseForge nem os servidores do Minecraft. Toda a parte de rede acontece no GitHub Actions ou no computador do dono.

## Texto

- Português do Brasil em documentação e nomes de arquivo. Inglês em identificadores de código.
- Documentação sem travessões e sem segunda pessoa. Instruções no infinitivo.
- Mensagens de commit no padrão conventional commits, em minúsculas e em português.
