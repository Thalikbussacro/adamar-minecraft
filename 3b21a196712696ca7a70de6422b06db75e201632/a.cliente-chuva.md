# Cliente de teste

- Pack a
- Resultado: FALHA (failure)
- Arquivos .jar na pasta mods: 51. Mods de cliente esperados no teste: 50
- Fora deste teste, por prenderem o jogo numa tela: firstaid-1.3.8+neoforge1.21.1.jar 
- Fotos de tela: 325 fotos, 117 diferentes, 10 no relatório. Ficam em telas/, ao lado deste relatório
- Erros no log, fora o ruído conhecido: 4
- Avisos no log: 176

## Primeiros erros

```
369:[01Jan2027 20:44:47.080] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
506:[01Jan2027 20:44:52.021] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=9'
507:[01Jan2027 20:44:52.021] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=5'
508:[01Jan2027 20:44:52.021] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=6'
509:[01Jan2027 20:44:52.021] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=7'
510:[01Jan2027 20:44:52.021] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=8'
511:[01Jan2027 20:44:52.021] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=1'
512:[01Jan2027 20:44:52.021] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=2'
513:[01Jan2027 20:44:52.021] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=3'
514:[01Jan2027 20:44:52.021] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=4'
515:[01Jan2027 20:44:52.021] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=15'
516:[01Jan2027 20:44:52.021] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=14'
517:[01Jan2027 20:44:52.021] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=0'
518:[01Jan2027 20:44:52.021] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=11'
519:[01Jan2027 20:44:52.021] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=10'
520:[01Jan2027 20:44:52.025] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=13'
521:[01Jan2027 20:44:52.025] [Worker-ResourceReload-2/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=12'
1264:java.io.FileNotFoundException: /home/runner/work/adamar-minecraft/adamar-minecraft/run/config/darkness-biomes.json (No such file or directory)
1512:[01Jan2027 20:56:04.179] [Server thread/ERROR] [net.minecraft.gametest.framework.LogTestReporter/]: floatingleavesstayonthewaterandsettle failed at 4512, 95, 3102! a leaf left the water (state 0)
1513:[01Jan2027 20:56:04.188] [Server thread/ERROR] [me.earth.mc_runtime_test.McGameTestRunner/]: Test failed: floatingleavesstayonthewaterandsettle
1514:[01Jan2027 20:56:04.188] [Server thread/ERROR] [me.earth.mc_runtime_test.McGameTestRunner/]: floatingleavesstayonthewaterandsettle
1515:net.minecraft.gametest.framework.GameTestAssertException: a leaf left the water (state 0)
```

## Contexto do primeiro erro

```
[01Jan2027 20:44:47.080] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
[01Jan2027 20:44:47.498] [modloading-sync-worker/INFO] [Cold Sweat/]: Gathering Cold Sweat registries
[01Jan2027 20:44:47.499] [modloading-sync-worker/INFO] [Cold Sweat/]: The event bus was started early to gather Cold Sweat registries; it will now be stopped again until the correct loading phase.
[01Jan2027 20:44:47.531] [modloading-sync-worker/WARN] [mixin/]: @Inject(@At("INVOKE")) Shift.BY=2 on cold_sweat.mixin.json:MixinRegistration from mod cold_sweat::handler$cpj000$cold_sweat$loadRegistryContents exceeds the maximum allowed va
[01Jan2027 20:44:48.207] [modloading-sync-worker/WARN] [net.neoforged.fml.config.ConfigTracker/CONFIG]: Configuration file /home/runner/work/adamar-minecraft/adamar-minecraft/run/config/particular-common.toml is not correct. Correcting
[01Jan2027 20:44:48.400] [Render thread/INFO] [net.minecraft.client.Options/]: Removed resource pack file/FreshAnimations_v1.11.3_1.20+.zip from incompatibility list because it's now compatible
[01Jan2027 20:44:48.549] [Render thread/INFO] [Sodium/]: Block minecraft:birch_leaves had its color provider replaced with sereneseasons.init.ModClient$$Lambda/0x00007f762534b720@6a495d88 and will not use per-vertex coloring
[01Jan2027 20:44:48.885] [Render thread/INFO] [Iris/]: Hardware information:
[01Jan2027 20:44:48.886] [Render thread/INFO] [Iris/]: CPU: 4x AMD EPYC 7763 64-Core Processor
[01Jan2027 20:44:48.886] [Render thread/INFO] [Iris/]: GPU: llvmpipe (LLVM 22.1.2, 256 bits) (Supports OpenGL 4.6 (Core Profile) Mesa 26.2.4-1ubuntu1~26.04.1)
[01Jan2027 20:44:48.886] [Render thread/INFO] [Iris/]: OS: Linux (7.0.0-1024-azure)
[01Jan2027 20:44:49.098] [Render thread/INFO] [net.neoforged.neoforge.gametest.GameTestHooks/]: Enabled Gametest Namespaces: []
[01Jan2027 20:44:49.706] [Render thread/WARN] [ModernFix/]: Failed to initialize Linux Narrator. Make sure you have libflite installed!
[01Jan2027 20:44:49.724] [Render thread/INFO] [net.minecraft.server.packs.resources.ReloadableResourceManager/]: Reloading ResourceManager: vanilla, mod_resources, mod/sodium, mod/firelight, mod/fabric_renderer_api_v1, mod/mc_runtime_test, 
[01Jan2027 20:44:49.940] [Worker-ResourceReload-1/INFO] [net.minecraft.client.gui.font.providers.UnihexProvider/]: Found unifont_all_no_pua-15.1.05.hex, loading
[01Jan2027 20:44:49.968] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for overlay to disappear...
[01Jan2027 20:44:49.974] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.GenericMessageScreen@54a332e4
```

