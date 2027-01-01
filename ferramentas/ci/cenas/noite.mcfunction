# Noite limpa: céu, escuro, tocha na mão, lanterna pendurada, fogueira.
time set 18000
weather clear
fill ~-7 ~-1 ~-2 ~7 ~-1 ~11 minecraft:grass_block
fill ~-7 ~ ~-2 ~7 ~8 ~11 minecraft:air
setblock ~-3 ~ ~5 minecraft:oak_fence
setblock ~-3 ~1 ~5 minecraft:oak_fence
setblock ~-3 ~2 ~5 minecraft:oak_fence
setblock ~-2 ~2 ~5 minecraft:oak_fence
setblock ~-2 ~1 ~5 minecraft:lantern[hanging=true]
setblock ~2 ~ ~5 minecraft:campfire
setblock ~0 ~ ~9 minecraft:torch
item replace entity @s weapon.mainhand with minecraft:torch
tp @s ~ ~ ~ 0 -9
