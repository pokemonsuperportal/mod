scoreboard players set @s bv.p3 1
summon minecraft:zombie -8 1 17 {Tags:["bv.n_cinerea"],PersistenceRequired:1b,CustomName:"L'Altro Te",attributes:[{id:"minecraft:max_health",base:120},{id:"minecraft:scale",base:1.1}],Health:120f}
loot replace entity @e[tag=bv.n_cinerea,limit=1,sort=nearest] armor.head loot bivio:testa
title @s actionbar {text:"Liberati dei nemici di Cinerea",color:"red"}
playsound minecraft:event.raid.horn master @s ~ ~ ~ 64
