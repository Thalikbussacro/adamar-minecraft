# Servidor de teste

- Resultado: OK
- Pack c, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 363s
- Linha de carga: Done (319.407s)!
- Erros no log: 1
- Avisos no log: 65
- Arquivos .jar na pasta mods do servidor: 32. Mods de servidor no pack: 32

## Primeiros erros

```
177:[01Jan2027 21:07:11.769] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
338:java.util.concurrent.RejectedExecutionException: Task java.util.concurrent.CompletableFuture$AsyncRun@54d01034 rejected from java.util.concurrent.ThreadPoolExecutor@74c7aeb0[Terminated, pool size = 0, active threads = 0, queued tasks = 0, completed tasks =
377:java.util.concurrent.RejectedExecutionException: Task java.util.concurrent.CompletableFuture$AsyncRun@54d01034 rejected from java.util.concurrent.ThreadPoolExecutor@74c7aeb0[Terminated, pool size = 0, active threads = 0, queued tasks = 0, completed tasks =
```

## Contexto da primeira exceção

```
[01Jan2027 21:12:40.984] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: ThreadedAnvilChunkStorage (world): All chunks are saved
[01Jan2027 21:12:40.984] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: ThreadedAnvilChunkStorage (DIM1): All chunks are saved
[01Jan2027 21:12:40.984] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: ThreadedAnvilChunkStorage (DIM-1): All chunks are saved
[01Jan2027 21:12:40.984] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: ThreadedAnvilChunkStorage: All dimensions are saved
[01Jan2027 21:12:41.067] [Server thread/INFO] [Chunksmith/]: Chunksmith: LOD store: 49 chunks, 238972 bytes (4.8 KB/chunk), 0 synchronous writes
[01Jan2027 21:12:41.066] [streamsreflowing-prefetch/WARN] [StreamsReflowing/]: Streams Reflowing: preparing the streams of plate (-1,-1) failed (attempt 1); land there generates without them until this is fixed.
java.util.concurrent.RejectedExecutionException: Task java.util.concurrent.CompletableFuture$AsyncRun@54d01034 rejected from java.util.concurrent.ThreadPoolExecutor@74c7aeb0[Terminated, pool size = 0, active threads = 0, queued tasks = 0, c
	at java.base/java.util.concurrent.ThreadPoolExecutor$AbortPolicy.rejectedExecution(Unknown Source) ~[?:?]
	at java.base/java.util.concurrent.ThreadPoolExecutor.reject(Unknown Source) ~[?:?]
	at java.base/java.util.concurrent.ThreadPoolExecutor.execute(Unknown Source) ~[?:?]
	at java.base/java.util.concurrent.CompletableFuture.asyncRunStage(Unknown Source) ~[?:?]
	at java.base/java.util.concurrent.CompletableFuture.runAsync(Unknown Source) ~[?:?]
	at TRANSFORMER/ultraterraforged@1.0.5+1.21.1/com.pandaismyname1.ultraterraforged.world.worldgen.tile.TileGenerator.generate(TileGenerator.java:52) ~[ultraterraforged-1.0.5+1.21.1-neoforge.jar%23179!/:?]
	at TRANSFORMER/ultraterraforged@1.0.5+1.21.1/com.pandaismyname1.ultraterraforged.world.worldgen.tile.TileCache.lambda$computeEntry$1(TileCache.java:89) ~[ultraterraforged-1.0.5+1.21.1-neoforge.jar%23179!/:?]
	at MC-BOOTSTRAP/it.unimi.dsi.fastutil@8.5.12/it.unimi.dsi.fastutil.longs.Long2ObjectLinkedOpenHashMap.computeIfAbsent(Long2ObjectLinkedOpenHashMap.java:769) ~[fastutil-8.5.12.jar%23111!/:?]
	at TRANSFORMER/ultraterraforged@1.0.5+1.21.1/com.pandaismyname1.ultraterraforged.concurrent.cache.map.StampedBoundLongMap.computeIfAbsent(StampedBoundLongMap.java:125) ~[ultraterraforged-1.0.5+1.21.1-neoforge.jar%23179!/:?]
	at TRANSFORMER/ultraterraforged@1.0.5+1.21.1/com.pandaismyname1.ultraterraforged.concurrent.cache.Cache.computeIfAbsent(Cache.java:61) ~[ultraterraforged-1.0.5+1.21.1-neoforge.jar%23179!/:?]
	at TRANSFORMER/ultraterraforged@1.0.5+1.21.1/com.pandaismyname1.ultraterraforged.world.worldgen.tile.TileCache.computeEntry(TileCache.java:88) ~[ultraterraforged-1.0.5+1.21.1-neoforge.jar%23179!/:?]
	at TRANSFORMER/ultraterraforged@1.0.5+1.21.1/com.pandaismyname1.ultraterraforged.world.worldgen.tile.TileCache.provide(TileCache.java:53) ~[ultraterraforged-1.0.5+1.21.1-neoforge.jar%23179!/:?]
	at TRANSFORMER/ultraterraforged@1.0.5+1.21.1/com.pandaismyname1.ultraterraforged.world.worldgen.heightmap.WorldLookup.computeAccurate(WorldLookup.java:106) ~[ultraterraforged-1.0.5+1.21.1-neoforge.jar%23179!/:?]
	at TRANSFORMER/ultraterraforged@1.0.5+1.21.1/com.pandaismyname1.ultraterraforged.world.worldgen.heightmap.WorldLookup.apply(WorldLookup.java:94) ~[ultraterraforged-1.0.5+1.21.1-neoforge.jar%23179!/:?]
```

## Linhas observadas

Total: 203

```
[01Jan2027 21:07:04.380] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:07:04.394] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "FarmersDelight-1.21.1-1.3.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:07:04.405] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "firstaid-1.3.8+neoforge1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:07:04.418] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "particlerain-4.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:07:04.422] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "SereneSeasons-neoforge-1.21.1-10.1.0.9.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:07:04.433] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "sound-physics-remastered-neoforge-1.21.1-1.5.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:07:04.439] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "Spoiled-neoforge-1.21.1-6.3.0.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 21:07:04.441] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "StreamsReflowing-1.21.1-neoforge-2.17.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
```

## Comandos no servidor

```
> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (12.358 ms/tick)
The End: 20.000 TPS (1.192 ms/tick)
The Nether: 20.000 TPS (0.101 ms/tick)
Overall: 20.000 TPS (15.040 ms/tick)

```
