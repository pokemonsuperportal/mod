scoreboard players set @s bv.p2 1
summon minecraft:vindicator -8 1 18 {Tags:["bv.n_fari"],PersistenceRequired:1b,CustomName:"Soldato di Ferro"}
summon minecraft:vindicator -4 1 18 {Tags:["bv.n_fari"],PersistenceRequired:1b,CustomName:"Soldato di Ferro"}
summon minecraft:vindicator 0 1 18 {Tags:["bv.n_fari"],PersistenceRequired:1b,CustomName:"Soldato di Ferro"}
summon minecraft:vindicator 4 1 18 {Tags:["bv.n_fari"],PersistenceRequired:1b,CustomName:"Soldato di Ferro"}
summon minecraft:vindicator 8 1 18 {Tags:["bv.n_fari"],PersistenceRequired:1b,CustomName:"Soldato di Ferro"}
title @s actionbar {text:"Liberati dei nemici di Quattro Fari",color:"red"}
playsound minecraft:event.raid.horn master @s ~ ~ ~ 64
