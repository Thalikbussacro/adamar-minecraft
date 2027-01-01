# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 70s
- Linha de carga: Done (24.298s)!
- Erros no log: 0
- Avisos no log: 20
- Seed 1: "4810263957118342176"
- Pré-geração: ok, raio de 768 blocos a partir do ponto de nascimento, 452s
- Fim da tarefa: Task finished for minecraft:overworld. Processed: 9409 chunks (100.00%), Total time: 0:07:24 -- 49 already generated (skipped), 9360 newly generated
- Último ritmo informado: Rate: 11.0 cps
- Tamanho da pasta de regiões: 113M
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 12:10:27.809] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 12:10:28.612] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 12:10:28.612] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 12:10:28.613] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 12:10:28.617] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 12:10:28.618] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 12:10:28.619] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to -3424, 1888.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 768
[Chunksmith] Radius changed to 768.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at -3424, 1888 with radius 768.

> cs confirm
[Chunksmith] Nothing to confirm!

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.063 ms/tick)
The End: 20.000 TPS (0.002 ms/tick)
The Nether: 20.000 TPS (0.001 ms/tick)
Overall: 20.000 TPS (0.070 ms/tick)

```

## Medidas: Pack a, seed 1

- Área lida: 2560 por 2560 blocos, 10554 chunks completos, centro em -3328, 1792
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

| Medida | Valor |
| --- | --- |
| Água | 1.7% da área |
| Água estreita (rio, canal, lago pequeno) | 1.74% |
| Maior trecho contínuo de água estreita | 2030 blocos |
| Trechos de água estreita com mais de 500 blocos | 2 |
| Água acima do nível do mar | 1.74% |
| Bioma de rio | 1.72%, maior trecho 1947 blocos |
| Terra plana | 64.1% da terra |
| Maior área plana contínua | 2004 blocos de ponta a ponta |
| Bioma de campo | 55.4% da terra |
| Maior campo plano contínuo | 1231 blocos de ponta a ponta |
| Altura da terra | mínima 34, média 97.2, 95% abaixo de 131, máxima 170 |

## Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:savanna` | 54.3% | `#b4aa50` |
| `minecraft:desert` | 39.7% | `#e6d28c` |
| `minecraft:river` | 1.7% | `#5a96e6` |
| `minecraft:wooded_badlands` | 1.5% | `#b48246` |
| `minecraft:badlands` | 1.3% | `#c86e32` |
| `minecraft:eroded_badlands` | 1.1% | `#d2783c` |
| `minecraft:plains` | 0.3% | `#96c85a` |
| `minecraft:dripstone_caves` | 0.0% | `#60c42b` |
| `minecraft:meadow` | 0.0% | `#82c882` |
| `minecraft:lush_caves` | 0.0% | `#9138b5` |

## Blocos sem cor definida

`minecraft:netherrack` (337), `minecraft:torch` (69), `minecraft:brown_wall_banner` (44), `minecraft:jungle_button` (24), `minecraft:wall_torch` (11), `minecraft:white_wall_banner` (8), `minecraft:composter` (5), `minecraft:bell` (4), `minecraft:big_dripleaf` (4), `minecraft:carved_pumpkin` (4), `minecraft:jungle_trapdoor` (4), `minecraft:potted_cactus` (3), `minecraft:chest` (2), `minecraft:acacia_fence_gate` (2), `minecraft:small_dripleaf` (1)

![mapa](a.mundo-1/mapa.jpg)

![biomas](a.mundo-1/biomas.png)
