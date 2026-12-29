execute unless score @s bv.p4 matches 0.. run scoreboard players set @s bv.p4 0
execute if score @s bv.p4 matches 0 positioned 0 1 12 if entity @s[distance=..4] unless entity @s[tag=bv.udito] run function bivio:pianeti/vetta/parla
execute positioned 0 1 12 unless entity @s[distance=..8] run tag @s remove bv.udito
execute if score @s bv.p4 matches 0 if score @s bivio matches 30 run function bivio:pianeti/vetta/sfida
execute if score @s bv.p4 matches 1 unless entity @e[tag=bv.n_vetta,distance=..90] run function bivio:pianeti/vetta/vinto
execute positioned -22 1 -19 if entity @s[distance=..2.5] unless entity @s[tag=bv.r_vetta0] run function bivio:pianeti/vetta/ricordo_0
execute positioned 11 1 16 if entity @s[distance=..2.5] unless entity @s[tag=bv.r_vetta1] run function bivio:pianeti/vetta/ricordo_1
execute positioned 22 1 -19 if entity @s[distance=..2.5] unless entity @s[tag=bv.r_vetta2] run function bivio:pianeti/vetta/ricordo_2
execute positioned as @s if entity @e[tag=bv.civ,distance=..3] unless entity @s[tag=bv.chiacchiera] run function bivio:pianeti/vetta/voce
execute unless entity @e[tag=bv.civ,distance=..6] run tag @s remove bv.chiacchiera
