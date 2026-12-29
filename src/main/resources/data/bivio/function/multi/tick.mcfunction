execute if score @s bv.c matches 1..1199 run function bivio:multi/trasforma
execute if entity @s[tag=bv.rivale] if score @s bv.s matches 1.. run effect give @s minecraft:health_boost 15 1 true
execute if entity @s[tag=bv.rivale] if score @s bv.s matches 3.. run effect give @s minecraft:strength 15 0 true
execute if score @s bv.d matches 1.. if score @s bv.via matches 1 if entity @a[tag=bv.rivale,distance=..16,scores={bv.s=3..}] run function bivio:multi/deposto
execute if score @s bv.d matches 1.. run scoreboard players set @s bv.d 0
execute if score #erede bv.g matches 1 if entity @s[tag=bv.patto] if dimension bivio:battleworld positioned 0 160 56 if entity @s[distance=..14] run function bivio:multi/erede
execute if score #erede bv.g matches 2 if entity @s[tag=bv.patto] if dimension bivio:battleworld positioned 0 160 56 if entity @s[distance=..24] unless entity @e[tag=bv.erede] run function bivio:multi/vinto
