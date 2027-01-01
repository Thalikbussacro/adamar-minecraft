# Ruínas de Adamar no Minecraft

Pack de mods para Minecraft Java 1.21.1 com NeoForge, montado em camadas e testado de forma automática.

A pesquisa e o plano completo estão no documento `adamar-minecraft-pesquisa-e-implementacao-claude-v2.md`, de 01/01/2027. Este repositório é a execução desse plano, a partir da etapa 0.

## Acompanhar o andamento

Abrir `docs/ESTADO.md`. É o painel do projeto, reescrito a cada rodada, e aponta para o diário, o roteiro, os problemas e as medidas.

## Como o pack é montado

O repositório não guarda nenhum arquivo `.jar` de terceiros. Guarda só a lista de mods, em `camadas/`, e os metadados que o packwiz gera, em `packs/`.

O pack do projeto é o `packs/a`. Os outros ficam para comparação:

| Pack | O que é |
| --- | --- |
| `packs/a` | **O pack do projeto**: terreno do UltraTerraForged com o preset "Adamar", riachos do Streams Reflowing, sobrevivência, campo e ambientação. Escolhido pelo dono em 01/01/2027 |
| `packs/base` | Os mesmos mods, com o terreno do jogo original. Serve de controle |
| `packs/b` | Terreno de reserva: Tectonic com Dynamic Waters |
| `packs/p` | Pack de conferência, com um mod só. Serve para ver se um arquivo baixa sozinho antes de entrar no pack de verdade |

Para abrir o pack no jogo, seguir `docs/JOGAR.md`.

A direção atual do trabalho (mundo que dá a volta, clima, biomas e horizonte) está em `docs/MUNDO_VIVO.md`. A forma de adaptar mods às regras do cenário está em `docs/ADAPTACAO.md`.

Para ler os relatórios das rodadas numa cópia local, buscar o ramo com a referência completa: `git fetch origin "+refs/heads/ci-relatorios:refs/remotes/origin/ci-relatorios"`. Sem isso a cópia local pode ficar parada num relatório antigo.

Cada push que altera uma camada abre uma rodada no GitHub Actions:

1. **montar**: conferir cada mod na origem, chamar o packwiz e gravar os metadados no ramo.
2. **teste**: subir um servidor dedicado e abrir o jogo em modo de teste, que entra num mundo, fotografa a tela e fecha. Cenas de noite, chuva e neve são preparadas para as fotos.
3. **fim**: gravar o resumo.

Os relatórios de cada rodada ficam no ramo `ci-relatorios`, em `<commit>/<etapa>.md`. O arquivo `ULTIMO.md` desse ramo aponta a rodada mais recente.

Outros três fluxos rodam à parte:

| Fluxo | Quando roda | Para quê |
| --- | --- | --- |
| `régua de mundo` | Mudança em `regua/pedido.txt` | Gerar mundos de várias seeds e medir rio, campo e travessia (`docs/REGUA.md`) |
| `sonda de mods` | Mudança em `sondas/pedido.txt` | Consultar Modrinth, CurseForge e GitHub sem mexer no pack |
| `instalação em Windows` | Mudança em `instalacao/pedido.txt` | Rodar num Windows limpo o instalador que o `docs/JOGAR.md` manda usar |

## Pastas

| Pasta | Conteúdo |
| --- | --- |
| `camadas/` | Lista de mods por camada, compartilhada pelos packs. `testes.txt` diz o que testar na rodada |
| `packs/<nome>/` | Um pack do packwiz: `pack.toml`, `index.toml`, `mods/`, `config/`. `ordem.txt` diz quais camadas ele usa |
| `ferramentas/` | Roteiros de montagem, teste e relatório |
| `docs/` | Estado, decisões, medidas e lista de mods |

## Como acrescentar um mod

Acrescentar uma linha no arquivo da camada, no formato `origem identificador`:

```
mr sodium                      Modrinth, pelo slug
cf dynamic-waters              CurseForge, pelo slug
url nome https://.../arquivo.jar
busca termos de pesquisa       só lista candidatos no relatório
```

Fazer push e ler o relatório. Um grupo de mods por rodada.

## Como jogar

Ainda não há versão jogável. Quando houver, a instalação será feita pelo Prism Launcher, com um comando de pré-lançamento que baixa tudo a partir do `pack.toml` do pack escolhido. As instruções entram aqui na mesma rodada.
