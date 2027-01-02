# Cliente de teste

- Pack worldgenesis
- Resultado: OK
- Arquivos .jar na pasta mods: 52. Mods de cliente esperados no teste: 50
- Fora deste teste, por prenderem o jogo numa tela: firstaid-1.3.8+neoforge1.21.1.jar 
- Fotos de tela: 295 fotos, 53 diferentes, 10 no relatório. Ficam em telas/, ao lado deste relatório
- Erros no log, fora o ruído conhecido: 1
- Avisos no log: 179

## Primeiros erros

```
369:[02Jan2027 13:56:29.201] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
479:[02Jan2027 13:56:33.587] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=9'
480:[02Jan2027 13:56:33.588] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=5'
481:[02Jan2027 13:56:33.588] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=6'
482:[02Jan2027 13:56:33.588] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=7'
483:[02Jan2027 13:56:33.588] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=8'
484:[02Jan2027 13:56:33.588] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=1'
485:[02Jan2027 13:56:33.588] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=2'
486:[02Jan2027 13:56:33.588] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=3'
487:[02Jan2027 13:56:33.588] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=4'
488:[02Jan2027 13:56:33.588] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=15'
489:[02Jan2027 13:56:33.588] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=14'
490:[02Jan2027 13:56:33.588] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=0'
491:[02Jan2027 13:56:33.588] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=11'
492:[02Jan2027 13:56:33.589] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=10'
493:[02Jan2027 13:56:33.589] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=13'
494:[02Jan2027 13:56:33.589] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=12'
1163:java.io.FileNotFoundException: /home/runner/work/adamar-minecraft/adamar-minecraft/run/config/darkness-biomes.json (No such file or directory)
1438:java.util.concurrent.RejectedExecutionException: Task java.util.concurrent.CompletableFuture$AsyncRun@4f4155b2 rejected from java.util.concurrent.ThreadPoolExecutor@d33be88[Terminated, pool size = 0, active threads = 0, queued tasks = 0, completed tasks =
```

## Contexto do primeiro erro

```
[02Jan2027 13:56:29.201] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
[02Jan2027 13:56:29.547] [modloading-sync-worker/INFO] [Cold Sweat/]: Gathering Cold Sweat registries
[02Jan2027 13:56:29.547] [modloading-sync-worker/INFO] [Cold Sweat/]: The event bus was started early to gather Cold Sweat registries; it will now be stopped again until the correct loading phase.
[02Jan2027 13:56:29.571] [modloading-sync-worker/WARN] [mixin/]: @Inject(@At("INVOKE")) Shift.BY=2 on cold_sweat.mixin.json:MixinRegistration from mod cold_sweat::handler$cpk000$cold_sweat$loadRegistryContents exceeds the maximum allowed va
[02Jan2027 13:56:30.314] [modloading-sync-worker/WARN] [net.neoforged.fml.config.ConfigTracker/CONFIG]: Configuration file /home/runner/work/adamar-minecraft/adamar-minecraft/run/config/particular-common.toml is not correct. Correcting
[02Jan2027 13:56:30.527] [Render thread/INFO] [net.minecraft.client.Options/]: Removed resource pack file/FreshAnimations_v1.11.3_1.20+.zip from incompatibility list because it's now compatible
[02Jan2027 13:56:30.679] [Render thread/INFO] [Sodium/]: Block minecraft:birch_leaves had its color provider replaced with sereneseasons.init.ModClient$$Lambda/0x00007f70bd34ad30@72b4ecb2 and will not use per-vertex coloring
[02Jan2027 13:56:31.003] [Render thread/INFO] [Iris/]: Hardware information:
[02Jan2027 13:56:31.004] [Render thread/INFO] [Iris/]: CPU: 4x Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz
[02Jan2027 13:56:31.004] [Render thread/INFO] [Iris/]: GPU: llvmpipe (LLVM 22.1.2, 256 bits) (Supports OpenGL 4.6 (Core Profile) Mesa 26.2.4-1ubuntu1~26.04.1)
[02Jan2027 13:56:31.004] [Render thread/INFO] [Iris/]: OS: Linux (7.0.0-1024-azure)
[02Jan2027 13:56:31.622] [Render thread/WARN] [ModernFix/]: Failed to initialize Linux Narrator. Make sure you have libflite installed!
[02Jan2027 13:56:31.641] [Render thread/INFO] [net.minecraft.server.packs.resources.ReloadableResourceManager/]: Reloading ResourceManager: vanilla, mod_resources, mod/sodium, mod/firelight, mod/fabric_renderer_api_v1, mod/mc_runtime_test, 
[02Jan2027 13:56:31.807] [NeoForge Version Check/INFO] [net.neoforged.fml.VersionChecker/]: [cameraoverhaul] Starting version check at https://github.com/Mirsario/Minecraft-CameraOverhaul/blob/dev/meta/ForgeUpdateCheck.json?raw=true
[02Jan2027 13:56:31.821] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[02Jan2027 13:56:31.821] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@51a7ee4e
[02Jan2027 13:56:31.832] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
```


## Linhas observadas

Total: 318

```
[13:56:15] [main/INFO]: Found mod file "AmbientSounds_NEOFORGE_v6.4.1_mc1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[13:56:15] [main/INFO]: Found mod file "CameraOverhaul-v2.1.2-neoforge+mc[1.21-1.21.1].jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[13:56:15] [main/INFO]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[13:56:15] [main/INFO]: Found mod file "cosycritters-0.3.3+1.21.1-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[13:56:15] [main/INFO]: Found mod file "entity_model_features-3.3.17-1.21-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[13:56:15] [main/INFO]: Found mod file "FarmersDelight-1.21.1-1.3.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[13:56:15] [main/INFO]: Found mod file "firelight-neoforge-1.0.4+mc1.21-1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[13:56:15] [main/INFO]: Found mod file "firstperson-neoforge-2.8.0-mc1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
```
