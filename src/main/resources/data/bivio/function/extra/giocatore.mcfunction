execute unless score @s bv.k matches 0.. run scoreboard players set @s bv.k 0
execute unless score @s bv.s matches 0.. run scoreboard players set @s bv.s 0
execute if score @s bv.f matches 6.. run tag @s add bv.scrittore
execute if score #erede bv.g matches 3 if score @s bv.via matches 1 if entity @s[tag=bv.patto] run tag @s add bv.scrittore
execute if score @s bv.w matches 1.. run scoreboard players remove @s bv.w 1
execute if score @s bv.w matches 1 if dimension bivio:tela run function bivio:extra/base
execute if score @s bv.w matches 1 if dimension bivio:tela run dialog show @s bivio:tela
execute if entity @s[tag=bv.tela] unless dimension bivio:tela run gamemode survival @s
execute if entity @s[tag=bv.tela] unless dimension bivio:tela run tag @s remove bv.tela
execute if score @s bv.via matches 1 if score @s bv.k matches 1 if dimension bivio:battleworld unless score #re bv.g matches 1 positioned 0 160 -10 if entity @s[distance=..20] run function bivio:extra/re
execute if score @s bv.k matches 1 if score #re bv.g matches 1 if dimension bivio:battleworld positioned 0 160 -10 if entity @s[distance=..20] unless entity @e[tag=bv.re,distance=..60] run scoreboard players set @s bv.k 2
execute if score @s bv.via matches 1 if score @s bv.k matches 2 if dimension bivio:battleworld unless score #rivolta bv.g matches 1 positioned 0 160 -12 if entity @s[distance=..20] run function bivio:extra/rivolta
execute if score @s bv.k matches 2 if score #rivolta bv.g matches 1 if dimension bivio:battleworld positioned 0 160 -12 if entity @s[distance=..20] unless entity @e[tag=bv.rib,distance=..80] run scoreboard players set @s bv.k 3
