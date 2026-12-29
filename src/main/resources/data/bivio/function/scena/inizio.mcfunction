execute if entity @s[gamemode=creative] run tag @s add bv.creativa
summon minecraft:marker ~ ~ ~ {Tags:["bv.ritorno"]}
gamemode spectator @s
tp @s ~ 250 ~ 0 0
execute at @s run function bivio:scena/pianeta_a
execute at @s run function bivio:scena/pianeta_b
playsound bivio:musica.collisione master @s ~ ~ ~ 1
title @s title {text:"INCURSIONE",color:"red"}
scoreboard players set @s bv.t 160
