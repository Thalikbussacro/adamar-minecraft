# Cliente de teste

- Pack a
- Resultado: FALHA (failure)
- Arquivos .jar na pasta mods: 17. Mods de cliente no pack: 16
- Erros no log, fora o ruído conhecido: 1
- Avisos no log: 83

## Primeiros erros

```
188:[01Jan2027 17:20:53.989] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
286:[01Jan2027 17:20:57.006] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=9'
287:[01Jan2027 17:20:57.006] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=5'
288:[01Jan2027 17:20:57.006] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=6'
289:[01Jan2027 17:20:57.006] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=7'
290:[01Jan2027 17:20:57.006] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=8'
291:[01Jan2027 17:20:57.006] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=1'
292:[01Jan2027 17:20:57.006] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=2'
293:[01Jan2027 17:20:57.006] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=3'
294:[01Jan2027 17:20:57.006] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=4'
295:[01Jan2027 17:20:57.006] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=15'
296:[01Jan2027 17:20:57.006] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=14'
297:[01Jan2027 17:20:57.006] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=0'
298:[01Jan2027 17:20:57.006] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=11'
299:[01Jan2027 17:20:57.007] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=10'
300:[01Jan2027 17:20:57.007] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=13'
301:[01Jan2027 17:20:57.007] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=12'
```

## Contexto do primeiro erro

```
[01Jan2027 17:20:53.989] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
[01Jan2027 17:20:54.209] [modloading-sync-worker/INFO] [Cold Sweat/]: Gathering Cold Sweat registries
[01Jan2027 17:20:54.210] [modloading-sync-worker/INFO] [Cold Sweat/]: The event bus was started early to gather Cold Sweat registries; it will now be stopped again until the correct loading phase.
[01Jan2027 17:20:54.234] [modloading-sync-worker/WARN] [mixin/]: @Inject(@At("INVOKE")) Shift.BY=2 on cold_sweat.mixin.json:MixinRegistration from mod cold_sweat::handler$beo000$cold_sweat$loadRegistryContents exceeds the maximum allowed va
[01Jan2027 17:20:55.110] [Render thread/INFO] [net.neoforged.neoforge.gametest.GameTestHooks/]: Enabled Gametest Namespaces: []
[01Jan2027 17:20:55.406] [Render thread/WARN] [ModernFix/]: Failed to initialize Linux Narrator. Make sure you have libflite installed!
[01Jan2027 17:20:55.421] [Render thread/INFO] [net.minecraft.server.packs.resources.ReloadableResourceManager/]: Reloading ResourceManager: vanilla, mod_resources, mod/sodium, mod/handbook, mod/fabric_api_base, mod/fabric_renderer_api_v1, m
[01Jan2027 17:20:55.492] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 17:20:55.492] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@108fd5d5
[01Jan2027 17:20:55.495] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 17:20:55.495] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@108fd5d5
[01Jan2027 17:20:55.496] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 17:20:55.496] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@108fd5d5
[01Jan2027 17:20:55.496] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 17:20:55.496] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@108fd5d5
[01Jan2027 17:20:55.496] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 17:20:55.496] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@108fd5d5
```

## Fim do log

