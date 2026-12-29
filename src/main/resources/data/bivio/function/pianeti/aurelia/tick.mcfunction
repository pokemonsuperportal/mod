execute unless score @s bv.p0 matches 0.. run scoreboard players set @s bv.p0 0
execute if score @s bv.p0 matches 0 positioned 0 1 12 if entity @s[distance=..4] unless entity @s[tag=bv.udito] run function bivio:pianeti/aurelia/parla
execute positioned 0 1 12 unless entity @s[distance=..8] run tag @s remove bv.udito
execute if score @s bv.p0 matches 0 if score @s bivio matches 30 run function bivio:pianeti/aurelia/sfida
execute if score @s bv.p0 matches 1 unless entity @e[tag=bv.n_aurelia,distance=..90] run function bivio:pianeti/aurelia/vinto
execute positioned -22 1 -19 if entity @s[distance=..2.5] unless entity @s[tag=bv.r_aurelia0] run function bivio:pianeti/aurelia/ricordo_0
execute positioned 11 1 16 if entity @s[distance=..2.5] unless entity @s[tag=bv.r_aurelia1] run function bivio:pianeti/aurelia/ricordo_1
execute positioned 22 1 -19 if entity @s[distance=..2.5] unless entity @s[tag=bv.r_aurelia2] run function bivio:pianeti/aurelia/ricordo_2
execute positioned as @s if entity @e[tag=bv.civ,distance=..3] unless entity @s[tag=bv.chiacchiera] run function bivio:pianeti/aurelia/voce
execute unless entity @e[tag=bv.civ,distance=..6] run tag @s remove bv.chiacchiera
