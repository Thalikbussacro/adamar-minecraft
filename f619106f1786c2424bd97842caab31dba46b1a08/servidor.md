# Servidor de teste

- Resultado: OK
- Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até o fim: 50s
- Linha de carga: 42:50.700] [Server thread/INFO] [net.minecraft.server.dedicated.DedicatedServer/]: Done (9.803s)! For help, type "help"
- Erros no log: 14
- Avisos no log: 17

## Primeiros erros

```
181:[01Jan2027 11:42:50.808] [Server thread/ERROR] [Chunksmith/]: ******************************************************************************
182:[01Jan2027 11:42:50.808] [Server thread/ERROR] [Chunksmith/]: Distant Horizons is installed on this DEDICATED SERVER. REMOVE IT.
183:[01Jan2027 11:42:50.809] [Server thread/ERROR] [Chunksmith/]: An LOD renderer is a CLIENT mod. This server does not render anything.
184:[01Jan2027 11:42:50.809] [Server thread/ERROR] [Chunksmith/]: Chunksmith builds its own LOD data while it pregenerates and serves that to each
185:[01Jan2027 11:42:50.809] [Server thread/ERROR] [Chunksmith/]: player's client, which injects it into the renderer THEY have installed.
186:[01Jan2027 11:42:50.809] [Server thread/ERROR] [Chunksmith/]: Running one here costs threads, memory and disk generating a second copy of the
187:[01Jan2027 11:42:50.809] [Server thread/ERROR] [Chunksmith/]: terrain this server is already generating.
188:[01Jan2027 11:42:50.809] [Server thread/ERROR] [Chunksmith/]: It is also what fills the console with Distant Horizons' own "No DH level
189:[01Jan2027 11:42:50.809] [Server thread/ERROR] [Chunksmith/]: provided" warnings whenever /cslod dhpush is run at this console.
190:[01Jan2027 11:42:50.809] [Server thread/ERROR] [Chunksmith/]: Removing it is the recommended setup. Keep Distant Horizons here only if you
191:[01Jan2027 11:42:50.809] [Server thread/ERROR] [Chunksmith/]: deliberately serve players who do not have Chunksmith installed.
192:[01Jan2027 11:42:50.810] [Server thread/ERROR] [Chunksmith/]: Chunksmith itself is running normally; this is a server misconfiguration.
193:[01Jan2027 11:42:50.810] [Server thread/ERROR] [Chunksmith/]: Running it on purpose? /cs set serverRendererWarning false stops this message.
194:[01Jan2027 11:42:50.810] [Server thread/ERROR] [Chunksmith/]: ******************************************************************************
```


## Comandos no servidor

```
> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (10.685 ms/tick)
The Nether: 20.000 TPS (0.048 ms/tick)
The End: 20.000 TPS (0.035 ms/tick)
Overall: 20.000 TPS (10.805 ms/tick)

> neoforge mods
Mod List: 
• server-1.21.1-20240808.144430-srg.jar : minecraft (1.21.1) - 1 [locator: production server provider +net.neoforged:neoforge:21.1.269:server]
• lithium-neoforge-0.15.4+mc1.21.1.jar : lithium (0.15.4+mc1.21.1) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]
• spark-1.10.124-neoforge.jar : spark (1.10.124) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]
• ferritecore-7.0.3-neoforge.jar : ferritecore (7.0.3) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]
• neoforge-21.1.269-universal.jar : neoforge (21.1.269) - 1 [locator: PathBasedLocator[name=neoforge, paths=[libraries/net/neoforged/neoforge/21.1.269/neoforge-21.1.269-universal.jar]], reader: mod ma
• modernfix-neoforge-5.29.2+mc1.21.1.jar : modernfix (5.29.2+mc1.21.1) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]
• DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar : distanthorizons (3.5.0) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]
• chunksmith-5.2.2+1.21.1-neoforge.jar : chunksmith (5.2.2) - 1 [locator: {mods folder locator at /data/mods}, reader: mod manifest]

```
