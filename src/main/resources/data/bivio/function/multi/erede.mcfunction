scoreboard players set #erede bv.g 2
summon minecraft:evoker 0 160 64 {Tags:["bv.erede"],PersistenceRequired:1b,Glowing:1b,CustomName:"L'Erede Corrotto",CustomNameVisible:1b,attributes:[{id:"minecraft:max_health",base:350},{id:"minecraft:scale",base:0.8}],Health:350f}
title @a[tag=bv.patto] title {text:"L'Erede Corrotto",color:"light_purple"}
execute as @a[tag=bv.patto] at @s run playsound bivio:musica.finale master @s
