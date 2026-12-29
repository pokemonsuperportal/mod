scoreboard players set @s bv.p1 1
summon minecraft:cave_spider -8 1 18 {Tags:["bv.n_telaria"],PersistenceRequired:1b,CustomName:"Figlio della Tela"}
summon minecraft:cave_spider -4 1 18 {Tags:["bv.n_telaria"],PersistenceRequired:1b,CustomName:"Figlio della Tela"}
summon minecraft:cave_spider 0 1 18 {Tags:["bv.n_telaria"],PersistenceRequired:1b,CustomName:"Figlio della Tela"}
summon minecraft:cave_spider 4 1 18 {Tags:["bv.n_telaria"],PersistenceRequired:1b,CustomName:"Figlio della Tela"}
summon minecraft:cave_spider 8 1 18 {Tags:["bv.n_telaria"],PersistenceRequired:1b,CustomName:"Figlio della Tela"}
summon minecraft:spider -8 1 17 {Tags:["bv.n_telaria"],PersistenceRequired:1b,CustomName:"La Madre della Tela",attributes:[{id:"minecraft:max_health",base:120},{id:"minecraft:scale",base:2.2}],Health:120f}
title @s actionbar {text:"Liberati dei nemici di Telaria",color:"red"}
playsound minecraft:event.raid.horn master @s ~ ~ ~ 64
