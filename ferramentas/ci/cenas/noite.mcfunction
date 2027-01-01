# Noite limpa: céu, escuro, tocha na mão, lanterna pendurada, fogueira.
time set 18000
weather clear
fill ~-6 ~-1 ~-2 ~6 ~-1 ~10 minecraft:grass_block
fill ~-6 ~ ~-2 ~6 ~8 ~10 minecraft:air
setblock ~3 ~ ~5 minecraft:oak_fence
setblock ~3 ~1 ~5 minecraft:oak_fence
setblock ~3 ~2 ~5 minecraft:oak_fence
setblock ~2 ~2 ~5 minecraft:oak_fence
setblock ~2 ~1 ~5 minecraft:lantern[hanging=true]
setblock ~-3 ~ ~6 minecraft:campfire
setblock ~0 ~ ~8 minecraft:torch
item replace entity @s weapon.mainhand with minecraft:torch
tp @s ~ ~ ~ 0 -14
