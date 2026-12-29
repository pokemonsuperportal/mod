scoreboard players remove @s bv.v 1
execute if score @s bv.v matches 140 run gamemode spectator @s
execute if score @s bv.v matches 140 unless entity @e[type=minecraft:marker,tag=bv.cam] run summon minecraft:marker 0 1 0 {Tags:["bv.cam"]}
execute if score @s bv.v matches 1..140 as @e[type=minecraft:marker,tag=bv.cam] at @s run tp @s ~ ~ ~ ~1.8 ~
execute if score @s bv.v matches 1..140 run execute rotated as @e[type=minecraft:marker,tag=bv.cam,limit=1] positioned 0 48 6 run tp @s ^ ^ ^-58 facing 0 6 6
execute if score @s bv.v matches 0 if dimension bivio:aurelia run function bivio:pianeti/aurelia/arrivato
execute if score @s bv.v matches 0 if dimension bivio:telaria run function bivio:pianeti/telaria/arrivato
execute if score @s bv.v matches 0 if dimension bivio:fari run function bivio:pianeti/fari/arrivato
execute if score @s bv.v matches 0 if dimension bivio:cinerea run function bivio:pianeti/cinerea/arrivato
execute if score @s bv.v matches 0 if dimension bivio:vetta run function bivio:pianeti/vetta/arrivato
execute if score @s bv.v matches 0 if dimension bivio:inchiostro run function bivio:pianeti/inchiostro/arrivato
