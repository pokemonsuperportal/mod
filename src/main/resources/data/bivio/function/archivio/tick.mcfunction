execute if score @s bv.m matches 1.. unless entity @e[tag=bv.a1,distance=..40] positioned 0 101 22 if entity @s[distance=..8] run fill -1 101 22 1 103 22 minecraft:air
execute positioned ~ ~ ~ if entity @s[y=60,dy=30] run tp @s 0 101 19
execute if score @s bv.m matches 1 unless entity @s[tag=bv.parlato] if entity @e[tag=bv.loki,distance=..6] run function bivio:archivio/dialogo
execute if score @s bv.m matches 2 unless entity @e[tag=bv.boss,distance=..60] run function bivio:archivio/vinto
