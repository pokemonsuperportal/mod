scoreboard players remove @s bv.fuga 1
scoreboard players operation #s bv.g = @s bv.fuga
scoreboard players set #20 bv.g 20
scoreboard players operation #s bv.g /= #20 bv.g
title @s actionbar [{text:"Scappa! Secondi: ",color:"red"},{score:{name:"#s",objective:"bv.g"}}]
execute if score @s bv.fuga matches 0 in bivio:battleworld run tp @s 22 160 18
