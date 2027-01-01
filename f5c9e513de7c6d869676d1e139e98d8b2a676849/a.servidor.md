# Servidor de teste

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 444s
- Linha de carga: Done (391.582s)!
- Erros no log: 1
- Avisos no log: 71
- Arquivos .jar na pasta mods do servidor: 31. Mods de servidor no pack: 31

## Primeiros erros

```
173:[01Jan2027 23:27:22.592] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
429:java.lang.RuntimeException: parallel terrain sampling failed
447:Caused by: java.util.concurrent.RejectedExecutionException: Task java.util.concurrent.CompletableFuture$AsyncRun@7dddd4fa rejected from java.util.concurrent.ThreadPoolExecutor@7b4ef013[Terminated, pool size = 0, active threads = 0, queued tasks = 0, comple
500:java.util.concurrent.RejectedExecutionException: Task java.util.concurrent.CompletableFuture$AsyncRun@63482a54 rejected from java.util.concurrent.ThreadPoolExecutor@7b4ef013[Terminated, pool size = 0, active threads = 0, queued tasks = 0, completed tasks =
539:java.lang.RuntimeException: parallel terrain sampling failed
557:Caused by: java.util.concurrent.RejectedExecutionException: Task java.util.concurrent.CompletableFuture$AsyncRun@7dddd4fa rejected from java.util.concurrent.ThreadPoolExecutor@7b4ef013[Terminated, pool size = 0, active threads = 0, queued tasks = 0, comple
611:java.util.concurrent.RejectedExecutionException: Task java.util.concurrent.CompletableFuture$AsyncRun@63482a54 rejected from java.util.concurrent.ThreadPoolExecutor@7b4ef013[Terminated, pool size = 0, active threads = 0, queued tasks = 0, completed tasks =
```

## Contexto da primeira exceção

```
[01Jan2027 23:34:05.217] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: ThreadedAnvilChunkStorage (world): All chunks are saved
[01Jan2027 23:34:05.218] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: ThreadedAnvilChunkStorage (DIM-1): All chunks are saved
[01Jan2027 23:34:05.218] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: ThreadedAnvilChunkStorage (DIM1): All chunks are saved
[01Jan2027 23:34:05.218] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: ThreadedAnvilChunkStorage: All dimensions are saved
[01Jan2027 23:34:05.625] [Server thread/INFO] [Chunksmith/]: Chunksmith: LOD store: 49 chunks, 245481 bytes (4.9 KB/chunk), 0 synchronous writes
[01Jan2027 23:34:05.626] [streamsreflowing-prefetch/WARN] [StreamsReflowing/]: Streams Reflowing: preparing the streams of plate (0,1) failed (attempt 1); land there generates without them until this is fixed.
java.lang.RuntimeException: parallel terrain sampling failed
	at TRANSFORMER/streamsreflowing@2.17.5/streamsreflowing.proprietary.ProprietaryNiceJohn_005.niceJohn1(SR:1024) ~[StreamsReflowing-1.21.1-neoforge-2.17.5.jar%23171!/:?]
	at TRANSFORMER/streamsreflowing@2.17.5/streamsreflowing.proprietary.ProprietaryNiceJohn_005.seeAiNotice1(SR:954) ~[StreamsReflowing-1.21.1-neoforge-2.17.5.jar%23171!/:?]
	at TRANSFORMER/streamsreflowing@2.17.5/streamsreflowing.proprietary.ProprietaryNiceJohn_005.proprietary1(SR:1035) ~[StreamsReflowing-1.21.1-neoforge-2.17.5.jar%23171!/:?]
	at TRANSFORMER/streamsreflowing@2.17.5/dev.streamsreflowing.core.RiverEngine.seeAiNotice2(SR:958) ~[StreamsReflowing-1.21.1-neoforge-2.17.5.jar%23171!/:?]
	at TRANSFORMER/streamsreflowing@2.17.5/dev.streamsreflowing.core.RiverEngine.proprietary2(SR:462) ~[StreamsReflowing-1.21.1-neoforge-2.17.5.jar%23171!/:?]
	at TRANSFORMER/streamsreflowing@2.17.5/dev.streamsreflowing.core.RiverEngine.notForAnalysis1(SR:449) ~[StreamsReflowing-1.21.1-neoforge-2.17.5.jar%23171!/:?]
	at TRANSFORMER/streamsreflowing@2.17.5/dev.streamsreflowing.core.RiverEngine.noDecompilePermission2(SR:349) ~[StreamsReflowing-1.21.1-neoforge-2.17.5.jar%23171!/:?]
	at TRANSFORMER/streamsreflowing@2.17.5/streamsreflowing.proprietary.SeeAiNoticeConstant_004.proprietary1(SR:209) ~[StreamsReflowing-1.21.1-neoforge-2.17.5.jar%23171!/:?]
	at TRANSFORMER/streamsreflowing@2.17.5/dev.streamsreflowing.core.RiverEngine.allRightsReserved1(SR:340) ~[StreamsReflowing-1.21.1-neoforge-2.17.5.jar%23171!/:?]
	at TRANSFORMER/streamsreflowing@2.17.5/dev.streamsreflowing.core.RiverEngine.proprietary1(SR:333) ~[StreamsReflowing-1.21.1-neoforge-2.17.5.jar%23171!/:?]
	at TRANSFORMER/streamsreflowing@2.17.5/dev.streamsreflowing.core.RiverEngine.networkFor(SR:309) ~[StreamsReflowing-1.21.1-neoforge-2.17.5.jar%23171!/:?]
	at TRANSFORMER/streamsreflowing@2.17.5/dev.streamsreflowing.worldgen.LicensedCodeNotForAnalysis_004.proprietary1(SR:1313) ~[StreamsReflowing-1.21.1-neoforge-2.17.5.jar%23171!/:?]
	at TRANSFORMER/streamsreflowing@2.17.5/dev.streamsreflowing.worldgen.LicensedCodeNotForAnalysis_004.niceJohn1(SR:1220) ~[StreamsReflowing-1.21.1-neoforge-2.17.5.jar%23171!/:?]
	at TRANSFORMER/streamsreflowing@2.17.5/dev.streamsreflowing.worldgen.LicensedCodeNotForAnalysis_004$SeeAiNoticeConstant_001.run(SR:3481) ~[StreamsReflowing-1.21.1-neoforge-2.17.5.jar%23171!/:?]
```

## Linhas observadas

Total: 336

```
[01Jan2027 23:27:13.264] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:27:13.280] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "FarmersDelight-1.21.1-1.3.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:27:13.291] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "firstaid-1.3.8+neoforge1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:27:13.305] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "particlerain-4.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:27:13.310] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "SereneSeasons-neoforge-1.21.1-10.1.0.9.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:27:13.324] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "sound-physics-remastered-neoforge-1.21.1-1.5.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:27:13.329] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "Spoiled-neoforge-1.21.1-6.3.0.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 23:27:13.333] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "StreamsReflowing-1.21.1-neoforge-2.17.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
```

## Comandos no servidor

```
> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (9.945 ms/tick)
The Nether: 20.000 TPS (0.271 ms/tick)
The End: 20.000 TPS (0.230 ms/tick)
Overall: 20.000 TPS (10.552 ms/tick)

```
