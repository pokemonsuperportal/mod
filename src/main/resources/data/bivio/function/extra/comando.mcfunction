execute if score @s bivio matches 32 if score @s bv.via matches 1.. run function bivio:extra/casa
execute if score @s bivio matches 33 run function bivio:extra/regno
execute if score @s bivio matches 34 if score @s bv.k matches 3 in bivio:battleworld run function bivio:extra/decreto_pace
execute if score @s bivio matches 35 if score @s bv.k matches 3 in bivio:battleworld run function bivio:extra/decreto_paura
execute if score @s bivio matches 34..35 if score @s bv.k matches 3 run scoreboard players set @s bv.k 4
execute if score @s bivio matches 40 run function bivio:extra/apri
execute if score @s bivio matches 41 if entity @s[tag=bv.scrittore] if dimension bivio:tela run function bivio:extra/terra_prato
execute if score @s bivio matches 42 if entity @s[tag=bv.scrittore] if dimension bivio:tela run function bivio:extra/terra_sabbia
execute if score @s bivio matches 43 if entity @s[tag=bv.scrittore] if dimension bivio:tela run function bivio:extra/terra_neve
execute if score @s bivio matches 44 if entity @s[tag=bv.scrittore] if dimension bivio:tela run function bivio:extra/citta
execute if score @s bivio matches 45 if entity @s[tag=bv.scrittore] if dimension bivio:tela run function bivio:extra/bosco
execute if score @s bivio matches 46 if entity @s[tag=bv.scrittore] if dimension bivio:tela run function bivio:extra/vita
execute if score @s bivio matches 48 if entity @s[tag=bv.scrittore] if dimension bivio:tela run function bivio:extra/cancella
execute if score @s bivio matches 47 if dimension bivio:tela in minecraft:overworld run function bivio:extra/a_casa
