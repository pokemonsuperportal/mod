execute unless score @s bv.p3 matches 0.. run scoreboard players set @s bv.p3 0
execute if score @s bv.p3 matches 0 positioned 0 1 12 if entity @s[distance=..4] unless entity @s[tag=bv.udito] run function bivio:pianeti/cinerea/parla
execute positioned 0 1 12 unless entity @s[distance=..8] run tag @s remove bv.udito
execute if score @s bv.p3 matches 0 if score @s bivio matches 30 run function bivio:pianeti/cinerea/sfida
execute if score @s bv.p3 matches 1 unless entity @e[tag=bv.n_cinerea,distance=..90] run function bivio:pianeti/cinerea/vinto
execute positioned -22 1 -19 if entity @s[distance=..2.5] unless entity @s[tag=bv.r_cinerea0] run function bivio:pianeti/cinerea/ricordo_0
execute positioned 11 1 16 if entity @s[distance=..2.5] unless entity @s[tag=bv.r_cinerea1] run function bivio:pianeti/cinerea/ricordo_1
execute positioned 22 1 -19 if entity @s[distance=..2.5] unless entity @s[tag=bv.r_cinerea2] run function bivio:pianeti/cinerea/ricordo_2
execute positioned as @s if entity @e[tag=bv.civ,distance=..3] unless entity @s[tag=bv.chiacchiera] run function bivio:pianeti/cinerea/voce
execute unless entity @e[tag=bv.civ,distance=..6] run tag @s remove bv.chiacchiera
