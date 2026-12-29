scoreboard players set @s bv.f 4
summon minecraft:vindicator -6 160 66 {Tags:["bv.alleato"],PersistenceRequired:1b,CustomName:"L'amico che ti tradisce"}
summon minecraft:vindicator 0 160 66 {Tags:["bv.alleato"],PersistenceRequired:1b,CustomName:"Il vecchio alleato"}
summon minecraft:vindicator 6 160 66 {Tags:["bv.alleato"],PersistenceRequired:1b,CustomName:"La compagna perduta"}
summon minecraft:evoker 0 160 69 {Tags:["bv.alleato"],PersistenceRequired:1b,CustomName:"Il consigliere"}
tellraw @s {text:"Quelli che ti aiutavano ora combattono per lui.",color:"red"}
