# Cliente de teste

- Pack a
- Resultado: OK
- Arquivos .jar na pasta mods: 50. Mods de cliente esperados no teste: 49
- Fora deste teste, por prenderem o jogo numa tela: firstaid-1.3.8+neoforge1.21.1.jar 
- Fotos de tela: 147 fotos, 31 diferentes, 10 no relatório. Ficam em telas/, ao lado deste relatório
- Erros no log, fora o ruído conhecido: 1
- Avisos no log: 169

## Primeiros erros

```
367:[01Jan2027 20:32:19.268] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
475:[01Jan2027 20:32:22.288] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=9'
476:[01Jan2027 20:32:22.288] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=5'
477:[01Jan2027 20:32:22.288] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=6'
478:[01Jan2027 20:32:22.288] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=7'
479:[01Jan2027 20:32:22.288] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=8'
480:[01Jan2027 20:32:22.288] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=1'
481:[01Jan2027 20:32:22.288] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=2'
482:[01Jan2027 20:32:22.288] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=3'
483:[01Jan2027 20:32:22.288] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=4'
484:[01Jan2027 20:32:22.288] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=15'
485:[01Jan2027 20:32:22.288] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=14'
486:[01Jan2027 20:32:22.288] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=0'
487:[01Jan2027 20:32:22.288] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=11'
488:[01Jan2027 20:32:22.288] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=10'
489:[01Jan2027 20:32:22.288] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=13'
490:[01Jan2027 20:32:22.288] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=12'
1006:java.io.FileNotFoundException: /home/runner/work/adamar-minecraft/adamar-minecraft/run/config/darkness-biomes.json (No such file or directory)
1291:java.util.concurrent.RejectedExecutionException: Task java.util.concurrent.CompletableFuture$AsyncRun@6fa0de7e rejected from java.util.concurrent.ThreadPoolExecutor@198ae772[Terminated, pool size = 0, active threads = 0, queued tasks = 0, completed tasks 
1332:java.util.concurrent.RejectedExecutionException: Task java.util.concurrent.CompletableFuture$AsyncRun@6fa0de7e rejected from java.util.concurrent.ThreadPoolExecutor@198ae772[Terminated, pool size = 0, active threads = 0, queued tasks = 0, completed tasks 
```

## Contexto do primeiro erro

```
[01Jan2027 20:32:19.268] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
[01Jan2027 20:32:19.527] [modloading-sync-worker/INFO] [Cold Sweat/]: Gathering Cold Sweat registries
[01Jan2027 20:32:19.527] [modloading-sync-worker/INFO] [Cold Sweat/]: The event bus was started early to gather Cold Sweat registries; it will now be stopped again until the correct loading phase.
[01Jan2027 20:32:19.548] [modloading-sync-worker/WARN] [mixin/]: @Inject(@At("INVOKE")) Shift.BY=2 on cold_sweat.mixin.json:MixinRegistration from mod cold_sweat::handler$cpf000$cold_sweat$loadRegistryContents exceeds the maximum allowed va
[01Jan2027 20:32:19.926] [modloading-sync-worker/WARN] [net.neoforged.fml.config.ConfigTracker/CONFIG]: Configuration file /home/runner/work/adamar-minecraft/adamar-minecraft/run/config/particular-common.toml is not correct. Correcting
[01Jan2027 20:32:20.085] [Render thread/INFO] [net.minecraft.client.Options/]: Removed resource pack file/FreshAnimations_v1.11.3_1.20+.zip from incompatibility list because it's now compatible
[01Jan2027 20:32:20.177] [Render thread/INFO] [Sodium/]: Block minecraft:birch_leaves had its color provider replaced with sereneseasons.init.ModClient$$Lambda/0x00007fce8133a520@647d3279 and will not use per-vertex coloring
[01Jan2027 20:32:20.387] [Render thread/INFO] [Iris/]: Hardware information:
[01Jan2027 20:32:20.388] [Render thread/INFO] [Iris/]: CPU: 4x AMD EPYC 9V45 96-Core Processor
[01Jan2027 20:32:20.388] [Render thread/INFO] [Iris/]: GPU: llvmpipe (LLVM 22.1.2, 256 bits) (Supports OpenGL 4.6 (Core Profile) Mesa 26.2.4-1ubuntu1~26.04.1)
[01Jan2027 20:32:20.388] [Render thread/INFO] [Iris/]: OS: Linux (7.0.0-1024-azure)
[01Jan2027 20:32:20.486] [Render thread/INFO] [net.neoforged.neoforge.gametest.GameTestHooks/]: Enabled Gametest Namespaces: []
[01Jan2027 20:32:20.776] [Render thread/WARN] [ModernFix/]: Failed to initialize Linux Narrator. Make sure you have libflite installed!
[01Jan2027 20:32:20.787] [Render thread/INFO] [net.minecraft.server.packs.resources.ReloadableResourceManager/]: Reloading ResourceManager: vanilla, mod_resources, mod/sodium, mod/firelight, mod/fabric_renderer_api_v1, mod/mc_runtime_test, 
[01Jan2027 20:32:20.907] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 20:32:20.907] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@511e0453
[01Jan2027 20:32:20.921] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
```


## Linhas observadas

Total: 286

```
[20:32:10] [main/INFO]: Found mod file "AmbientSounds_NEOFORGE_v6.4.1_mc1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[20:32:10] [main/INFO]: Found mod file "CameraOverhaul-v2.1.2-neoforge+mc[1.21-1.21.1].jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[20:32:10] [main/INFO]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[20:32:10] [main/INFO]: Found mod file "cosycritters-0.3.3+1.21.1-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[20:32:10] [main/INFO]: Found mod file "entity_model_features-3.3.17-1.21-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[20:32:10] [main/INFO]: Found mod file "FarmersDelight-1.21.1-1.3.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[20:32:10] [main/INFO]: Found mod file "firelight-neoforge-1.0.4+mc1.21-1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[20:32:10] [main/INFO]: Found mod file "firstperson-neoforge-2.8.0-mc1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
```
