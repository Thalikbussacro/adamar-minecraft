# Presets de terreno

O terreno do pack vem do UltraTerraForged. Cada variante do pack tem um preset próprio, escrito a partir do preset de fábrica e de uma lista curta de mudanças.

- `fabrica-ultraterraforged.json`: o preset que o servidor grava na primeira carga, sem mudança. Veio do teste de servidor da rodada 10, com o UltraTerraForged 1.0.5. Não editar.
- `variantes.json`: por pack, o nome do preset, a descrição e as mudanças, no formato `caminho.com.pontos: valor`.
- `historico.json`: as variantes que já foram testadas e saíram.
- `ferramentas/preset.py` lê os dois e escreve, em cada pack, `config/ultraterraforged/modpack-presets/adamar.json` e `config/ultraterraforged/modpack.json`. Rodar depois de mudar `variantes.json`.

O gerador usa o preset do pack como ponto de partida na tela de criar mundo. O servidor dedicado cria o `server-preset.json` dele a partir do mesmo arquivo, na primeira carga.

## Opções de rio

Lidas no código do gerador (`RiverSettings` e `PresetOptions`).

| Caminho | Fábrica | Faixa | O que faz |
| --- | --- | --- | --- |
| `rivers.riverCount` | 8 | 0 a 30 | Quantos rios principais por continente |
| `rivers.mainRivers.bedWidth` | 8 | 1 a 200 | Meia largura do leito do rio principal, em blocos, na foz. O rio nasce estreito e alarga |
| `rivers.mainRivers.bankWidth` | 20 | 1 a 150 | Meia largura do vale em volta do leito |
| `rivers.mainRivers.bedDepth` | 5 | 1 a 50 | Profundidade do leito |
| `rivers.mainRivers.fade` | 0,75 | 0 a 1 | Parte do comprimento em que o rio ainda está alargando |
| `rivers.branchRivers.*` | 5, 14, 4 | até 50, 100, 20 | O mesmo, para afluentes. O afluente sai com três quartos da largura do rio no ponto de encontro, e cada afluente pode ter os seus, até três níveis |
| `rivers.gorgeDepth` | 32 | 4 a 80 | Quanto o rio pode cortar abaixo do terreno ao lado. Valor alto dá cânion |
| `rivers.raisedWater` | sim | sim ou não | Rio e lago acima do nível do mar, descendo em degraus |
| `rivers.winding` | sim | sim ou não | Rio contorna elevação em vez de passar por cima |
| `rivers.lakes.chance` | 0,3 | 0 a 1 | Chance de lago no curso do rio |

## O que a régua 4 ensinou

- Leito mais largo funciona: a largura mediana do maior rio foi de 16 (fábrica) para 23 (`a2`) e 36 (`a3`).
- Baixar `gorgeDepth` quebra o rio. O gerador traça o rio sem olhar o relevo e, onde o terreno sobe mais que a profundidade de corte, a água sobe junto, em corredeira. Com corte de 16 ou 12, o maior curso em que a água nunca sobe caiu de 2.287 para 1.340 e 906 blocos. Rio "normal" pede corte fundo e vale largo, e não corte raso.
- `continentSkipping` em zero tirou o nascimento no meio do oceano: nenhuma das seis seeds ficou com mais da metade da área em mar.

## O que a régua 5 ensinou, e o preset escolhido

Com o corte de volta a 32 ou mais, o curso contínuo voltou e o rio ficou largo ao mesmo tempo. Mediana em seis seeds:

| Variante | Leito | Vale | Corte | Largura do maior rio | Maior curso em que a água nunca sobe |
| --- | --- | --- | --- | --- | --- |
| fábrica | 8 | 20 | 32 | 16 | 2.287 |
| `a2` e `a4` | 16 | 36 | 16 | 23 | 1.340 e 1.467 |
| `a3` | 24 | 52 | 12 | 36 | 906 |
| `a7` | 16 | 44 | 32 | 29 | 2.545 |
| `a5` | 16 | 44 | 64 | 29 | 2.564 |
| `a6` | 20 | 56 | 80 | 30 | 2.810 |

**O pack a usa as mudanças da `a6`**, com o nome de preset "Adamar". Dá rio principal de 25 a 40 blocos de largura, afluente de 12 a 25 e riacho de 6 a 12. Se o dono preferir rio um pouco mais estreito, a alternativa é a `a5`. Todas as variantes testadas estão em `presets/historico.json`.

## Nascimento no meio do oceano

Com `world.continent.continentSkipping` acima de zero, parte dos continentes é pulada e vira oceano. O ponto de nascimento é procurado no centro do continente mais perto da origem, mesmo que esse continente tenha sido pulado. Foi o que aconteceu na seed 3 da régua 3 (problema 10). As variantes `a4` a `a7` usaram o valor zero, e em nenhuma das seis seeds o nascimento caiu no oceano. O preset do projeto usa zero.

## Tipo de mundo de fábrica

`tipo-de-mundo-ultraterraforged.json` é o tipo de mundo que vem dentro do UltraTerraForged 1.0.5 (licença MIT), copiado sem mudança. Serve de base para `ferramentas/biomas.py` montar o tipo de mundo com a lista de corte de biomas. Ao atualizar o gerador, conferir se o arquivo de fábrica mudou.