```
[01Jan2027 17:35:27.804] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@782fc531
[01Jan2027 17:35:27.805] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Closing screen
[01Jan2027 17:35:27.806] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@57484e17
[01Jan2027 17:35:27.806] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Closing screen
[01Jan2027 17:35:27.807] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@39390c7c
[01Jan2027 17:35:27.808] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Closing screen
[01Jan2027 17:35:27.809] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@280fbfbd
[01Jan2027 17:35:27.809] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Closing screen
[01Jan2027 17:35:28.046] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@4e7e446b
[01Jan2027 17:35:28.047] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Closing screen
[01Jan2027 17:35:28.048] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@64a1027e
[01Jan2027 17:35:28.049] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Closing screen
[01Jan2027 17:35:28.050] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@62767455
[01Jan2027 17:35:28.050] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Closing screen
[01Jan2027 17:35:28.051] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@c0b34fb
[01Jan2027 17:35:28.052] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Closing screen
[01Jan2027 17:35:28.053] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@30ea640d
[01Jan2027 17:35:28.053] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Closing screen
[01Jan2027 17:35:28.342] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d313183
[01Jan2027 17:35:28.343] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Closing screen
[01Jan2027 17:35:28.344] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@58486032
[01Jan2027 17:35:28.344] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Closing screen
[01Jan2027 17:35:28.346] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@3be1ad3a
[01Jan2027 17:35:28.346] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Closing screen
[01Jan2027 17:35:28.347] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@463cc818
[01Jan2027 17:35:28.347] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Closing screen
[01Jan2027 17:35:28.348] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@42855475
[01Jan2027 17:35:28.348] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Closing screen
[01Jan2027 17:35:28.350] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@59d7e5e7
[01Jan2027 17:35:28.350] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Closing screen
```

## Fim da instalação do pack

```
(12/23) Downloaded DayZ Inventory
(13/23) Downloaded CreativeCore
(14/23) Downloaded Chunksmith
(15/23) Downloaded Thirst Was Taken
(16/23) Downloaded Sodium
(17/23) Downloaded Your Options Shall Be Neoforged (YOSBR)
(18/23) Downloaded Survivalist Essentials
(19/23) Downloaded spark
(20/23) Downloaded Cold Sweat
(21/23) Downloaded FIrst Aid New
(22/23) Downloaded ultraterraforged
(23/23) Downloaded Distant Horizons
Finished successfully!
Mods instalados em /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods:
  ColdSweat-2.4.5.jar
  CreativeCore_NEOFORGE_v2.13.59_mc1.21.1.jar
  DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar
  ItemPhysic_NEOFORGE_v1.8.19_mc1.21.1.jar
  ThirstWasTaken-1.21.1-2.1.5.jar
  chunksmith-5.2.2+1.21.1-neoforge.jar
  dayz-inventory-neoforge-1.21.1-2.1.0+mc1.21.1.jar
  ferritecore-7.0.3-neoforge.jar
  firstaid-1.3.8+neoforge1.21.1.jar
  lithium-neoforge-0.15.4+mc1.21.1.jar
  modernfix-neoforge-5.29.2+mc1.21.1.jar
  sodium-neoforge-0.8.15+mc1.21.1.jar
  spark-1.10.124-neoforge.jar
  survivalistessentials-1.21.1-neoforge-6.3.1.5-NEOFORGE.jar
  ultraterraforged-1.0.5+1.21.1-neoforge.jar
  yosbr-neo-0.1.2.1.jar
```

## Linhas observadas

Total: 15736

```
[17:20:43] [main/INFO]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[17:20:43] [main/INFO]: Found mod file "firstaid-1.3.8+neoforge1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[17:20:43] [main/INFO]: Found mod file "survivalistessentials-1.21.1-neoforge-6.3.1.5-NEOFORGE.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[17:20:43] [main/INFO]: Found mod file "ThirstWasTaken-1.21.1-2.1.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[17:20:43] [main/INFO]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[17:20:43] [main/INFO]: Found mod file "handbook-1.21.1-neoforge-1.2.3.jar" [parent: survivalistessentials-1.21.1-neoforge-6.3.1.5-NEOFORGE.jar, locator: jarinjar, reader: mod manifest]
[17:20:43] [main/INFO]: Found mod file "sable-companion-common-1.21.1-1.4.2.jar" [parent: ColdSweat-2.4.5.jar, locator: jarinjar, reader: mod manifest]
[17:20:43] [main/INFO]: Found mod file "whitenoise-1.21.1-neoforge-2.2.1.jar" [parent: survivalistessentials-1.21.1-neoforge-6.3.1.5-NEOFORGE.jar, locator: jarinjar, reader: mod manifest]
```
