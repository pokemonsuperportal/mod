scoreboard players set @s bv.f 1
summon minecraft:wither_skeleton 0 160 62 {Tags:["bv.sovrano"],PersistenceRequired:1b,CustomName:"Il Sovrano di Ferro",CustomNameVisible:1b,attributes:[{id:"minecraft:max_health",base:400},{id:"minecraft:attack_damage",base:9},{id:"minecraft:scale",base:1.4}],Health:400f,equipment:{head:{id:"minecraft:netherite_helmet"},chest:{id:"minecraft:netherite_chestplate"},mainhand:{id:"minecraft:netherite_sword"}}}
title @s title {text:"Il Sovrano di Ferro",color:"dark_red"}
playsound bivio:musica.finale master @s ~ ~ ~ 1
