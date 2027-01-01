# Sonda de mods (1.21.1, neoforge)

Consulta às plataformas, sem mexer no pack. Pedido em `sondas/pedido.txt`.
## Vento que se vê

### `busca windy`

| Identificador | Título | Licença | Downloads | Seguidores | Atualizado | Lados | Descrição |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `windy` | Windy | LGPL-3.0-only | 1659312 | 558 | 2026-04-07 | c:required s:unsupported | Client-side mod that adds wind particles to your world |
| `windy-configurable` | Windy: Configurable | LGPL-3.0-only | 2244 | 4 | 2026-12-18 | c:required s:unsupported | Configurable subtle ambient wind particles. |
| `immersive-winds` | Immersive Winds | CC-BY-NC-ND-4.0 | 294423 | 830 | 2026-08-05 | c:required s:required | Overhauls weather in your Minecraft world for a windy quality of life improvement! |

### `mr windy`: Windy

- Client-side mod that adds wind particles to your world
- Licença: LGPL-3.0-only. Cliente: required. Servidor: unsupported. Downloads: 1665859. Atualizado: 2026-04-07.
- Código: https://github.com/BonfireMC-Studios/Windy
- Versões para 1.21.1 neoforge: 2. Estável mais nova: 1.1.1+1.21-neoforge.
  - `1.1.1+1.21-neoforge` (release, 2025-11-03, windy-1.1.1+1.21-neoforge.jar, 0.0 MB). Dependências: required `yacl`.
  - `1.1.0+1.21-neoforge` (release, 2025-11-01, windy-1.1.0+1.21-neoforge.jar, 0.0 MB). Dependências: required `yacl`.

### `busca wind particles limite=8`

| Identificador | Título | Licença | Downloads | Seguidores | Atualizado | Lados | Descrição |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `windy` | Windy | LGPL-3.0-only | 1659312 | 558 | 2026-04-07 | c:required s:unsupported | Client-side mod that adds wind particles to your world |
| `windy-configurable` | Windy: Configurable | LGPL-3.0-only | 2244 | 4 | 2026-12-18 | c:required s:unsupported | Configurable subtle ambient wind particles. |

### `busca breezy limite=6`

- Nenhum candidato.

### `busca falling leaves wind limite=6`

- Nenhum candidato.

## Horizonte mais rápido

### `mr turbo-for-distant-horizons`: Turbo for Distant Horizons

- Distant Horizons addon: generates distant terrain from the world noise several times faster, with real trees and structures.
- Licença: MIT. Cliente: required. Servidor: required. Downloads: 42606. Atualizado: 2027-01-01.
- Código: https://github.com/Pocky-l/dhturbo
- Versões para 1.21.1 neoforge: 14. Estável mais nova: 1.8.0-neoforge.
  - `1.8.0-neoforge` (release, 2027-01-01, dhturbo-neoforge-1.21.1-1.8.0.jar, 0.8 MB). Dependências: required `distanthorizons`.
  - `1.7.3-neoforge` (release, 2026-12-28, dhturbo-neoforge-1.21.1-1.7.3.jar, 0.8 MB). Dependências: required `distanthorizons`.
  - `1.7.2-neoforge` (release, 2026-12-26, dhturbo-neoforge-1.21.1-1.7.2.jar, 0.8 MB). Dependências: required `distanthorizons`.

### `texto turbo-for-distant-horizons`: Turbo for Distant Horizons

