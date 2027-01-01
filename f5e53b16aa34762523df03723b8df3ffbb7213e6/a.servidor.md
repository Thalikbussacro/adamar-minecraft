# Servidor de teste

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 81s
- Linha de carga: Done (42.025s)!
- Erros no log: 1
- Avisos no log: 50
- Arquivos .jar na pasta mods do servidor: 14. Mods de servidor no pack: 14

## Primeiros erros

```
118:[01Jan2027 17:02:52.471] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
```

## Linhas observadas

Total: 85

```
[01Jan2027 17:02:45.663] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ColdSweat-2.5-b01a.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 17:02:45.679] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "firstaid-1.3.8+neoforge1.21.1.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 17:02:45.695] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "survivalistessentials-1.21.1-neoforge-6.3.1.5-NEOFORGE.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifes
[01Jan2027 17:02:45.698] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ThirstWasTaken-1.21.1-2.1.5.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 17:02:45.700] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
[01Jan2027 17:02:45.818] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "handbook-1.21.1-neoforge-1.2.3.jar" [parent: survivalistessentials-1.21.1-neoforge-6.3.1.5-NEOFORGE.jar, locator: jarinjar, re
[01Jan2027 17:02:45.818] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "sable-companion-common-1.21.1-1.4.2.jar" [parent: ColdSweat-2.5-b01a.jar, locator: jarinjar, reader: mod manifest]
[01Jan2027 17:02:45.819] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "whitenoise-1.21.1-neoforge-2.2.1.jar" [parent: survivalistessentials-1.21.1-neoforge-6.3.1.5-NEOFORGE.jar, locator: jarinjar, 
```

## Comandos no servidor

```
> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (6.642 ms/tick)
The End: 20.000 TPS (0.038 ms/tick)
The Nether: 20.000 TPS (0.014 ms/tick)
Overall: 20.000 TPS (7.033 ms/tick)

```
