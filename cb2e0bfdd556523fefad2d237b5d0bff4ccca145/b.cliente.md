# Cliente de teste

- Pack b
- Resultado: OK
- Arquivos .jar na pasta mods: 16. Mods de cliente no pack: 15
- Erros no log, fora o ruído conhecido: 0
- Avisos no log: 44

## Primeiros erros

```
236:[01Jan2027 16:56:40.670] [Worker-ResourceReload-0/WARN] [net.minecraft.client.resources.model.ModelBakery/]: Unable to load model: 'dynamicwaters:block/river_water' referenced from: dynamicwaters:block/river_water: java.io.FileNotFoundException: dynamicwat
```


## Linhas observadas

Total: 73

```
[16:56:29] [main/INFO]: Found mod file "dynamicwaters-15.1.0-neoforge+1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[16:56:29] [main/INFO]: Found mod file "lithostitched-1.8.1-neoforge-21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[16:56:29] [main/INFO]: Found mod file "tectonic-3.0.28-neoforge-21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[16:56:29] [main/INFO]: Found mod file "apollib-1.2.0-neoforge-21.1.jar" [parent: lithostitched-1.8.1-neoforge-21.1.jar, locator: jarinjar, reader: mod manifest]
		Dynamic Waters 15.1.0 (dynamicwaters)
		Lithostitched 1.8.1 (lithostitched)
		Tectonic 3.0.28 (tectonic)
[01Jan2027 16:56:38.316] [modloading-worker-0/INFO] [world_preview_compat/]: Detected 23 installed mods: [minecraft, fabric_api_base, fabric_renderer_api_v1, ferritecore, creativecore, mc_runtime_test, distanthorizons, world_preview, itemph
```
