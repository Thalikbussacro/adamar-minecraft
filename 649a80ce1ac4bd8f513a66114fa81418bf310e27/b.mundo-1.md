# Teste de mundo

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 60s
- Linha de carga: Done (21.362s)!
- Erros no log: 0
- Avisos no log: 31
- Seed 1: "4810263957118342176"
- Pré-geração: ok, raio de 768 blocos a partir do ponto de nascimento, 618s
- Fim da tarefa: Task finished for minecraft:overworld. Processed: 9409 chunks (100.00%), Total time: 0:10:07 -- 49 already generated (skipped), 9360 newly generated
- Último ritmo informado: Rate: 14.1 cps
- Tamanho da pasta de regiões: 123M
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 20

```
[01Jan2027 12:10:26.629] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "dynamicwaters-15.1.0-neoforge+1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:10:26.643] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "lithostitched-1.8.1-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:10:26.650] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "tectonic-3.0.28-neoforge-21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 12:10:26.741] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "apollib-1.2.0-neoforge-21.1.jar" [parent: lithostitched-1.8.1-neoforge-21.1.jar, locator: jarinjar, reader: mod manifest]
		Dynamic Waters 15.1.0 (dynamicwaters)
		Lithostitched 1.8.1 (lithostitched)
		Tectonic 3.0.28 (tectonic)
[01Jan2027 12:10:32.939] [modloading-sync-worker/INFO] [STDOUT/]: [com.AdamNew.dynamicwaters.DynamicWaters:disableTectonicUndergroundRivers:280]: [Dynamic Waters] Successfully disabled Tectonic underground rivers for performance.
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to -266, 384.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 768
[Chunksmith] Radius changed to 768.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at -266, 384 with radius 768.

> cs confirm
[Chunksmith] Nothing to confirm!

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.172 ms/tick)
The End: 20.000 TPS (0.002 ms/tick)
The Nether: 20.000 TPS (0.001 ms/tick)
Overall: 20.000 TPS (0.179 ms/tick)

```

## Medidas: Pack b, seed 1

- Área lida: 2560 por 2560 blocos, 10243 chunks completos, centro em -256, 256
- Altura do mundo: de -64 a 319. Nível do mar usado: 62

| Medida | Valor |
| --- | --- |
| Água | 11.6% da área |
| Água estreita (rio, canal, lago pequeno) | 9.11% |
| Maior trecho contínuo de água estreita | 967 blocos |
| Trechos de água estreita com mais de 500 blocos | 7 |
| Água acima do nível do mar | 5.01% |
| Bioma de rio | 8.49%, maior trecho 1443 blocos |
| Terra plana | 48.9% da terra |
| Maior área plana contínua | 806 blocos de ponta a ponta |
| Bioma de campo | 25.4% da terra |
| Maior campo plano contínuo | 645 blocos de ponta a ponta |
| Altura da terra | mínima 36, média 94.1, 95% abaixo de 203, máxima 299 |

## Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:old_growth_spruce_taiga` | 15.2% | `#365a4c` |
| `minecraft:snowy_plains` | 13.6% | `#f0f6f6` |
| `minecraft:forest` | 12.8% | `#3c8232` |
| `minecraft:taiga` | 8.0% | `#326450` |
| `minecraft:snowy_taiga` | 7.4% | `#96b4aa` |
| `minecraft:plains` | 6.6% | `#96c85a` |
| `minecraft:river` | 6.1% | `#5a96e6` |
| `minecraft:ice_spikes` | 6.0% | `#c8dcfa` |
| `minecraft:frozen_peaks` | 4.1% | `#c8d7f0` |
| `minecraft:dark_forest` | 4.1% | `#285424` |
| `minecraft:old_growth_birch_forest` | 3.1% | `#78aa64` |
| `minecraft:birch_forest` | 2.8% | `#6ea05a` |

## Blocos sem cor definida

`minecraft:small_dripleaf` (7329), `minecraft:netherrack` (155), `minecraft:wall_torch` (16), `minecraft:glow_lichen` (8), `minecraft:white_wall_banner` (8), `minecraft:torch` (4), `minecraft:chest` (3), `minecraft:azalea` (2), `minecraft:bell` (1), `minecraft:gold_block` (1), `minecraft:composter` (1)

![mapa](b.mundo-1/mapa.jpg)

![biomas](b.mundo-1/biomas.png)
