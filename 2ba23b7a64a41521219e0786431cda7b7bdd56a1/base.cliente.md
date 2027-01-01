# Cliente de teste

- Pack base
- Resultado: OK
- Arquivos .jar na pasta mods: 48. Mods de cliente esperados no teste: 47
- Fora deste teste, por prenderem o jogo numa tela: firstaid-1.3.8+neoforge1.21.1.jar 
- Fotos de tela: 23 fotos, 14 diferentes, 10 no relatório. Ficam em telas/, ao lado deste relatório
- Erros no log, fora o ruído conhecido: 1
- Avisos no log: 162

## Primeiros erros

```
353:[01Jan2027 20:20:14.682] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
457:[01Jan2027 20:20:18.208] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=9'
459:[01Jan2027 20:20:18.211] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=5'
460:[01Jan2027 20:20:18.211] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=6'
461:[01Jan2027 20:20:18.211] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=7'
462:[01Jan2027 20:20:18.211] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=8'
463:[01Jan2027 20:20:18.211] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=1'
464:[01Jan2027 20:20:18.212] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=2'
465:[01Jan2027 20:20:18.212] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=3'
466:[01Jan2027 20:20:18.212] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=4'
467:[01Jan2027 20:20:18.212] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=15'
468:[01Jan2027 20:20:18.212] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=14'
469:[01Jan2027 20:20:18.212] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=0'
470:[01Jan2027 20:20:18.212] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=11'
471:[01Jan2027 20:20:18.212] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=10'
472:[01Jan2027 20:20:18.212] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=13'
473:[01Jan2027 20:20:18.212] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=12'
902:java.io.FileNotFoundException: /home/runner/work/adamar-minecraft/adamar-minecraft/run/config/darkness-biomes.json (No such file or directory)
```

## Contexto do primeiro erro

```
[01Jan2027 20:20:14.682] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
[01Jan2027 20:20:15.011] [modloading-sync-worker/INFO] [Cold Sweat/]: Gathering Cold Sweat registries
[01Jan2027 20:20:15.011] [modloading-sync-worker/INFO] [Cold Sweat/]: The event bus was started early to gather Cold Sweat registries; it will now be stopped again until the correct loading phase.
[01Jan2027 20:20:15.029] [modloading-sync-worker/WARN] [mixin/]: @Inject(@At("INVOKE")) Shift.BY=2 on cold_sweat.mixin.json:MixinRegistration from mod cold_sweat::handler$cmg000$cold_sweat$loadRegistryContents exceeds the maximum allowed va
[01Jan2027 20:20:15.731] [modloading-sync-worker/WARN] [net.neoforged.fml.config.ConfigTracker/CONFIG]: Configuration file /home/runner/work/adamar-minecraft/adamar-minecraft/run/config/particular-common.toml is not correct. Correcting
[01Jan2027 20:20:15.878] [Render thread/INFO] [net.minecraft.client.Options/]: Removed resource pack file/FreshAnimations_v1.11.3_1.20+.zip from incompatibility list because it's now compatible
[01Jan2027 20:20:16.033] [Render thread/INFO] [Sodium/]: Block minecraft:birch_leaves had its color provider replaced with sereneseasons.init.ModClient$$Lambda/0x00007fc3c524a438@7859fc7 and will not use per-vertex coloring
[01Jan2027 20:20:16.275] [Render thread/INFO] [Iris/]: Hardware information:
[01Jan2027 20:20:16.275] [Render thread/INFO] [Iris/]: CPU: 4x AMD EPYC 9V74 80-Core Processor
[01Jan2027 20:20:16.275] [Render thread/INFO] [Iris/]: GPU: llvmpipe (LLVM 22.1.2, 256 bits) (Supports OpenGL 4.6 (Core Profile) Mesa 26.2.4-1ubuntu1~26.04.1)
[01Jan2027 20:20:16.275] [Render thread/INFO] [Iris/]: OS: Linux (7.0.0-1024-azure)
[01Jan2027 20:20:16.367] [Render thread/INFO] [net.neoforged.neoforge.gametest.GameTestHooks/]: Enabled Gametest Namespaces: []
[01Jan2027 20:20:16.767] [Render thread/WARN] [ModernFix/]: Failed to initialize Linux Narrator. Make sure you have libflite installed!
[01Jan2027 20:20:16.781] [Render thread/INFO] [net.minecraft.server.packs.resources.ReloadableResourceManager/]: Reloading ResourceManager: vanilla, mod_resources, mod/sodium, mod/firelight, mod/fabric_renderer_api_v1, mod/mc_runtime_test, 
[01Jan2027 20:20:16.840] [NeoForge Version Check/INFO] [net.neoforged.fml.VersionChecker/]: [cameraoverhaul] Starting version check at https://github.com/Mirsario/Minecraft-CameraOverhaul/blob/dev/meta/ForgeUpdateCheck.json?raw=true
[01Jan2027 20:20:16.923] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 20:20:16.924] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@26abee34
```

