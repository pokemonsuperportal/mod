gamemode survival @s[tag=!bv.creativa]
gamemode creative @s[tag=bv.creativa]
tag @s remove bv.creativa
tp @s 0 1 -34 0 0
loot replace entity @e[type=minecraft:mannequin,tag=bv.var,limit=1,sort=nearest] armor.head loot bivio:testa
data modify entity @e[type=minecraft:mannequin,tag=bv.var,limit=1,sort=nearest] profile set from entity @e[type=minecraft:mannequin,tag=bv.var,limit=1,sort=nearest] equipment.head.components."minecraft:profile"
item replace entity @e[type=minecraft:mannequin,tag=bv.var,limit=1,sort=nearest] armor.head with minecraft:air
playsound bivio:musica.inchiostro record @s ~ ~ ~ 1
dialog show @s bivio:arrivo_inchiostro
