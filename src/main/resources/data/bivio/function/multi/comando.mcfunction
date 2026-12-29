execute if score @s bivio matches 10 if score @s bv.via matches 1 run function bivio:multi/invita
execute if score @s bivio matches 10 if entity @s[tag=bv.rivale] run dialog show @s bivio:rivale
execute if score @s bivio matches 11 if entity @s[tag=bv.invitato] run dialog show @s bivio:conferma
execute if score @s bivio matches 12 if entity @s[tag=bv.invitato] run function bivio:multi/rifiuta
execute if score @s bivio matches 13 if entity @s[tag=bv.rivale] as @a if score @s bv.via matches 1 run dialog show @s bivio:patto
execute if score @s bivio matches 14 if score @s bv.via matches 1 if entity @a[tag=bv.rivale] run function bivio:multi/patto
execute if score @s bivio matches 15 if entity @s[tag=bv.invitato] run function bivio:multi/aiuta
