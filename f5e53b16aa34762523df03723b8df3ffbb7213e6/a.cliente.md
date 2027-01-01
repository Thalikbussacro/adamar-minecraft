# Cliente de teste

- Pack a
- Resultado: FALHA (failure)
- Arquivos .jar na pasta mods: 17. Mods de cliente no pack: 16
- Erros no log, fora o ruído conhecido: 1
- Avisos no log: 66

## Primeiros erros

```
188:[01Jan2027 17:02:50.942] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
```

## Contexto do primeiro erro

```
[01Jan2027 17:02:50.942] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
[01Jan2027 17:02:51.109] [modloading-sync-worker/INFO] [Cold Sweat/]: Gathering Cold Sweat registries
[01Jan2027 17:02:51.109] [modloading-sync-worker/INFO] [Cold Sweat/]: The event bus was started early to gather Cold Sweat registries; it will now be stopped again until the correct loading phase.
[01Jan2027 17:02:51.117] [modloading-sync-worker/WARN] [mixin/]: @Inject(@At("INVOKE")) Shift.BY=2 on cold_sweat.mixin.json:MixinRegistration from mod cold_sweat::handler$beo000$cold_sweat$loadRegistryContents exceeds the maximum allowed va
[01Jan2027 17:02:51.914] [Render thread/INFO] [net.neoforged.neoforge.gametest.GameTestHooks/]: Enabled Gametest Namespaces: []
[01Jan2027 17:02:52.130] [Render thread/WARN] [ModernFix/]: Failed to initialize Linux Narrator. Make sure you have libflite installed!
[01Jan2027 17:02:52.143] [Render thread/INFO] [net.minecraft.server.packs.resources.ReloadableResourceManager/]: Reloading ResourceManager: vanilla, mod_resources, mod/sodium, mod/handbook, mod/fabric_api_base, mod/fabric_renderer_api_v1, m
[01Jan2027 17:02:52.217] [Worker-ResourceReload-2/INFO] [firstaid/]: firstaid starting...
[01Jan2027 17:02:52.218] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 17:02:52.218] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@682482ee
[01Jan2027 17:02:52.220] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 17:02:52.220] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@682482ee
[01Jan2027 17:02:52.220] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 17:02:52.220] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@682482ee
[01Jan2027 17:02:52.220] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 17:02:52.220] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@682482ee
[01Jan2027 17:02:52.220] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
```

## Fim do log

```
[01Jan2027 17:17:14.528] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:14.529] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:14.530] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:14.687] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:14.689] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:14.690] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:14.862] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:14.864] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:14.865] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:14.866] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.040] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.041] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.042] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.197] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.198] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.199] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.351] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.353] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.354] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.547] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.549] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.549] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.550] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.718] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.719] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.720] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.721] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.899] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.900] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
[01Jan2027 17:17:15.901] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Screen not yet null: ichttt.mods.firstaid.client.gui.KnockdownNoticeScreen@d03ed5d
```

## Fim da instalação do pack

```
(12/23) Downloaded Lithium
(13/23) Downloaded Chunksmith
(14/23) Downloaded CreativeCore
(15/23) Downloaded Sodium
(16/23) Downloaded FIrst Aid New
(17/23) Downloaded Your Options Shall Be Neoforged (YOSBR)
(18/23) Downloaded Thirst Was Taken
(19/23) Downloaded Survivalist Essentials
(20/23) Downloaded spark
(21/23) Downloaded Cold Sweat
(22/23) Downloaded Distant Horizons
(23/23) Downloaded ultraterraforged
Finished successfully!
Mods instalados em /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods:
  ColdSweat-2.5-b01a.jar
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

Total: 16213

```
[17:02:43] [main/INFO]: Found mod file "ColdSweat-2.5-b01a.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[17:02:43] [main/INFO]: Found mod file "firstaid-1.3.8+neoforge1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[17:02:43] [main/INFO]: Found mod file "survivalistessentials-1.21.1-neoforge-6.3.1.5-NEOFORGE.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[17:02:43] [main/INFO]: Found mod file "ThirstWasTaken-1.21.1-2.1.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[17:02:43] [main/INFO]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[17:02:43] [main/INFO]: Found mod file "handbook-1.21.1-neoforge-1.2.3.jar" [parent: survivalistessentials-1.21.1-neoforge-6.3.1.5-NEOFORGE.jar, locator: jarinjar, reader: mod manifest]
[17:02:43] [main/INFO]: Found mod file "sable-companion-common-1.21.1-1.4.2.jar" [parent: ColdSweat-2.5-b01a.jar, locator: jarinjar, reader: mod manifest]
[17:02:43] [main/INFO]: Found mod file "whitenoise-1.21.1-neoforge-2.2.1.jar" [parent: survivalistessentials-1.21.1-neoforge-6.3.1.5-NEOFORGE.jar, locator: jarinjar, reader: mod manifest]
```
