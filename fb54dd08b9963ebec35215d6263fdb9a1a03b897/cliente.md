# Cliente de teste

- Resultado: OK
- Arquivos .jar na pasta mods: 7
- Erros no log: 3
- Avisos no log: 27

## Primeiros erros

```
102:[01Jan2027 11:37:57.525] [Download-2/ERROR] [net.minecraft.client.Minecraft/]: Failed to fetch user properties
103:com.mojang.authlib.exceptions.InvalidCredentialsException: Status: 401
104:	at MC-BOOTSTRAP/authlib@6.0.54/com.mojang.authlib.exceptions.MinecraftClientHttpException.toAuthenticationException(MinecraftClientHttpException.java:59) ~[authlib-6.0.54.jar%2397!/:?]
111:Caused by: com.mojang.authlib.exceptions.MinecraftClientHttpException: Status: 401
250:[01Jan2027 11:38:00.666] [Render thread/ERROR] [net.minecraft.client.sounds.SoundEngine/SOUNDS]: Error starting SoundSystem. Turning off sounds & music
251:java.lang.IllegalStateException: Failed to open OpenAL device
325:[01Jan2027 11:38:01.239] [IO-Worker-1/INFO] [com.mojang.realmsclient.client.RealmsClient/]: Could not authorize you against Realms server: javax.ws.rs.BadRequestException: Invalid session
326:[01Jan2027 11:38:01.240] [IO-Worker-1/ERROR] [com.mojang.realmsclient.RealmsAvailability/]: Couldn't connect to realms
327:com.mojang.realmsclient.exception.RealmsServiceException: Realms authentication error with message 'javax.ws.rs.BadRequestException: Invalid session'
```

## Fim do log

```
[01Jan2027 11:38:25.941] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.generation.queues.WorldGenerationQueue/]: Finished closing WorldGenerationQueue
[01Jan2027 11:38:25.941] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DHLevel for [Wrapped{ServerLevel[New World]@minecraft:the_nether}].
[01Jan2027 11:38:25.941] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DhClientServerLevel for Wrapped{ServerLevel[New World]@minecraft:the_nether}
[01Jan2027 11:38:25.941] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DHLevel for [Wrapped{ServerLevel[New World]@minecraft:overworld}].
[01Jan2027 11:38:25.941] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DhClientServerLevel for Wrapped{ServerLevel[New World]@minecraft:overworld}
[01Jan2027 11:38:25.946] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DHLevel for [Wrapped{ServerLevel[New World]@minecraft:the_end}].
[01Jan2027 11:38:25.947] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DHLevel for [Wrapped{ServerLevel[New World]@minecraft:overworld}].
[01Jan2027 11:38:25.947] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DhClientServerLevel for Wrapped{ServerLevel[New World]@minecraft:overworld}
[01Jan2027 11:38:25.948] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DhClientServerLevel for Wrapped{ServerLevel[New World]@minecraft:the_end}
[01Jan2027 11:38:25.948] [Server thread/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.world.AbstractDhWorld/]: Closed DhWorld of type [CLIENT_SERVER].
[01Jan2027 11:38:25.949] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DHLevel for [Wrapped{ServerLevel[New World]@minecraft:the_end}].
[01Jan2027 11:38:25.949] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DHLevel for [Wrapped{ServerLevel[New World]@minecraft:the_nether}].
[01Jan2027 11:38:25.950] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DhClientServerLevel for Wrapped{ServerLevel[New World]@minecraft:the_end}
[01Jan2027 11:38:25.950] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DhClientServerLevel for Wrapped{ServerLevel[New World]@minecraft:the_nether}
[01Jan2027 11:38:25.953] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DHLevel for [Wrapped{ServerLevel[New World]@minecraft:overworld}].
[01Jan2027 11:38:25.953] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DhClientServerLevel for Wrapped{ServerLevel[New World]@minecraft:overworld}
[01Jan2027 11:38:25.954] [Server thread/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.world.AbstractDhWorld/]: Closed DhWorld of type [CLIENT_SERVER].
[01Jan2027 11:38:25.954] [Server thread/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.world.AbstractDhWorld/]: Closed DhWorld of type [CLIENT_SERVER].
[01Jan2027 11:38:25.956] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DHLevel for [Wrapped{ServerLevel[New World]@minecraft:overworld}].
[01Jan2027 11:38:25.956] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DhClientServerLevel for Wrapped{ServerLevel[New World]@minecraft:overworld}
[01Jan2027 11:38:25.957] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DHLevel for [Wrapped{ServerLevel[New World]@minecraft:the_end}].
[01Jan2027 11:38:25.957] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DhClientServerLevel for Wrapped{ServerLevel[New World]@minecraft:the_end}
[01Jan2027 11:38:25.957] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DHLevel for [Wrapped{ServerLevel[New World]@minecraft:the_nether}].
[01Jan2027 11:38:25.957] [level shutdown/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.level.AbstractDhServerLevel/]: Closed DhClientServerLevel for Wrapped{ServerLevel[New World]@minecraft:the_nether}
[01Jan2027 11:38:25.957] [Server thread/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.world.AbstractDhWorld/]: Closed DhWorld of type [CLIENT_SERVER].
[01Jan2027 11:38:25.957] [Server thread/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.util.threading.PriorityTaskPicker/]: Shutting down PriorityTaskPicker thread pool...
[01Jan2027 11:38:30.959] [Server thread/INFO] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.sql.repo.AbstractDhRepo/]: Closing all [3] databases...
[01Jan2027 11:38:31.172] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: Stopping server
[01Jan2027 11:38:31.173] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: Saving players
[01Jan2027 11:38:31.185] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: Saving worlds
[01Jan2027 11:38:31.718] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: Saving chunks for level 'ServerLevel[New World]'/minecraft:overworld
[01Jan2027 11:38:31.892] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: Saving chunks for level 'ServerLevel[New World]'/minecraft:the_nether
[01Jan2027 11:38:31.894] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: Saving chunks for level 'ServerLevel[New World]'/minecraft:the_end
[01Jan2027 11:38:31.901] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: ThreadedAnvilChunkStorage (New World): All chunks are saved
[01Jan2027 11:38:31.901] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: ThreadedAnvilChunkStorage (DIM-1): All chunks are saved
[01Jan2027 11:38:31.901] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: ThreadedAnvilChunkStorage (DIM1): All chunks are saved
[01Jan2027 11:38:31.901] [Server thread/INFO] [net.minecraft.server.MinecraftServer/]: ThreadedAnvilChunkStorage: All dimensions are saved
[01Jan2027 11:38:31.949] [Render thread/INFO] [ChunkBuilder/]: Stopping worker threads
[01Jan2027 11:38:31.966] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Waiting for player to load... screen: net.minecraft.client.gui.screens.ProgressScreen@39122753
[01Jan2027 11:38:31.998] [Render thread/INFO] [net.minecraft.client.Minecraft/]: Stopping!
```
