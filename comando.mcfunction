execute if score @s bivio matches 1 if score @s bv.via matches 0 if entity @s[tag=bv.avviso] run function bivio:via/tiranno
execute if score @s bivio matches 2 if score @s bv.via matches 0 if entity @s[tag=bv.avviso] run function bivio:via/custode
execute if score @s bivio matches 3 if score @s bv.m matches 1 if dimension bivio:archivio run function bivio:archivio/accetta
execute if score @s bivio matches 4 if score @s bv.via matches 1..2 run function bivio:mondo/vai
scoreboard players set @s bivio 0
