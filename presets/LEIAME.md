# Presets de terreno

O terreno do pack vem do UltraTerraForged. Cada variante do pack tem um preset próprio, escrito a partir do preset de fábrica e de uma lista curta de mudanças.

- `fabrica-ultraterraforged.json`: o preset que o servidor grava na primeira carga, sem mudança. Veio do teste de servidor da rodada 10, com o UltraTerraForged 1.0.5. Não editar.
- `variantes.json`: por pack, o nome do preset, a descrição e as mudanças, no formato `caminho.com.pontos: valor`.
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

## Nascimento no meio do oceano

Com `world.continent.continentSkipping` acima de zero, parte dos continentes é pulada e vira oceano. O ponto de nascimento é procurado no centro do continente mais perto da origem, mesmo que esse continente tenha sido pulado. Foi o que aconteceu na seed 3 da régua 3 (problema 10). A variante `a4` testa o valor zero.