## Fim do log

```
[01Jan2027 20:56:03.479] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for GameTest: [+_                                                              ]
[01Jan2027 20:56:03.518] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for GameTest: [+++_                                                            ]
[01Jan2027 20:56:03.552] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for GameTest: [++++++  +_                                                      ]
[01Jan2027 20:56:03.587] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for GameTest: [++++++  ++_                                                     ]
[01Jan2027 20:56:03.621] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for GameTest: [++++++  ++++_                                                   ]
[01Jan2027 20:56:03.667] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for GameTest: [++++++  ++++++  ++_                                             ]
[01Jan2027 20:56:03.691] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for GameTest: [++++++  ++++++  ++_                                             ]
[01Jan2027 20:56:03.843] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for GameTest: [++++++  ++++++  ++_                                             ]
[01Jan2027 20:56:04.179] [Server thread/ERROR] [net.minecraft.gametest.framework.LogTestReporter/]: floatingleavesstayonthewaterandsettle failed at 4512, 95, 3102! a leaf left the water (state 0)
[01Jan2027 20:56:04.188] [Server thread/ERROR] [me.earth.mc_runtime_test.McGameTestRunner/]: Test failed: floatingleavesstayonthewaterandsettle
[01Jan2027 20:56:04.188] [Server thread/ERROR] [me.earth.mc_runtime_test.McGameTestRunner/]: floatingleavesstayonthewaterandsettle
net.minecraft.gametest.framework.GameTestAssertException: a leaf left the water (state 0)
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.gametest.framework.GameTestHelper.assertTrue(GameTestHelper.java:909) ~[client-1.21.1-20240808.144430-srg.jar%23229!/:?]
	at TRANSFORMER/rustling_leaves@2.9.4/com.pockyl.rustling_leaves.gametest.ModGameTests.floatingLeavesStayOnTheWaterAndSettle(ModGameTests.java:472) ~[rustling_leaves-neoforge-1.21.1-2.9.4.jar%23265!/:2.9.4]
	at java.base/jdk.internal.reflect.DirectMethodHandleAccessor.invoke(DirectMethodHandleAccessor.java:103) ~[?:?]
	at java.base/java.lang.reflect.Method.invoke(Method.java:580) ~[?:?]
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.gametest.framework.GameTestRegistry.lambda$turnMethodIntoConsumer$5(GameTestRegistry.java:157) ~[client-1.21.1-20240808.144430-srg.jar%23229!/:?]
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.gametest.framework.TestFunction.run(TestFunction.java:22) ~[client-1.21.1-20240808.144430-srg.jar%23229!/:?]
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.gametest.framework.GameTestInfo.startTest(GameTestInfo.java:162) ~[client-1.21.1-20240808.144430-srg.jar%23229!/:?]
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.gametest.framework.GameTestInfo.tickInternal(GameTestInfo.java:124) ~[client-1.21.1-20240808.144430-srg.jar%23229!/:?]
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.gametest.framework.GameTestInfo.tick(GameTestInfo.java:107) ~[client-1.21.1-20240808.144430-srg.jar%23229!/:?]
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.gametest.framework.GameTestTicker.lambda$tick$0(GameTestTicker.java:42) ~[client-1.21.1-20240808.144430-srg.jar%23229!/:?]
	at java.base/java.util.concurrent.CopyOnWriteArrayList.forEach(CopyOnWriteArrayList.java:891) ~[?:?]
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.gametest.framework.GameTestTicker.tick(GameTestTicker.java:42) ~[client-1.21.1-20240808.144430-srg.jar%23229!/:?]
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.server.MinecraftServer.tickChildren(MinecraftServer.java:1055) ~[client-1.21.1-20240808.144430-srg.jar%23229!/:?]
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.server.MinecraftServer.tickServer(MinecraftServer.java:917) ~[client-1.21.1-20240808.144430-srg.jar%23229!/:?]
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.client.server.IntegratedServer.tickServer(IntegratedServer.java:110) ~[client-1.21.1-20240808.144430-srg.jar%23229!/:?]
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.server.MinecraftServer.runServer(MinecraftServer.java:707) ~[client-1.21.1-20240808.144430-srg.jar%23229!/:?]
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.server.MinecraftServer.lambda$spin$2(MinecraftServer.java:267) ~[client-1.21.1-20240808.144430-srg.jar%23229!/:?]
	at java.base/java.lang.Thread.run(Thread.java:1583) [?:?]
```

