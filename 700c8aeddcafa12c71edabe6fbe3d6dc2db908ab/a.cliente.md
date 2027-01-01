# Cliente de teste

- Pack a
- Resultado: OK
- Arquivos .jar na pasta mods: 38. Mods de cliente esperados no teste: 37
- Fora deste teste, por prenderem o jogo numa tela: firstaid-1.3.8+neoforge1.21.1.jar 
- Fotos de tela: 25 fotos, 8 diferentes, 8 no relatório. Ficam em telas/, ao lado deste relatório
- Erros no log, fora o ruído conhecido: 1
- Avisos no log: 138

## Primeiros erros

```
304:[01Jan2027 19:33:14.839] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
403:[01Jan2027 19:33:17.709] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=9'
404:[01Jan2027 19:33:17.709] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=5'
405:[01Jan2027 19:33:17.709] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=6'
406:[01Jan2027 19:33:17.709] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=7'
407:[01Jan2027 19:33:17.709] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=8'
408:[01Jan2027 19:33:17.709] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=1'
409:[01Jan2027 19:33:17.709] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=2'
410:[01Jan2027 19:33:17.709] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=3'
411:[01Jan2027 19:33:17.709] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=4'
412:[01Jan2027 19:33:17.709] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=15'
413:[01Jan2027 19:33:17.709] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=14'
414:[01Jan2027 19:33:17.709] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=0'
415:[01Jan2027 19:33:17.709] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=11'
416:[01Jan2027 19:33:17.709] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=10'
417:[01Jan2027 19:33:17.709] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=13'
418:[01Jan2027 19:33:17.709] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=12'
872:java.io.FileNotFoundException: /home/runner/work/adamar-minecraft/adamar-minecraft/run/config/darkness-biomes.json (No such file or directory)
```

## Contexto do primeiro erro

```
[01Jan2027 19:33:14.839] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
[01Jan2027 19:33:15.152] [modloading-sync-worker/INFO] [Cold Sweat/]: Gathering Cold Sweat registries
[01Jan2027 19:33:15.152] [modloading-sync-worker/INFO] [Cold Sweat/]: The event bus was started early to gather Cold Sweat registries; it will now be stopped again until the correct loading phase.
[01Jan2027 19:33:15.201] [modloading-sync-worker/WARN] [mixin/]: @Inject(@At("INVOKE")) Shift.BY=2 on cold_sweat.mixin.json:MixinRegistration from mod cold_sweat::handler$blj000$cold_sweat$loadRegistryContents exceeds the maximum allowed va
[01Jan2027 19:33:15.693] [Render thread/INFO] [Sodium/]: Block minecraft:birch_leaves had its color provider replaced with sereneseasons.init.ModClient$$Lambda/0x00007fe0592ac658@2faae7f6 and will not use per-vertex coloring
[01Jan2027 19:33:15.939] [Render thread/INFO] [net.neoforged.neoforge.gametest.GameTestHooks/]: Enabled Gametest Namespaces: []
[01Jan2027 19:33:16.204] [Render thread/WARN] [ModernFix/]: Failed to initialize Linux Narrator. Make sure you have libflite installed!
[01Jan2027 19:33:16.217] [Render thread/INFO] [net.minecraft.server.packs.resources.ReloadableResourceManager/]: Reloading ResourceManager: vanilla, mod_resources, mod/sodium, mod/farmersdelight, mod/firelight, mod/handbook, mod/ambientsoun
[01Jan2027 19:33:16.337] [NeoForge Version Check/INFO] [net.neoforged.fml.VersionChecker/]: [sound_physics_remastered] Starting version check at https://update.maxhenkel.de/neoforge/sound_physics_remastered
[01Jan2027 19:33:16.360] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 19:33:16.360] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@5cbf9aee
[01Jan2027 19:33:16.369] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 19:33:16.370] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@5cbf9aee
[01Jan2027 19:33:16.370] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 19:33:16.370] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@5cbf9aee
[01Jan2027 19:33:16.370] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 19:33:16.370] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@5cbf9aee
```


## Linhas observadas

Total: 163

```
[19:33:06] [main/INFO]: Found mod file "AmbientSounds_NEOFORGE_v6.4.1_mc1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:33:06] [main/INFO]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:33:06] [main/INFO]: Found mod file "cosycritters-0.3.3+1.21.1-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:33:06] [main/INFO]: Found mod file "FarmersDelight-1.21.1-1.3.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:33:06] [main/INFO]: Found mod file "firelight-neoforge-1.0.4+mc1.21-1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:33:06] [main/INFO]: Found mod file "particlerain-4.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:33:06] [main/INFO]: Found mod file "particular-1.21.1-NeoForge-1.6.3.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:33:06] [main/INFO]: Found mod file "SereneSeasons-neoforge-1.21.1-10.1.0.9.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
```
