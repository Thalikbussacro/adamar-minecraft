# Cliente de teste

- Pack m
- Resultado: FALHA (failure)
- Arquivos .jar na pasta mods: 52. Mods de cliente esperados no teste: 51
- Fora deste teste, por prenderem o jogo numa tela: firstaid-1.3.8+neoforge1.21.1.jar 
- Fotos de tela: 355 fotos, 55 diferentes, 10 no relatório. Ficam em telas/, ao lado deste relatório
- Erros no log, fora o ruído conhecido: 1
- Avisos no log: 182

## Primeiros erros

```
449:[01Jan2027 21:07:40.452] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
525:[01Jan2027 21:07:43.356] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=9'
526:[01Jan2027 21:07:43.356] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=5'
527:[01Jan2027 21:07:43.356] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=6'
528:[01Jan2027 21:07:43.356] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=7'
529:[01Jan2027 21:07:43.356] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=8'
530:[01Jan2027 21:07:43.356] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=1'
531:[01Jan2027 21:07:43.356] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=2'
532:[01Jan2027 21:07:43.356] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=3'
533:[01Jan2027 21:07:43.356] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=4'
534:[01Jan2027 21:07:43.356] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=15'
535:[01Jan2027 21:07:43.356] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=14'
536:[01Jan2027 21:07:43.356] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=0'
537:[01Jan2027 21:07:43.356] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=11'
538:[01Jan2027 21:07:43.356] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=10'
539:[01Jan2027 21:07:43.356] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=13'
540:[01Jan2027 21:07:43.356] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=12'
1214:java.io.FileNotFoundException: /home/runner/work/adamar-minecraft/adamar-minecraft/run/config/darkness-biomes.json (No such file or directory)
```

## Contexto do primeiro erro

```
[01Jan2027 21:07:40.452] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
[01Jan2027 21:07:40.752] [modloading-sync-worker/INFO] [Cold Sweat/]: Gathering Cold Sweat registries
[01Jan2027 21:07:40.752] [modloading-sync-worker/INFO] [Cold Sweat/]: The event bus was started early to gather Cold Sweat registries; it will now be stopped again until the correct loading phase.
[01Jan2027 21:07:40.773] [modloading-sync-worker/WARN] [mixin/]: @Inject(@At("INVOKE")) Shift.BY=2 on cold_sweat.mixin.json:MixinRegistration from mod cold_sweat::handler$egm000$cold_sweat$loadRegistryContents exceeds the maximum allowed va
[01Jan2027 21:07:41.257] [modloading-sync-worker/WARN] [net.neoforged.fml.config.ConfigTracker/CONFIG]: Configuration file /home/runner/work/adamar-minecraft/adamar-minecraft/run/config/particular-common.toml is not correct. Correcting
[01Jan2027 21:07:41.398] [Render thread/INFO] [net.minecraft.client.Options/]: Removed resource pack file/FreshAnimations_v1.11.3_1.20+.zip from incompatibility list because it's now compatible
[01Jan2027 21:07:41.583] [Render thread/INFO] [Sodium/]: Block minecraft:birch_leaves had its color provider replaced with sereneseasons.init.ModClient$$Lambda/0x00007f9c453e3cc0@3f4b59fd and will not use per-vertex coloring
[01Jan2027 21:07:41.793] [Render thread/INFO] [Iris/]: Hardware information:
[01Jan2027 21:07:41.793] [Render thread/INFO] [Iris/]: CPU: 4x Intel(R) Xeon(R) 6975P-C
[01Jan2027 21:07:41.793] [Render thread/INFO] [Iris/]: GPU: llvmpipe (LLVM 22.1.2, 256 bits) (Supports OpenGL 4.6 (Core Profile) Mesa 26.2.4-1ubuntu1~26.04.1)
[01Jan2027 21:07:41.793] [Render thread/INFO] [Iris/]: OS: Linux (7.0.0-1021-aws)
[01Jan2027 21:07:41.885] [Render thread/INFO] [net.neoforged.neoforge.gametest.GameTestHooks/]: Enabled Gametest Namespaces: []
[01Jan2027 21:07:42.258] [Render thread/WARN] [ModernFix/]: Failed to initialize Linux Narrator. Make sure you have libflite installed!
[01Jan2027 21:07:42.270] [Render thread/INFO] [net.minecraft.server.packs.resources.ReloadableResourceManager/]: Reloading ResourceManager: vanilla, mod_resources, mod/sodium, mod/firelight, mod/fabric_renderer_api_v1, mod/mc_runtime_test, 
[01Jan2027 21:07:42.418] [NeoForge Version Check/INFO] [net.neoforged.fml.VersionChecker/]: [cameraoverhaul] Starting version check at https://github.com/Mirsario/Minecraft-CameraOverhaul/blob/dev/meta/ForgeUpdateCheck.json?raw=true
[01Jan2027 21:07:42.448] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 21:07:42.449] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@19324eab
```

## Fim do log

