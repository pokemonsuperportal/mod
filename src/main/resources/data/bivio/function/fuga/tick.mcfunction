scoreboard players remove @s bv.fuga 1
scoreboard players operation #s bv.g = @s bv.fuga
scoreboard players set #20 bv.g 20
scoreboard players operation #s bv.g /= #20 bv.g
title @s actionbar [{text:"Scappa! Secondi: ",color:"red"},{score:{name:"#s",objective:"bv.g"}}]
scoreboard players operation #c bv.g = @s bv.fuga
scoreboard players operation #c bv.g %= #20 bv.g
execute if score #c bv.g matches 0 run function bivio:finale/crollo
execute if score @s bv.fuga matches 0 run function bivio:finale/preso
execute if dimension bivio:battleworld if entity @s[x=-3,y=159,z=-86,dx=6,dy=4,dz=6] run function bivio:finale/fuggito