## Fim da instalação do pack

```
  entity_texture_features-7.2.11-1.21-neoforge.jar
  ferritecore-7.0.3-neoforge.jar
  firelight-neoforge-1.0.4+mc1.21-1.21.1.jar
  firstaid-1.3.8+neoforge1.21.1.jar
  firstperson-neoforge-2.8.0-mc1.21.1.jar
  footsteps-trail 1.5.6 1.21.1-neoforge.jar
  iris-neoforge-1.8.14-beta.1+mc1.21.1.jar
  lithium-neoforge-0.15.4+mc1.21.1.jar
  modernfix-neoforge-5.29.2+mc1.21.1.jar
  munch-neoforge-1.0.6+mc1.21-1.21.1.jar
  notenoughanimations-neoforge-1.12.8-mc1.21.1.jar
  particlerain-4.0.5+1.21.1-neoforge.jar
  particular-1.21.1-NeoForge-1.6.3.jar
  rustling_leaves-neoforge-1.21.1-2.9.4.jar
  sit-1.21.1-1.4.jar
  skinlayers3d-neoforge-1.12.0-mc1.21.1.jar
  snowundertrees-1.21.1-1.7.jar
  sodium-neoforge-0.8.15+mc1.21.1.jar
  sodium_dynamic_lights-2.0.2+1.21.1-neoforge.jar
  sodium_options_api-2.2.1+1.21.1-neoforge.jar
  sound-physics-remastered-neoforge-1.21.1-1.5.5.jar
  spark-1.10.124-neoforge.jar
  survivalistessentials-1.21.1-neoforge-6.3.1.5-NEOFORGE.jar
  swinginglanterns-neoforge-1.21.1-2.3.0.jar
  txnilib-2.1.0+1.21.1-neoforge.jar
  ultraterraforged-1.0.5+1.21.1-neoforge.jar
  wakes-1.21.1-NeoForge-1.4.2.jar
  weatherglass-0.6.3-1.21.1-neoforge.jar
  yet_another_config_lib_v3-3.8.2+1.21.1-neoforge.jar
  yosbr-neo-0.1.2.1.jar
```

## Linhas observadas

Total: 280

```
[20:44:31] [main/INFO]: Found mod file "AmbientSounds_NEOFORGE_v6.4.1_mc1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[20:44:31] [main/INFO]: Found mod file "CameraOverhaul-v2.1.2-neoforge+mc[1.21-1.21.1].jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[20:44:31] [main/INFO]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[20:44:31] [main/INFO]: Found mod file "cosycritters-0.3.3+1.21.1-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[20:44:31] [main/INFO]: Found mod file "entity_model_features-3.3.17-1.21-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[20:44:31] [main/INFO]: Found mod file "FarmersDelight-1.21.1-1.3.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[20:44:32] [main/INFO]: Found mod file "firelight-neoforge-1.0.4+mc1.21-1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[20:44:32] [main/INFO]: Found mod file "firstperson-neoforge-2.8.0-mc1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
```