```
[01Jan2027 21:22:00.279] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DhClientServerLevel for Wrapped{ServerLevel[New World]@minecraft:the_nether}
[01Jan2027 21:22:00.280] [Server thread/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.world.AbstractDhWorld/]: Closed DhWorld of type [CLIENT_SERVER].
[01Jan2027 21:22:00.280] [Server thread/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.util.threading.PriorityTaskPicker/]: Shutting down PriorityTaskPicker thread pool...
[01Jan2027 21:22:05.283] [Server thread/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.sql.repo.AbstractDhRepo/]: Closing all [3] databases...
[01Jan2027 21:22:05.905] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: Stopping server
[01Jan2027 21:22:05.907] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: Saving players
[01Jan2027 21:22:05.927] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: Saving worlds
[01Jan2027 21:22:07.018] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: Saving chunks for level 'ServerLevel[New World]'/minecraft:overworld
[01Jan2027 21:22:07.214] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: Saving chunks for level 'ServerLevel[New World]'/minecraft:the_end
[01Jan2027 21:22:07.218] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: Saving chunks for level 'ServerLevel[New World]'/minecraft:the_nether
[01Jan2027 21:22:07.226] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: ThreadedAnvilChunkStorage (New World): All chunks are saved
[01Jan2027 21:22:07.226] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: ThreadedAnvilChunkStorage (DIM1): All chunks are saved
[01Jan2027 21:22:07.226] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: ThreadedAnvilChunkStorage (DIM-1): All chunks are saved
[01Jan2027 21:22:07.226] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: ThreadedAnvilChunkStorage: All dimensions are saved
[01Jan2027 21:22:07.234] [Server thread/INFO] [Chunksmith/]: Chunksmith: LOD store: 7 chunks, 45018 bytes (6.3 KB/chunk), 0 synchronous writes
[01Jan2027 21:22:07.292] [Render thread/INFO] [ChunkBuilder/]: Stopping worker threads
[01Jan2027 21:22:07.328] [Render thread/INFO] [Entity Texture Features/]: [ETF]: emissive suffixes loaded: [_e]
[01Jan2027 21:22:07.335] [Render thread/INFO] [Entity Texture Features/]: [ETF]: emissive suffixes loaded: [_e]
[01Jan2027 21:22:07.348] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.ProgressScreen@2abc21b
[01Jan2027 21:22:07.351] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.ProgressScreen@2abc21b
[01Jan2027 21:22:07.351] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.ProgressScreen@2abc21b
[01Jan2027 21:22:07.351] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.ProgressScreen@2abc21b
[01Jan2027 21:22:07.351] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.ProgressScreen@2abc21b
[01Jan2027 21:22:07.352] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.ProgressScreen@2abc21b
[01Jan2027 21:22:07.352] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.ProgressScreen@2abc21b
[01Jan2027 21:22:07.352] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.ProgressScreen@2abc21b
[01Jan2027 21:22:07.352] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.ProgressScreen@2abc21b
[01Jan2027 21:22:07.440] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Stopping!
[01Jan2027 21:22:07.495] [Render thread/INFO] [Entity Texture Features/]: [ETF]: emissive suffixes loaded: [_e]
[01Jan2027 21:22:07.498] [Render thread/INFO] [Entity Texture Features/]: [ETF]: emissive suffixes loaded: [_e]
```

## Fim da instalação do pack

```
  exotic_worlds-1.7.9+mc1.21.1.jar
  ferritecore-7.0.3-neoforge.jar
  firelight-neoforge-1.0.4+mc1.21-1.21.1.jar
  firstaid-1.3.8+neoforge1.21.1.jar
  firstperson-neoforge-2.8.0-mc1.21.1.jar
  footsteps-trail 1.5.6 1.21.1-neoforge.jar
  iris-neoforge-1.8.14-beta.1+mc1.21.1.jar
  lithium-neoforge-0.15.4+mc1.21.1.jar
  modernfix-neoforge-5.29.2+mc1.21.1.jar
  munch-neoforge-1.0.6+mc1.21-1.21.1.jar
  notenoughanimations-neoforge-1.12.8-mc1.21.1.jar
  particlerain-4.0.5+1.21.1-neoforge.jar
  particular-1.21.1-NeoForge-1.6.3.jar
  rustling_leaves-neoforge-1.21.1-2.9.4.jar
  sit-1.21.1-1.4.jar
  skinlayers3d-neoforge-1.12.0-mc1.21.1.jar
  snowundertrees-1.21.1-1.7.jar
  sodium-neoforge-0.8.15+mc1.21.1.jar
  sodium_dynamic_lights-2.0.2+1.21.1-neoforge.jar
  sodium_options_api-2.2.1+1.21.1-neoforge.jar
  sound-physics-remastered-neoforge-1.21.1-1.5.5.jar
  spark-1.10.124-neoforge.jar
  survivalistessentials-1.21.1-neoforge-6.3.1.5-NEOFORGE.jar
  swinginglanterns-neoforge-1.21.1-2.3.0.jar
  txnilib-2.1.0+1.21.1-neoforge.jar
  ultraterraforged-1.0.5+1.21.1-neoforge.jar
  wakes-1.21.1-NeoForge-1.4.2.jar
  weatherglass-0.6.3-1.21.1-neoforge.jar
  yet_another_config_lib_v3-3.8.2+1.21.1-neoforge.jar
  yosbr-neo-0.1.2.1.jar
```

## Linhas observadas

Total: 307

```
[21:07:28] [main/INFO]: Found mod file "AmbientSounds_NEOFORGE_v6.4.1_mc1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[21:07:28] [main/INFO]: Found mod file "CameraOverhaul-v2.1.2-neoforge+mc[1.21-1.21.1].jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[21:07:28] [main/INFO]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[21:07:28] [main/INFO]: Found mod file "cosycritters-0.3.3+1.21.1-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[21:07:28] [main/INFO]: Found mod file "entity_model_features-3.3.17-1.21-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[21:07:28] [main/INFO]: Found mod file "exotic_worlds-1.7.9+mc1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[21:07:28] [main/INFO]: Found mod file "FarmersDelight-1.21.1-1.3.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[21:07:28] [main/INFO]: Found mod file "firelight-neoforge-1.0.4+mc1.21-1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
```
