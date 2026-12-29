execute if score #cenere bv.g matches 1 positioned 520 131 -4 if entity @s[distance=..6] unless entity @e[tag=bv.g_cenere] run function bivio:dungeon/vinto_cenere
execute unless score #cenere bv.g matches 1.. positioned 520 131 -4 if entity @s[distance=..6] run function bivio:dungeon/sveglia_cenere
execute if score #brina bv.g matches 1 positioned 175 131 484 if entity @s[distance=..6] unless entity @e[tag=bv.g_brina] run function bivio:dungeon/vinto_brina
execute unless score #brina bv.g matches 1.. positioned 175 131 484 if entity @s[distance=..6] run function bivio:dungeon/sveglia_brina
execute if score #radici bv.g matches 1 positioned -385 131 294 if entity @s[distance=..6] unless entity @e[tag=bv.g_radici] run function bivio:dungeon/vinto_radici
execute unless score #radici bv.g matches 1.. positioned -385 131 294 if entity @s[distance=..6] run function bivio:dungeon/sveglia_radici
execute if score #sabbie bv.g matches 1 positioned -385 131 -286 if entity @s[distance=..6] unless entity @e[tag=bv.g_sabbie] run function bivio:dungeon/vinto_sabbie
execute unless score #sabbie bv.g matches 1.. positioned -385 131 -286 if entity @s[distance=..6] run function bivio:dungeon/sveglia_sabbie
execute if score #abisso bv.g matches 1 positioned 175 131 -472 if entity @s[distance=..6] unless entity @e[tag=bv.g_abisso] run function bivio:dungeon/vinto_abisso
execute unless score #abisso bv.g matches 1.. positioned 175 131 -472 if entity @s[distance=..6] run function bivio:dungeon/sveglia_abisso
