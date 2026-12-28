scoreboard players enable @s bivio
execute unless score @s bv.via matches 0.. run scoreboard players set @s bv.via 0
execute if score @s bv.via matches 0 unless entity @s[tag=bv.avviso] if items entity @s container.* incursions:world_heart run function bivio:avviso
execute if score @s bivio matches 1.. run function bivio:comando
execute if score @s bv.via matches 1 unless items entity @s armor.head infinitystones:doom_mask run function bivio:maschera
execute if score @s bv.t matches 1.. run function bivio:scena/tick
execute if score @s bv.m matches 1..4 if dimension bivio:archivio run function bivio:archivio/tick
execute if score @s bv.fuga matches 1.. run function bivio:fuga/tick
