execute if score @s bivio matches 1 if score @s bv.via matches 0 if entity @s[tag=bv.avviso] run function bivio:via/tiranno
execute if score @s bivio matches 2 if score @s bv.via matches 0 if entity @s[tag=bv.avviso] run function bivio:via/custode
execute if score @s bivio matches 3 if score @s bv.m matches 1 if dimension bivio:archivio run function bivio:archivio/accetta
execute if score @s bivio matches 4 if score @s bv.via matches 1..2 run function bivio:mondo/vai
execute if score @s bivio matches 5 if score @s bv.m matches 1..2 run function bivio:archivio/entra
execute if score @s bivio matches 5 if score @s bv.f matches 5 run function bivio:finale/ritorno
execute if score @s bivio matches 6..7 if score @s bv.f matches 6 run function bivio:finale/scelta
execute if score @s bivio matches 8 run function bivio:diario
execute if score @s bivio matches 10..15 run function bivio:multi/comando
execute if score @s bivio matches 32..48 run function bivio:extra/comando
scoreboard players set @s bivio 0
