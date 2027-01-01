# Cliente de teste

- Pack a
- Resultado: OK
- Arquivos .jar na pasta mods: 49. Mods de cliente esperados no teste: 48
- Fora deste teste, por prenderem o jogo numa tela: firstaid-1.3.8+neoforge1.21.1.jar 
- Fotos de tela: 35 fotos, 16 diferentes, 10 no relatório. Ficam em telas/, ao lado deste relatório
- Erros no log, fora o ruído conhecido: 1
- Avisos no log: 162

## Primeiros erros

```
364:[01Jan2027 19:59:54.232] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
466:[01Jan2027 19:59:57.412] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=9'
467:[01Jan2027 19:59:57.412] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=5'
468:[01Jan2027 19:59:57.412] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=6'
469:[01Jan2027 19:59:57.412] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=7'
470:[01Jan2027 19:59:57.412] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=8'
471:[01Jan2027 19:59:57.412] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=1'
472:[01Jan2027 19:59:57.412] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=2'
473:[01Jan2027 19:59:57.412] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=3'
474:[01Jan2027 19:59:57.412] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=4'
475:[01Jan2027 19:59:57.412] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=15'
476:[01Jan2027 19:59:57.412] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=14'
477:[01Jan2027 19:59:57.412] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=0'
478:[01Jan2027 19:59:57.412] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=11'
479:[01Jan2027 19:59:57.412] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=10'
480:[01Jan2027 19:59:57.412] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=13'
481:[01Jan2027 19:59:57.412] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=12'
965:java.io.FileNotFoundException: /home/runner/work/adamar-minecraft/adamar-minecraft/run/config/darkness-biomes.json (No such file or directory)
```

## Contexto do primeiro erro

```
[01Jan2027 19:59:54.232] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
[01Jan2027 19:59:54.568] [modloading-sync-worker/INFO] [Cold Sweat/]: Gathering Cold Sweat registries
[01Jan2027 19:59:54.568] [modloading-sync-worker/INFO] [Cold Sweat/]: The event bus was started early to gather Cold Sweat registries; it will now be stopped again until the correct loading phase.
[01Jan2027 19:59:54.589] [modloading-sync-worker/WARN] [mixin/]: @Inject(@At("INVOKE")) Shift.BY=2 on cold_sweat.mixin.json:MixinRegistration from mod cold_sweat::handler$cnh000$cold_sweat$loadRegistryContents exceeds the maximum allowed va
[01Jan2027 19:59:54.996] [modloading-sync-worker/WARN] [net.neoforged.fml.config.ConfigTracker/CONFIG]: Configuration file /home/runner/work/adamar-minecraft/adamar-minecraft/run/config/particular-common.toml is not correct. Correcting
[01Jan2027 19:59:55.133] [Render thread/INFO] [net.minecraft.client.Options/]: Removed resource pack file/FreshAnimations_v1.11.3_1.20+.zip from incompatibility list because it's now compatible
[01Jan2027 19:59:55.267] [Render thread/INFO] [Sodium/]: Block minecraft:birch_leaves had its color provider replaced with sereneseasons.init.ModClient$$Lambda/0x00007f4531312e00@f36c8b1 and will not use per-vertex coloring
[01Jan2027 19:59:55.518] [Render thread/INFO] [Iris/]: Hardware information:
[01Jan2027 19:59:55.518] [Render thread/INFO] [Iris/]: CPU: 4x Intel(R) Xeon(R) 6975P-C
[01Jan2027 19:59:55.519] [Render thread/INFO] [Iris/]: GPU: llvmpipe (LLVM 22.1.2, 256 bits) (Supports OpenGL 4.6 (Core Profile) Mesa 26.2.4-1ubuntu1~26.04.1)
[01Jan2027 19:59:55.519] [Render thread/INFO] [Iris/]: OS: Linux (7.0.0-1021-aws)
[01Jan2027 19:59:55.627] [Render thread/INFO] [net.neoforged.neoforge.gametest.GameTestHooks/]: Enabled Gametest Namespaces: []
[01Jan2027 19:59:55.978] [Render thread/WARN] [ModernFix/]: Failed to initialize Linux Narrator. Make sure you have libflite installed!
[01Jan2027 19:59:55.993] [Render thread/INFO] [net.minecraft.server.packs.resources.ReloadableResourceManager/]: Reloading ResourceManager: vanilla, mod_resources, mod/sodium, mod/firelight, mod/fabric_renderer_api_v1, mod/mc_runtime_test, 
[01Jan2027 19:59:56.127] [NeoForge Version Check/INFO] [net.neoforged.fml.VersionChecker/]: [cameraoverhaul] Starting version check at https://github.com/Mirsario/Minecraft-CameraOverhaul/blob/dev/meta/ForgeUpdateCheck.json?raw=true
[01Jan2027 19:59:56.175] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 19:59:56.175] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@4ad0465c
```


## Linhas observadas

Total: 183

```
[19:59:44] [main/INFO]: Found mod file "AmbientSounds_NEOFORGE_v6.4.1_mc1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:59:44] [main/INFO]: Found mod file "CameraOverhaul-v2.1.2-neoforge+mc[1.21-1.21.1].jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:59:44] [main/INFO]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:59:44] [main/INFO]: Found mod file "cosycritters-0.3.3+1.21.1-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:59:44] [main/INFO]: Found mod file "entity_model_features-3.3.17-1.21-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:59:44] [main/INFO]: Found mod file "FarmersDelight-1.21.1-1.3.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:59:44] [main/INFO]: Found mod file "firelight-neoforge-1.0.4+mc1.21-1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:59:44] [main/INFO]: Found mod file "firstperson-neoforge-2.8.0-mc1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
```
