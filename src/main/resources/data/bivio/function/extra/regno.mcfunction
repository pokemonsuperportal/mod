execute unless score @s bv.via matches 1 run return run dialog show @s bivio:no_regno
execute if score @s bv.k matches 0 if score @s bv.s matches ..4 run dialog show @s bivio:regno_0
execute if score @s bv.k matches 0 if score @s bv.s matches 5.. run scoreboard players set @s bv.k 1
execute if score @s bv.k matches 1 run dialog show @s bivio:regno_1
execute if score @s bv.k matches 2 run dialog show @s bivio:regno_2
execute if score @s bv.k matches 3 run dialog show @s bivio:regno_3