```
A generator for Distant Horizons that builds distant terrain straight from the world's noise, without generating a single chunk. 
 Join a new world and the whole horizon is there about 3 seconds later. It starts a step or two coarser, without huge blocks up front, and sharpens pass by pass, beginning with what you look at. Surface, trees and structures come from the game's own rules and seeds, so the distance matches the world you will walk into. 
 Same seed, same camera, clock running from the moment of joining, shown at 3x speed. Top: this mod. Middle: another seed-based generator for Distant Horizons. Bottom: Distant Horizons alone. 
 92% less time to the whole view &nbsp;&middot;&nbsp; 59% less time to a finished picture &nbsp;&middot;&nbsp; 39% fewer pixels off the real world 
 Speed, measured 
 A fresh world for every run, the generators in turns, nothing else running. "Finished" means a pixel has reached the colour it ends up with. The average frame rate was the same for both, 59 under a limit of 60. 
 Smooth while it loads 
 Version 1.7 uses a third less processor time than 1.6.8 for the same view, and long frames in the first 40 seconds went down from 22 to 14. After joining a world or teleporting, Distant Horizons starts with fewer threads and takes less of each frame, so you can look around while the distance fills. When frames, server ticks or memory suffer, the generator steps back by itself. 
 After a teleport the finished terrain stays on screen until something better replaces it. 
 Closer to the real world 
 Distant Horizons fed by real chunks gives the reference picture. Each finished frame is compared with it pixel by pixel. Land heights match real chunks on 94 to 98% of columns at every distance, and biomes on 99.5%. 
 Why the horizon comes first 
 A tile has 64 x 64 columns whether a column is 1 block wide or 32, so it costs about the same at every detail level. Coarse tiles buy the most land, so the mod first asks Distant Horizons for every section a level or two coarser than it would, then lowers the wish one level per pass. Each pass halves the column width everywhere at once, and tiles are ordered from a point ahead of you. A section replaces its parent when all four are ready, so the view stays whole while it sharpens. 
 Noise instead of chunks 
 The world's density function is rewritten so its 2D parts run once per column, and caves are left out of the height search. Heights are read on the game's own cell corners, which takes 2 o
```

### `busca bye pregen limite=6`

- Nenhum candidato.

### `busca generator accelerator limite=6`

- Nenhum candidato.

### `cf bye-pregen`

- Bye?Pregen!: Reduce MSPT spikes and server freezes caused by chunk generation and speed it up.
- Licença: . Downloads: 1904696.
  - `byepregen-1.21.1-1.2.1.0.jar` (beta, 2026-12-29, id 10711300)
  - `byepregen-1.21.1-1.2.0.0.jar` (alpha, 2026-11-06, id 9476609)
  - `byepregen-1.21.1-1.1.3.4.jar` (release, 2026-10-28, id 9353269)

### `cf generator-accelerator`

- Generator Accelerator 2: Optimizes the Minecraft worldgen by rewriting worldgen internals, allowing you to pregenerate and load worlds in a much faster rate.
- Licença: . Downloads: 32307.
  - `generatoraccelerator2-neoforge-1.21.1-2.0.21.259.jar` (beta, 2026-11-11, id 9551894)
  - `generatoraccelerator2-neoforge-1.21.1-2.0.21.257.jar` (beta, 2026-10-30, id 9377272)
  - `[1.21.1-1.6.2] Generator Accelerator-neoforge.jar` (beta, 2026-05-30, id 8168434)

### `busca chunk generation faster limite=8`

- Nenhum candidato.

## Mar: corrente, maré, onda

### `busca tide limite=6`

| Identificador | Título | Licença | Downloads | Seguidores | Atualizado | Lados | Descrição |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `tide` | Tide 2 | MPL-2.0 | 1793036 | 933 | 2026-08-03 | c:required s:required | Expands the fishing system and adds 100+ new fish |
| `tide-extra-compatibility` | Tide Extra Compatibility | MIT | 221013 | 98 | 2026-09-11 | c:optional s:required | Adds Tide compatibility for fish, loot tables and crates from over 30 different mods. |
| `more-tide-fish` | More Tide Fish | LicenseRef-All-Rights-Reserved | 8119 | 8 | 2026-08-15 | c:required s:required | Added some dangerous deep ocean fish to Tide⚡️ |
| `tidemaid` | TideMaid | MIT | 5195 | 3 | 2026-08-04 | c:required s:required | A compatibility mod between Tide and Touhou Little Maid, adding a task mode that allows maids to catch Tide fish. |
| `tide-autofish` | Tide Autofish | MIT | 948 | 1 | 2026-07-10 | c:required s:unsupported | Auto play minigame for Tide 2. |
| `who-has-mending` | Who has Mending? | MIT | 5719 | 10 | 2026-09-20 | c:required s:unsupported | Displays villager trade information (only enchanted books and their costs) above their heads. Useful for finding mending books! |

