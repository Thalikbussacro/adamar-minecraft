# Cliente de teste

- Pack base
- Resultado: OK
- Arquivos .jar na pasta mods: 12. Mods de cliente no pack: 11
- Erros no log, fora o ruído conhecido: 1
- Avisos no log: 30

## Primeiros erros

```
663:[01Jan2027 15:01:14.193] [DH-ClientTickTimer/ERROR] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree/]: Quad Tree tick exception for level: [minecraft:overworld], error: [LodQuadTree shouldn't be updating renderS
664:java.lang.IllegalStateException: LodQuadTree shouldn't be updating renderSections below the expected detail level: [9].
```

## Contexto do primeiro erro

```
[01Jan2027 15:01:14.193] [DH-ClientTickTimer/ERROR] [DistantHorizons-DistantHorizons-com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree/]: Quad Tree tick exception for level: [minecraft:overworld], error: [LodQuadTree shouldn't be 
java.lang.IllegalStateException: LodQuadTree shouldn't be updating renderSections below the expected detail level: [9].
	at TRANSFORMER/distanthorizons@3.5.0/com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree.recursivelyUpdateRenderSectionNode(LodQuadTree.java:665) ~[DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar%23199!/:?]
	at TRANSFORMER/distanthorizons@3.5.0/com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree.onDetailLevelTooLow(LodQuadTree.java:686) ~[DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar%23199!/:?]
	at TRANSFORMER/distanthorizons@3.5.0/com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree.recursivelyUpdateRenderSectionNode(LodQuadTree.java:644) ~[DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar%23199!/:?]
	at TRANSFORMER/distanthorizons@3.5.0/com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree.onDetailLevelTooLow(LodQuadTree.java:686) ~[DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar%23199!/:?]
	at TRANSFORMER/distanthorizons@3.5.0/com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree.recursivelyUpdateRenderSectionNode(LodQuadTree.java:644) ~[DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar%23199!/:?]
	at TRANSFORMER/distanthorizons@3.5.0/com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree.onDetailLevelTooLow(LodQuadTree.java:686) ~[DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar%23199!/:?]
	at TRANSFORMER/distanthorizons@3.5.0/com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree.recursivelyUpdateRenderSectionNode(LodQuadTree.java:644) ~[DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar%23199!/:?]
	at TRANSFORMER/distanthorizons@3.5.0/com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree.onDetailLevelTooLow(LodQuadTree.java:686) ~[DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar%23199!/:?]
	at TRANSFORMER/distanthorizons@3.5.0/com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree.recursivelyUpdateRenderSectionNode(LodQuadTree.java:644) ~[DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar%23199!/:?]
	at TRANSFORMER/distanthorizons@3.5.0/com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree.onDetailLevelTooLow(LodQuadTree.java:686) ~[DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar%23199!/:?]
	at TRANSFORMER/distanthorizons@3.5.0/com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree.recursivelyUpdateRenderSectionNode(LodQuadTree.java:644) ~[DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar%23199!/:?]
	at TRANSFORMER/distanthorizons@3.5.0/com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree.onDetailLevelTooLow(LodQuadTree.java:686) ~[DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar%23199!/:?]
	at TRANSFORMER/distanthorizons@3.5.0/com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree.recursivelyUpdateRenderSectionNode(LodQuadTree.java:644) ~[DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar%23199!/:?]
	at TRANSFORMER/distanthorizons@3.5.0/com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree.onDetailLevelTooLow(LodQuadTree.java:686) ~[DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar%23199!/:?]
	at TRANSFORMER/distanthorizons@3.5.0/com.seibel.distanthorizons.core.render.QuadTree.LodQuadTree.recursivelyUpdateRenderSectionNode(LodQuadTree.java:644) ~[DistantHorizons-3.5.0-1.21.1-fabric-neoforge.jar%23199!/:?]
```

