scoreboard players set @s bv.p5 1
summon minecraft:enderman -8 1 18 {Tags:["bv.n_inchiostro"],PersistenceRequired:1b,CustomName:"La Macchia",attributes:[{id:"minecraft:max_health",base:120},{id:"minecraft:scale",base:1.1}],Health:120f}
summon minecraft:enderman -4 1 18 {Tags:["bv.n_inchiostro"],PersistenceRequired:1b,CustomName:"La Macchia",attributes:[{id:"minecraft:max_health",base:120},{id:"minecraft:scale",base:1.1}],Health:120f}
summon minecraft:enderman 0 1 18 {Tags:["bv.n_inchiostro"],PersistenceRequired:1b,CustomName:"La Macchia",attributes:[{id:"minecraft:max_health",base:120},{id:"minecraft:scale",base:1.1}],Health:120f}
summon minecraft:enderman 4 1 18 {Tags:["bv.n_inchiostro"],PersistenceRequired:1b,CustomName:"La Macchia",attributes:[{id:"minecraft:max_health",base:120},{id:"minecraft:scale",base:1.1}],Health:120f}
title @s actionbar {text:"Liberati dei nemici di Terra-Inchiostro",color:"red"}
playsound minecraft:event.raid.horn master @s ~ ~ ~ 64
