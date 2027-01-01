# Servidor de teste

- Resultado: OK
- Pack b, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até o fim: 50s
- Linha de carga: 3:03.573] [Server thread/INFO] [net.minecraft.server.dedicated.DedicatedServer/]: Done (10.320s)! For help, type "help"
- Erros no log: 0
- Avisos no log: 30

## Primeiros erros

```
69:[01Jan2027 12:02:46.288] [main/WARN] [mixin/]: Error loading class: dev/worldgen/abridged/worldgen/structure/BridgeStructure (java.lang.ClassNotFoundException: dev.worldgen.abridged.worldgen.structure.BridgeStructure)
70:[01Jan2027 12:02:46.292] [main/WARN] [mixin/]: Error loading class: com/seibel/distanthorizons/common/wrappers/worldGeneration/DhRoughSurfaceGenerator_neoforge (java.lang.ClassNotFoundException: com.seibel.distanthorizons.common.wrappers.worldGeneration.DhR
71:[01Jan2027 12:02:46.293] [main/WARN] [mixin/]: Error loading class: com/seibel/distanthorizons/common/wrappers/worldGeneration/DhRoughSurfaceGenerator (java.lang.ClassNotFoundException: com.seibel.distanthorizons.common.wrappers.worldGeneration.DhRoughSurfa
72:[01Jan2027 12:02:46.294] [main/WARN] [mixin/]: Error loading class: traben/flowing_fluids/config/FFConfig (java.lang.ClassNotFoundException: traben.flowing_fluids.config.FFConfig)
73:[01Jan2027 12:02:46.294] [main/WARN] [mixin/]: Error loading class: traben/flowing_fluids/PlugWaterFeature (java.lang.ClassNotFoundException: traben.flowing_fluids.PlugWaterFeature)
74:[01Jan2027 12:02:46.295] [main/WARN] [mixin/]: Error loading class: mod/bluestaggo/modernerbeta/level/chunk/ModernBetaChunkGenerator (java.lang.ClassNotFoundException: mod.bluestaggo.modernerbeta.level.chunk.ModernBetaChunkGenerator)
75:[01Jan2027 12:02:46.300] [main/WARN] [mixin/]: Error loading class: com/simibubi/create/content/kinetics/waterwheel/WaterWheelBlockEntity (java.lang.ClassNotFoundException: com.simibubi.create.content.kinetics.waterwheel.WaterWheelBlockEntity)
76:[01Jan2027 12:02:46.301] [main/WARN] [mixin/]: Error loading class: com/zurrtum/create/content/kinetics/waterwheel/WaterWheelBlockEntity (java.lang.ClassNotFoundException: com.zurrtum.create.content.kinetics.waterwheel.WaterWheelBlockEntity)
77:[01Jan2027 12:02:46.301] [main/WARN] [mixin/]: Error loading class: com/pockyl/dhturbo/surface/ColumnBuilder (java.lang.ClassNotFoundException: com.pockyl.dhturbo.surface.ColumnBuilder)
78:[01Jan2027 12:02:46.302] [main/WARN] [mixin/]: Error loading class: com/pockyl/dhturbo/dh/TurboWorldGenerator (java.lang.ClassNotFoundException: com.pockyl.dhturbo.dh.TurboWorldGenerator)
```


## Comandos no servidor

```
> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (2.102 ms/tick)
The End: 20.000 TPS (0.086 ms/tick)
The Nether: 20.000 TPS (0.031 ms/tick)
Overall: 20.000 TPS (2.270 ms/tick)

> neoforge mods
Mod List: 
• server-1.21.1-20240808.144430-srg.jar : minecraft (1.21.1) - 1 [locator: production server provider +net.neoforged:neoforge:21.1.269:server]
• ferritecore-7.0.3-neoforge.jar : ferritecore (7.0.3) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]
• CreativeCore_NEOFORGE_v2.13.59_mc1.21.1.jar : creativecore (2.13.59) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]
• ItemPhysic_NEOFORGE_v1.8.19_mc1.21.1.jar : itemphysic (1.8.19) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]
• yosbr-neo-0.1.2.1.jar : yosbr (0.1.2.1) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]
• lithostitched-1.8.1-neoforge-21.1.jar : lithostitched (1.8.1) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]
• lithium-neoforge-0.15.4+mc1.21.1.jar : lithium (0.15.4+mc1.21.1) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]
• apollib-1.2.0-neoforge-21.1.jar : apollib (1.2.0) - 1 [parent: lithostitched-1.8.1-neoforge-21.1.jar, locator: jarinjar, reader: mod manifest]
• spark-1.10.124-neoforge.jar : spark (1.10.124) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]
• dayz-inventory-neoforge-1.21.1-2.1.0+mc1.21.1.jar : dayz_inventory (2.1.0) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]
• neoforge-21.1.269-universal.jar : neoforge (21.1.269) - 1 [locator: PathBasedLocator[name=neoforge, paths=[libraries/net/neoforged/neoforge/21.1.269/neoforge-21.1.269-universal.jar]], reader: mod ma
• modernfix-neoforge-5.29.2+mc1.21.1.jar : modernfix (5.29.2+mc1.21.1) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]
• tectonic-3.0.28-neoforge-21.1.jar : tectonic (3.0.28) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]
• dynamicwaters-15.1.0-neoforge+1.21.1.jar : dynamicwaters (15.1.0) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]
• chunksmith-5.2.2+1.21.1-neoforge.jar : chunksmith (5.2.2) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]

```
