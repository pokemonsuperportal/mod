scoreboard players set @s bv.p3 2
fill -6 0 18 6 0 34 minecraft:grass_block
setblock 0 2 26 minecraft:air
setblock 0 2 26 minecraft:cherry_sapling
give @s minecraft:totem_of_undying
playsound minecraft:ui.toast.challenge_complete master @s
dialog show @s bivio:fine_cinerea
