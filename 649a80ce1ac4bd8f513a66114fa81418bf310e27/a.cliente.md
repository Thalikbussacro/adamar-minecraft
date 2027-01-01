# Cliente de teste

- Pack a
- Resultado: OK
- Arquivos .jar na pasta mods: 14
- Erros no log, fora o ruído conhecido: 1
- Avisos no log: 36

## Primeiros erros

```
520:[01Jan2027 12:10:42.652] [Render thread/ERROR] [net.neoforged.bus.EventBus/EVENTBUS]: Exception caught during firing event: Cannot invoke "java.util.Map.forEach(java.util.function.BiConsumer)" because "this.results" is null
526:java.lang.NullPointerException: Cannot invoke "java.util.Map.forEach(java.util.function.BiConsumer)" because "this.results" is null
928:[01Jan2027 12:11:41.747] [DH-Request Module Ticker [minecraft:overworld] Thread[0]/WARN] [DistantHorizons-LOD World Gen - Rough Surface Height/]: Unable to use caveless density, using slower final density. Error: [java.lang.InterruptedException].
929:java.lang.RuntimeException: java.lang.InterruptedException
985:Caused by: java.lang.InterruptedException
```


## Linhas observadas

Total: 23

```
[12:10:20] [main/INFO]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 12:10:31.454] [modloading-worker-0/INFO] [world_preview_compat/]: Detected 20 installed mods: [minecraft, fabric_api_base, fabric_renderer_api_v1, ferritecore, creativecore, mc_runtime_test, world_preview, distanthorizons, itemph
[01Jan2027 12:10:32.840] [Render thread/INFO] [net.minecraft.server.packs.resources.ReloadableResourceManager/]: Reloading ResourceManager: vanilla, mod_resources, mod/sodium, mod/fabric_api_base, mod/fabric_renderer_api_v1, mod/ferritecore
[01Jan2027 12:10:41.678] [Render thread/INFO] [net.minecraft.data.DataGenerator/]: Starting provider: preset/Tags for ultraterraforged:worldgen/surface_layers mod id vanilla
[01Jan2027 12:10:41.678] [Render thread/INFO] [net.minecraft.data.DataGenerator/]: preset/Tags for ultraterraforged:worldgen/surface_layers mod id vanilla finished after 0 ms
[01Jan2027 12:10:41.762] [Render thread/INFO] [UltraTerraForged/]: Wrote preset datapack to /tmp/mcworld-16079256454946749717/ultraterraforged-preset-823b73705b34.zip
[01Jan2027 12:10:43.175] [Server thread/INFO] [UltraTerraForged/]: Applying the 30 biome modifiers of the world's preset
```
