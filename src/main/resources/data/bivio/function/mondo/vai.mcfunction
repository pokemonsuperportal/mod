execute unless score #mondo bv.g matches 1 run function bivio:mondo/costruisci
execute in bivio:battleworld run tp @s 0 200 -20
effect give @s minecraft:slow_falling 40 0 true
effect give @s minecraft:resistance 40 4 true
title @s title {text:"BATTLE WORLD",color:"dark_green"}
playsound bivio:musica.battleworld master @s ~ ~ ~ 1
tellraw @s {text:"Regno di cenere: x 500, z 0",color:"gray"}
tellraw @s {text:"Regno di brina: x 155, z 476",color:"gray"}
tellraw @s {text:"Regno di radici: x -405, z 294",color:"gray"}
tellraw @s {text:"Regno di sabbie: x -405, z -294",color:"gray"}
tellraw @s {text:"Regno di abisso: x 155, z -476",color:"gray"}
execute if score @s bv.via matches 1 run dialog show @s bivio:arrivo_tiranno
execute if score @s bv.via matches 2 run dialog show @s bivio:arrivo_custode
