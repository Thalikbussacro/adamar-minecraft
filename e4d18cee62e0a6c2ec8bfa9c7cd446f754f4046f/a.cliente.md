# Cliente de teste

- Pack a
- Resultado: OK
- Arquivos .jar na pasta mods: 16. Mods de cliente esperados no teste: 15
- Fora deste teste, por prenderem o jogo numa tela: firstaid-1.3.8+neoforge1.21.1.jar 
- Erros no log, fora o ruído conhecido: 1
- Avisos no log: 82

## Primeiros erros

```
186:[01Jan2027 17:38:24.002] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
309:[01Jan2027 17:38:27.121] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=9'
310:[01Jan2027 17:38:27.122] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=5'
311:[01Jan2027 17:38:27.122] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=6'
312:[01Jan2027 17:38:27.122] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=7'
313:[01Jan2027 17:38:27.122] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=8'
314:[01Jan2027 17:38:27.122] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=1'
315:[01Jan2027 17:38:27.122] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=2'
316:[01Jan2027 17:38:27.122] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=3'
318:[01Jan2027 17:38:27.122] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=4'
320:[01Jan2027 17:38:27.122] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=15'
321:[01Jan2027 17:38:27.122] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=14'
322:[01Jan2027 17:38:27.122] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=0'
323:[01Jan2027 17:38:27.122] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=11'
324:[01Jan2027 17:38:27.122] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=10'
325:[01Jan2027 17:38:27.122] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=13'
326:[01Jan2027 17:38:27.122] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=12'
```

## Contexto do primeiro erro

```
[01Jan2027 17:38:24.002] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
[01Jan2027 17:38:24.182] [modloading-sync-worker/INFO] [Cold Sweat/]: Gathering Cold Sweat registries
[01Jan2027 17:38:24.182] [modloading-sync-worker/INFO] [Cold Sweat/]: The event bus was started early to gather Cold Sweat registries; it will now be stopped again until the correct loading phase.
[01Jan2027 17:38:24.232] [modloading-sync-worker/WARN] [mixin/]: @Inject(@At("INVOKE")) Shift.BY=2 on cold_sweat.mixin.json:MixinRegistration from mod cold_sweat::handler$beo000$cold_sweat$loadRegistryContents exceeds the maximum allowed va
[01Jan2027 17:38:25.158] [Render thread/INFO] [net.neoforged.neoforge.gametest.GameTestHooks/]: Enabled Gametest Namespaces: []
[01Jan2027 17:38:25.388] [Render thread/WARN] [ModernFix/]: Failed to initialize Linux Narrator. Make sure you have libflite installed!
[01Jan2027 17:38:25.413] [Render thread/INFO] [net.minecraft.server.packs.resources.ReloadableResourceManager/]: Reloading ResourceManager: vanilla, mod_resources, mod/sodium, mod/handbook, mod/fabric_api_base, mod/fabric_renderer_api_v1, m
[01Jan2027 17:38:25.515] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 17:38:25.515] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@3b60be3
[01Jan2027 17:38:25.525] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 17:38:25.526] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@3b60be3
[01Jan2027 17:38:25.526] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 17:38:25.526] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@3b60be3
[01Jan2027 17:38:25.526] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 17:38:25.526] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@3b60be3
[01Jan2027 17:38:25.526] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 17:38:25.526] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@3b60be3
```


## Linhas observadas

Total: 97

```
[17:38:14] [main/INFO]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[17:38:14] [main/INFO]: Found mod file "survivalistessentials-1.21.1-neoforge-6.3.1.5-NEOFORGE.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[17:38:14] [main/INFO]: Found mod file "ThirstWasTaken-1.21.1-2.1.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[17:38:14] [main/INFO]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[17:38:14] [main/INFO]: Found mod file "handbook-1.21.1-neoforge-1.2.3.jar" [parent: survivalistessentials-1.21.1-neoforge-6.3.1.5-NEOFORGE.jar, locator: jarinjar, reader: mod manifest]
[17:38:14] [main/INFO]: Found mod file "sable-companion-common-1.21.1-1.4.2.jar" [parent: ColdSweat-2.4.5.jar, locator: jarinjar, reader: mod manifest]
[17:38:14] [main/INFO]: Found mod file "whitenoise-1.21.1-neoforge-2.2.1.jar" [parent: survivalistessentials-1.21.1-neoforge-6.3.1.5-NEOFORGE.jar, locator: jarinjar, reader: mod manifest]
		Cold Sweat 2.4.5 (cold_sweat)
```
