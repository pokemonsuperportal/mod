scoreboard players add @s bv.c 1
particle minecraft:witch ~ ~1.6 ~ 0.3 0.3 0.3 0 2
execute if score @s bv.c matches 100 run function bivio:multi/passo_1
execute if score @s bv.c matches 400 run function bivio:multi/passo_2
execute if score @s bv.c matches 800 run function bivio:multi/passo_3
execute if score @s bv.c matches 1200 run function bivio:multi/passo_4
