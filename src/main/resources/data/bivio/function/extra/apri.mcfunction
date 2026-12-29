execute unless entity @s[tag=bv.scrittore] run return run dialog show @s bivio:no_tela
execute in bivio:tela run forceload add -48 -48 48 48
tag @s add bv.tela
gamemode creative @s
execute unless dimension bivio:tela in bivio:tela run tp @s 0 2 -44 0 0
scoreboard players set @s bv.w 40
