# Cliente de teste

- Pack a
- Resultado: OK
- Arquivos .jar na pasta mods: 14
- Erros no log, fora o ruído conhecido: 1
- Avisos no log: 35

## Primeiros erros

```
498:[01Jan2027 12:39:31.970] [Render thread/ERROR] [net.neoforged.bus.EventBus/EVENTBUS]: Exception caught during firing event: Cannot invoke "java.util.Map.forEach(java.util.function.BiConsumer)" because "this.results" is null
504:java.lang.NullPointerException: Cannot invoke "java.util.Map.forEach(java.util.function.BiConsumer)" because "this.results" is null
```

## Contexto do primeiro erro

```
[01Jan2027 12:39:31.970] [Render thread/ERROR] [net.neoforged.bus.EventBus/EVENTBUS]: Exception caught during firing event: Cannot invoke "java.util.Map.forEach(java.util.function.BiConsumer)" because "this.results" is null
	Index: 1
	Listeners:
		0: net.neoforged.neoforge.common.NeoForgeMod$$Lambda/0x00007f9f80e06cf0@66b459d8
		1: net.neoforged.bus.EventListenerFactory$tagsUpdated/0x00007f9f80e08400@60160088
		2: net.neoforged.bus.EventListenerFactory$onTags/0x00007f9f80ddd000@32c5e664
java.lang.NullPointerException: Cannot invoke "java.util.Map.forEach(java.util.function.BiConsumer)" because "this.results" is null
	at TRANSFORMER/neoforge@21.1.269/net.neoforged.neoforge.registries.DataMapLoader.apply(DataMapLoader.java:67)
	at TRANSFORMER/neoforge@21.1.269/net.neoforged.neoforge.common.NeoForgeEventHandler.tagsUpdated(NeoForgeEventHandler.java:106)
	at MC-BOOTSTRAP/net.neoforged.bus/net.neoforged.bus.EventBus.post(EventBus.java:360)
	at MC-BOOTSTRAP/net.neoforged.bus/net.neoforged.bus.EventBus.post(EventBus.java:328)
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.server.ReloadableServerResources.updateRegistryTags(ReloadableServerResources.java:143)
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.server.WorldLoader.lambda$load$1(WorldLoader.java:64)
	at java.base/java.util.concurrent.CompletableFuture$UniApply.tryFire(CompletableFuture.java:646)
	at java.base/java.util.concurrent.CompletableFuture$Completion.run(CompletableFuture.java:482)
	at TRANSFORMER/world_preview@1.5.9/caeruleusTait.world.preview.backend.runtime.PreviewReloadTasks$Task.run(PreviewReloadTasks.java:87)
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.util.thread.BlockableEventLoop.doRunTask(BlockableEventLoop.java:148)
```


## Linhas observadas

Total: 10

```
[12:39:13] [main/INFO]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 12:39:22.778] [modloading-worker-0/INFO] [world_preview_compat/]: Detected 20 installed mods: [minecraft, fabric_api_base, fabric_renderer_api_v1, ferritecore, creativecore, mc_runtime_test, world_preview, distanthorizons, itemph
[01Jan2027 12:39:23.976] [Render thread/INFO] [net.minecraft.server.packs.resources.ReloadableResourceManager/]: Reloading ResourceManager: vanilla, mod_resources, mod/sodium, mod/fabric_api_base, mod/fabric_renderer_api_v1, mod/ferritecore
[01Jan2027 12:39:31.498] [Render thread/INFO] [net.minecraft.data.DataGenerator/]: Starting provider: preset/Tags for ultraterraforged:worldgen/surface_layers mod id vanilla
[01Jan2027 12:39:31.499] [Render thread/INFO] [net.minecraft.data.DataGenerator/]: preset/Tags for ultraterraforged:worldgen/surface_layers mod id vanilla finished after 0 ms
[01Jan2027 12:39:31.554] [Render thread/INFO] [UltraTerraForged/]: Wrote preset datapack to /tmp/mcworld-15041553758992552257/ultraterraforged-preset-823b73705b34.zip
[01Jan2027 12:39:32.472] [Server thread/INFO] [UltraTerraForged/]: Applying the 30 biome modifiers of the world's preset
```
