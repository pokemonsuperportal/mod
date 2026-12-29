scoreboard players enable @s bivio
execute unless score @s bv.via matches 0.. run scoreboard players set @s bv.via 0
execute if score @s bv.via matches 0 unless entity @s[tag=bv.avviso] if items entity @s container.* incursions:world_heart run function bivio:avviso
function bivio:extra/giocatore
function bivio:pianeti/giocatore
execute if score @s bivio matches 1.. run function bivio:comando
execute if score @s bv.via matches 1 unless items entity @s armor.head infinitystones:doom_mask run function bivio:maschera
execute if score @s bv.t matches 1.. run function bivio:scena/tick
execute if score @s bv.m matches 1..4 if dimension bivio:archivio run function bivio:archivio/tick
execute if score @s bv.fuga matches 1.. run function bivio:fuga/tick
execute if score @s bv.via matches 2 if score @s bv.m matches 5 if dimension bivio:battleworld run function bivio:finale/tick
execute if score @s bv.f matches 5 if dimension bivio:archivio positioned 0 102 65 if entity @s[distance=..3] run function bivio:finale/altare
execute if dimension bivio:archivio run tag @s remove bv.perso
execute unless entity @e[tag=bv.loki,distance=..10] run tag @s remove bv.parlato
execute if dimension bivio:battleworld if score @s bv.via matches 1..2 run function bivio:dungeon/tick
function bivio:multi/tick
execute if score @s bv.m matches 1..2 unless score @s bv.t matches 1.. unless dimension bivio:archivio unless entity @s[tag=bv.perso] run function bivio:archivio/perso
