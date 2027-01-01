# Ruínas de Adamar no Minecraft

Pack de mods para Minecraft Java 1.21.1 com NeoForge, montado em camadas e testado de forma automática.

A pesquisa e o plano completo estão no documento `adamar-minecraft-pesquisa-e-implementacao-claude-v2.md`, de 01/01/2027. Este repositório é a execução desse plano, a partir da etapa 0.

## Acompanhar o andamento

Abrir `docs/ESTADO.md`. É o painel do projeto, reescrito a cada rodada, e aponta para o diário, o roteiro, os problemas e as medidas.

## Como o pack é montado

O repositório não guarda nenhum arquivo `.jar` de terceiros. Guarda só a lista de mods, em `camadas/`, e os metadados que o packwiz gera, em `packs/`.

Há três packs lado a lado, para comparar os geradores de terreno com tudo o mais igual:

| Pack | Terreno |
| --- | --- |
| `packs/base` | O do jogo original. Serve de controle |
| `packs/a` | UltraTerraForged |
| `packs/b` | Tectonic com Dynamic Waters |

Quando o dono escolher o gerador, o pack escolhido vira o pack do projeto.

Cada push que altera uma camada abre uma rodada no GitHub Actions:

1. **montar**: conferir cada mod na origem, chamar o packwiz e gravar os metadados no ramo.
2. **teste**: para cada pack, subir um servidor dedicado e abrir o jogo em modo de teste, que entra num mundo e fecha.
3. **fim**: gravar o resumo.

Os relatórios de cada rodada ficam no ramo `ci-relatorios`, em `<commit>/<etapa>.md`. O arquivo `ULTIMO.md` desse ramo aponta a rodada mais recente.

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
