tp @s @e[type=minecraft:marker,tag=bv.ritorno,limit=1,sort=nearest]
execute at @s run kill @e[type=minecraft:marker,tag=bv.ritorno,limit=1,sort=nearest]
gamemode survival @s[tag=!bv.creativa]
gamemode creative @s[tag=bv.creativa]
tag @s remove bv.creativa
execute if score @s bv.via matches 2 run function bivio:archivio/entra
