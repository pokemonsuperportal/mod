execute if score @s bivio matches 6 in minecraft:overworld run tp @s 0 200 0
execute if score @s bivio matches 6 run effect give @s minecraft:slow_falling 90 0 true
execute if score @s bivio matches 7 run function bivio:mondo/vai
scoreboard players set @s bv.f 8