### `busca ocean waves limite=8`

- Nenhum candidato.

### `busca boat drift current limite=6`

- Nenhum candidato.

### `busca sailing wind boat limite=8`

- Nenhum candidato.

## Biomas e vegetação

### `mr expanded-ecosphere`: William Wythers' Expanded Ecosphere

- A realistic Minecraft world gen mod that adds nearly 200 new biomes and overhauls all vanilla biomes.
- Licença: CC-BY-ND-4.0. Cliente: optional. Servidor: required. Downloads: 1202154. Atualizado: 2026-07-04.
- Código: não informado
- Versões para 1.21.1 neoforge: 6. Estável mais nova: neoforge-1.21.1-3.4.7.
  - `neoforge-1.21.1-3.4.7` (release, 2026-07-04, expanded_ecosphere-neoforge-3.4.7.jar, 1.7 MB). Dependências: required `cristel-lib`.
  - `neoforge-1.21.1-3.4.6` (release, 2026-05-27, expanded_ecosphere-neoforge-3.4.6.jar, 1.7 MB). Dependências: required `cristel-lib`.
  - `3.4.5` (release, 2025-12-04, expanded_ecosphere-neoforge-3.4.5.jar, 1.7 MB). Dependências: required `cristel-lib`.

### `texto geophilic`: Geophilic

```
### 🌲 About
**Geophilic** is a data pack/mod that improves vanilla Overworld biomes in a subtle and simple way! Inspiration comes from scrapped illustrations for what was supposed to be the *Wild Update* — this is essentially a collection of relatively light improvements to vanilla biomes without any new blocks, items, or even biomes.
Geophilic adds variety to a host of biomes. You can find a plethora of new features, from simple fallen trees to forest clearings. There are boulders, tree stumps, bushes, moss, and more. Trees remain true to vanilla, with the one major change being how tall trees generate, so you don't bump your head so often!
Care was taken to keep vanilla gameplay progression and feel. Geophilic does not make use of block palettes that would not be found in vanilla, nor does it add wood types to biomes they wouldn't be found in otherwise.
In short, this isn't meant to be an epic worldgen overhaul, but rather a simplistic and nice update to the feel of vanilla biomes.
**Geophilic can be configured using Datapack Toolkit!**
### 📦 Content
**v3.0.0 and above,** almost every non-ocean biome gets an overhaul.
**v2.4.0:** Badlands, Birch Forest, Cherry Grove, Dark Forest, Deep Ocean, Desert, Eroded Badlands, Flower Forest, Forest, Jungle, Meadow, Old Growth Birch Forest, Old Growth Pine Taiga, Old Growth Spruce Taiga, Plains, Savanna, Savanna Plateau, Snowy Plains, Snowy Slopes, Stony Shore, Sunflower Plains, Swamp, Taiga, Windswept Forest, Windswept Savanna, Wooded Badlands
See the gallery for pictures!
### 📝 Notes
Fabric/Quilt mod version requires either **Fabric API** or **Quilted Fabric API**!
New versions of the pack may differ slightly. I may make any changes, including the removal of features. While Minecraft can handle this and updating the mod won't corrupt your world, it's still good practice to make regular backups.
### 🖥 Compatibility
This pack modifies only vanilla biome files, which means it's fully compatible with mods and data packs that do terrain, such as **Tectonic** or **Lithosphere**!
Geophilic can be made compatible with **Terralith**. If that's something you're looking for, **use Terraphilic**.
If a data pack's description says it reworks vanilla biomes, it is most likely partially or fully incompatible.
(*Description last updated 24 Oct 2024*)
```

### `texto regions-unexplored`: Regions Unexplored

