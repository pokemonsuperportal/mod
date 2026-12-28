scoreboard players remove @s bv.t 1
execute if score @s bv.t matches 40.. as @e[tag=bv.pa] at @s run tp @s ~0.075 ~ ~
execute if score @s bv.t matches 40.. as @e[tag=bv.pb] at @s run tp @s ~-0.075 ~ ~
execute if score @s bv.t matches 40 at @s run particle minecraft:explosion_emitter ~ ~ ~18 3 3 3 0 20 force
execute if score @s bv.t matches 40 run playsound minecraft:entity.generic.explode master @s ~ ~ ~ 2 0.5
execute if score @s bv.t matches 40 run kill @e[tag=bv.scena]
execute if score @s bv.t matches 40 run title @s title {text:"I mondi si sono toccati"}
execute if score @s bv.t matches 0 run function bivio:scena/fine
