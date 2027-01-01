# Chuva de dia, com uma parede de vidro à frente: gota no vidro, chuva em partícula, ondinha na água.
fillbiome ~-24 ~-8 ~-24 ~24 ~24 ~24 minecraft:plains
time set 6000
weather rain
fill ~-6 ~-1 ~-2 ~6 ~-1 ~10 minecraft:grass_block
fill ~-6 ~ ~-2 ~6 ~8 ~10 minecraft:air
fill ~-2 ~ ~3 ~2 ~2 ~3 minecraft:glass
fill ~-4 ~-1 ~6 ~4 ~-1 ~9 minecraft:water
setblock ~4 ~ ~3 minecraft:oak_fence
setblock ~4 ~1 ~3 minecraft:oak_fence
setblock ~4 ~2 ~3 minecraft:oak_fence
setblock ~3 ~2 ~3 minecraft:oak_fence
setblock ~3 ~1 ~3 minecraft:lantern[hanging=true]
tp @s ~ ~ ~ 0 2
