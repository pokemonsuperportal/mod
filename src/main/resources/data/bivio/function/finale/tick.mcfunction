execute unless score @s bv.f matches 0.. run scoreboard players set @s bv.f 0
execute if score @s bv.f matches 0 positioned 0 160 56 if entity @s[distance=..14] run function bivio:finale/primo
execute if score @s bv.f matches 1 store result score #vita bv.g run data get entity @e[tag=bv.sovrano,limit=1] Health
execute if score @s bv.f matches 1 if entity @e[tag=bv.sovrano] if score #vita bv.g matches ..150 run function bivio:finale/sacrificio
execute if score @s bv.f matches 3 positioned 0 160 56 if entity @s[distance=..14] run function bivio:finale/ondata
execute if score @s bv.f matches 4 positioned 0 160 56 if entity @s[distance=..30] unless entity @e[tag=bv.alleato] unless entity @e[tag=bv.sovrano] run function bivio:finale/duello
execute if score @s bv.f matches 7 positioned 0 160 56 if entity @s[distance=..30] unless entity @e[tag=bv.sovrano] run function bivio:finale/vittoria
