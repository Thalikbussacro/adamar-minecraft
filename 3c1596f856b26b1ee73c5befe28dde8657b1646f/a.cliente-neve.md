# Cliente de teste

- Pack a
- Resultado: OK
- Arquivos .jar na pasta mods: 48. Mods de cliente esperados no teste: 47
- Fora deste teste, por prenderem o jogo numa tela: firstaid-1.3.8+neoforge1.21.1.jar 
- Fotos de tela: 57 fotos, 17 diferentes, 10 no relatório. Ficam em telas/, ao lado deste relatório
- Erros no log, fora o ruído conhecido: 3
- Avisos no log: 149

## Primeiros erros

```
304:[01Jan2027 19:53:50.901] [Render thread/ERROR] [net.minecraft.client.Options/]: Failed to load options
305:java.lang.NumberFormatException: For input string: "key.keyboard.e"
306:	at java.base/java.lang.NumberFormatException.forInputString(NumberFormatException.java:67) ~[?:?]
401:[01Jan2027 19:53:52.450] [modloading-worker-0/ERROR] [Cold Sweat/]: Cold Sweat requires thirst 1.21.1-3.0.0 or higher for compat to be enabled! (found 1.21.1-2.1.5)
547:[01Jan2027 19:53:56.993] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=9'
548:[01Jan2027 19:53:56.999] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=5'
549:[01Jan2027 19:53:56.999] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=6'
550:[01Jan2027 19:53:56.999] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=7'
551:[01Jan2027 19:53:56.999] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=8'
552:[01Jan2027 19:53:56.999] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=1'
553:[01Jan2027 19:53:56.999] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=2'
554:[01Jan2027 19:53:56.999] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=3'
555:[01Jan2027 19:53:56.999] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=4'
556:[01Jan2027 19:53:56.999] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=15'
557:[01Jan2027 19:53:56.999] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=14'
558:[01Jan2027 19:53:56.999] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=0'
559:[01Jan2027 19:53:56.999] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=11'
560:[01Jan2027 19:53:57.000] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=10'
561:[01Jan2027 19:53:57.000] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=13'
562:[01Jan2027 19:53:57.000] [Worker-ResourceReload-1/WARN] [net.minecraft.client.resources.model.BlockStateModelLoader/]: Exception loading blockstate definition: 'cold_sweat:blockstates/slush.json' missing model for variant: 'cold_sweat:slush#level=12'
623:[01Jan2027 19:53:58.181] [Render thread/ERROR] [net.minecraft.client.Options/]: Failed to load options
624:java.lang.NumberFormatException: For input string: "key.keyboard.e"
625:	at java.base/java.lang.NumberFormatException.forInputString(NumberFormatException.java:67) ~[?:?]
1096:java.io.FileNotFoundException: /home/runner/work/adamar-minecraft/adamar-minecraft/run/config/darkness-biomes.json (No such file or directory)
```

## Contexto do primeiro erro

```
[01Jan2027 19:53:50.901] [Render thread/ERROR] [net.minecraft.client.Options/]: Failed to load options
java.lang.NumberFormatException: For input string: "key.keyboard.e"
	at java.base/java.lang.NumberFormatException.forInputString(NumberFormatException.java:67) ~[?:?]
	at java.base/java.lang.Integer.parseInt(Integer.java:662) ~[?:?]
	at java.base/java.lang.Integer.parseInt(Integer.java:778) ~[?:?]
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.util.datafix.fixes.OptionsKeyLwjgl3Fix.lambda$makeRule$1(OptionsKeyLwjgl3Fix.java:162) ~[client-1.21.1-20240808.144430-srg.jar%23226!/:?]
	at java.base/java.util.stream.ReferencePipeline$3$1.accept(ReferencePipeline.java:197) ~[?:?]
	at java.base/java.util.Spliterators$ArraySpliterator.forEachRemaining(Spliterators.java:1024) ~[?:?]
	at java.base/java.util.stream.AbstractPipeline.copyInto(AbstractPipeline.java:509) ~[?:?]
	at java.base/java.util.stream.AbstractPipeline.wrapAndCopyInto(AbstractPipeline.java:499) ~[?:?]
	at java.base/java.util.stream.ReduceOps$ReduceOp.evaluateSequential(ReduceOps.java:921) ~[?:?]
	at java.base/java.util.stream.AbstractPipeline.evaluate(AbstractPipeline.java:234) ~[?:?]
	at java.base/java.util.stream.ReferencePipeline.collect(ReferencePipeline.java:682) ~[?:?]
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.util.datafix.fixes.OptionsKeyLwjgl3Fix.lambda$makeRule$2(OptionsKeyLwjgl3Fix.java:183) ~[client-1.21.1-20240808.144430-srg.jar%23226!/:?]
	at MC-BOOTSTRAP/datafixerupper@8.0.16/com.mojang.serialization.DataResult$Success.map(DataResult.java:175) ~[datafixerupper-8.0.16.jar%23100!/:?]
	at TRANSFORMER/minecraft@1.21.1/net.minecraft.util.datafix.fixes.OptionsKeyLwjgl3Fix.lambda$makeRule$3(OptionsKeyLwjgl3Fix.java:160) ~[client-1.21.1-20240808.144430-srg.jar%23226!/:?]
	at MC-BOOTSTRAP/datafixerupper@8.0.16/com.mojang.datafixers.Typed.lambda$updateCap$9(Typed.java:164) ~[datafixerupper-8.0.16.jar%23100!/:?]
```


## Linhas observadas

Total: 181

```
[19:53:38] [main/INFO]: Found mod file "AmbientSounds_NEOFORGE_v6.4.1_mc1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:53:38] [main/INFO]: Found mod file "CameraOverhaul-v2.1.2-neoforge+mc[1.21-1.21.1].jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:53:38] [main/INFO]: Found mod file "ColdSweat-2.4.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:53:38] [main/INFO]: Found mod file "cosycritters-0.3.3+1.21.1-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:53:38] [main/INFO]: Found mod file "entity_model_features-3.3.17-1.21-neoforge.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:53:38] [main/INFO]: Found mod file "FarmersDelight-1.21.1-1.3.5.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:53:38] [main/INFO]: Found mod file "firelight-neoforge-1.0.4+mc1.21-1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
[19:53:38] [main/INFO]: Found mod file "firstperson-neoforge-2.8.0-mc1.21.1.jar" [locator: {mods folder locator at /home/runner/work/adamar-minecraft/adamar-minecraft/run/mods}, reader: mod manifest]
```