```
**Regions Unexplored** is a biome mod that overhauls the generation of the overworld and nether in many ways. With 64 new biomes and a plethora of new blocks and items, there's plenty of unique regions out there waiting for you to explore them!
The mod currently lacks a wiki or full up-to-date biome list, but you can ask questions about the mod and hear about the latest updates in my discord.
## Dependencies
If you are on **0.6 or above**:
- Lithostitched 1.7.9 or above
- Fabric API (Fabric only)
If you are on **0.5.9 or below**:
- Terrablender
- Forge Config API Port (Fabric only)
- Fabric API (Fabric only)
```

### `busca biome transition blend limite=6`

- Nenhum candidato.

## Controle por script e por dados

### `mr kubejs`: KubeJS

- Edit recipes, add new custom items, script world events, all in JavaScript!
- Licença: LGPL-3.0-only. Cliente: optional. Servidor: optional. Downloads: 24179241. Atualizado: 2026-12-11.
- Código: https://github.com/KubeJS-Mods/KubeJS
- Versões para 1.21.1 neoforge: 29. Estável mais nova: 2101.7.2-build.381.
  - `2101.7.2-build.381` (release, 2026-11-01, kubejs-neoforge-2101.7.2-build.381.jar, 2.2 MB). Dependências: required `better-advanced-tooltips`, required `rhino`.
  - `2101.7.2-build.377` (release, 2026-09-09, kubejs-neoforge-2101.7.2-build.377.jar, 2.2 MB). Dependências: required `rhino`, required `better-advanced-tooltips`.
  - `2101.7.2-build.374` (release, 2026-08-23, kubejs-neoforge-2101.7.2-build.374.jar, 2.2 MB). Dependências: required `better-advanced-tooltips`, required `rhino`.

### `mr yungs-api`: YUNG's API

- Library mod for YUNG's mods.
- Licença: LGPL-3.0-only. Cliente: required. Servidor: required. Downloads: 38792658. Atualizado: 2026-09-16.
- Código: https://github.com/YUNG-GANG/YUNGs-Mods
- Versões para 1.21.1 neoforge: 9. Estável mais nova: 1.21.1-NeoForge-5.1.9.
  - `1.21.1-NeoForge-5.1.9` (release, 2026-09-16, YungsApi-1.21.1-NeoForge-5.1.9.jar, 0.4 MB). Dependências: nenhuma declarada.
  - `1.21.1-NeoForge-5.1.8` (release, 2026-08-21, YungsApi-1.21.1-NeoForge-5.1.8.jar, 0.4 MB). Dependências: nenhuma declarada.
  - `1.21.1-NeoForge-5.1.7` (release, 2026-08-19, YungsApi-1.21.1-NeoForge-5.1.7.jar, 0.4 MB). Dependências: nenhuma declarada.

### `busca datapack loader global limite=6`

- Nenhum candidato.

### `texto in-control`: In Control!

```
# In Control!
This is a simple mod that gives you full control on where mobs are allowed to spawn. It is based on a rule system. The rule files are located in `config/incontrol`.
There are currently five rule files (as of 3.5.1):
- **`spawn.json`:** with this file you can block spawning of certain creatures under certain conditions. In addition, when a spawn is allowed you can also alter some of the properties of the mob like maximum health and others
- **`summonaid.json`:** this is a file that is structured the same as `spawn.json` but is only used when zombies are summoned for aid
- **`potentialspawn.json (1.12 only)`:** with this file you can remove and add spawn rules under certain conditions. The rules in this file are used before the rules in `spawn.json` are fired so make sure that when you add a rule for new mobs here, the new mobs are allowed in `spawn.json`
- **`spawner.json (1.16 or later)`:** with this file you can add spawn rules under certain conditions
- **`loot.json`:** with this file you can control the loot that mobs drop when they are killed based on various criteria
- **`experience.json`:** with this file you can control how much experience you get from killing mobs based on various criteria
More in-depth documentation can be found on the In Control! wiki.
- YouTube tutorial: https://youtu.be/9Bd2QEjtIok
- Second tutorial: https://youtu.be/7-zXNIeEp0o
- Events tutorial: https://youtu.be/hllAZbR6guk
Also check the companion mod, Fx Control!
## Modpacks
This
```

