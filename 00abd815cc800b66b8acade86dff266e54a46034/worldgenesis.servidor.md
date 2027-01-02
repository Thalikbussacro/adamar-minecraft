# Servidor de teste

- Resultado: OK
- Pack worldgenesis, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 413s
- Linha de carga: Done (355.440s)!
- Erros no log: 1
- Avisos no log: 63
- Arquivos .jar na pasta mods do servidor: 32. Mods de servidor no pack: 31

## Primeiros erros

```
175:[02Jan2027 13:56:24.150] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
```

## Linhas observadas

Total: 143

```
[02Jan2027 13:56:14.016] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 13:56:14.035] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "FarmersDelight-1.21.1-1.3.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 13:56:14.050] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "firstaid-1.3.8+neoforge1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 13:56:14.066] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "particlerain-4.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 13:56:14.072] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "SereneSeasons-neoforge-1.21.1-10.1.0.9.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 13:56:14.086] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "sound-physics-remastered-neoforge-1.21.1-1.5.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 13:56:14.091] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "Spoiled-neoforge-1.21.1-6.3.0.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[02Jan2027 13:56:14.094] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "StreamsReflowing-1.21.1-neoforge-2.17.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
```

## Comandos no servidor

```
> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (3.276 ms/tick)
The Nether: 20.000 TPS (0.081 ms/tick)
The End: 20.000 TPS (0.084 ms/tick)
Overall: 20.000 TPS (3.521 ms/tick)

```
