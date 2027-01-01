# Chuva de dia, diante de uma parede de casa com janela: gota no vidro, chuva em partícula, ondinha na água.
fillbiome ~-24 ~-8 ~-24 ~24 ~24 ~24 minecraft:plains
time set 6000
weather rain
fill ~-7 ~-1 ~-2 ~7 ~-1 ~11 minecraft:grass_block
fill ~-7 ~ ~-2 ~7 ~8 ~11 minecraft:air
fill ~-3 ~ ~4 ~3 ~3 ~4 minecraft:spruce_planks
fill ~-1 ~1 ~4 ~1 ~2 ~4 minecraft:glass
fill ~4 ~-1 ~1 ~7 ~-1 ~4 minecraft:water
setblock ~-4 ~ ~3 minecraft:oak_fence
setblock ~-4 ~1 ~3 minecraft:oak_fence
setblock ~-4 ~2 ~3 minecraft:oak_fence
setblock ~-3 ~2 ~3 minecraft:oak_fence
setblock ~-3 ~1 ~3 minecraft:lantern[hanging=true]
tp @s ~ ~ ~ 0 4
