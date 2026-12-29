execute unless score @s bv.n matches 0.. run scoreboard players set @s bv.n 0
execute if score @s bv.n matches 1.. run scoreboard players remove @s bv.n 1
execute if score @s bivio matches 31 if score @s bv.via matches 1.. unless score @s bv.v matches 1.. run function bivio:pianeti/salto
execute if score @s bv.via matches 1.. if score @s bv.n matches 0 if dimension incursions:space on vehicle if entity @s[type=#bivio:navi] on passengers if entity @s[type=minecraft:player] run function bivio:pianeti/rileva
execute if score @s bv.via matches 1.. if score @s bv.n matches 0 if entity @s[y=300,dy=2000] on vehicle if entity @s[type=#bivio:navi] on passengers if entity @s[type=minecraft:player] run function bivio:pianeti/rileva
execute if score @s bivio matches 17 if score @s bv.via matches 1.. unless score @s bv.v matches 1.. run function bivio:pianeti/aurelia/parti
execute if score @s bivio matches 18 if score @s bv.via matches 1.. unless score @s bv.v matches 1.. run function bivio:pianeti/telaria/parti
execute if score @s bivio matches 19 if score @s bv.via matches 1.. unless score @s bv.v matches 1.. run function bivio:pianeti/fari/parti
execute if score @s bivio matches 20 if score @s bv.via matches 1.. unless score @s bv.v matches 1.. run function bivio:pianeti/cinerea/parti
execute if score @s bivio matches 21 if score @s bv.via matches 1.. unless score @s bv.v matches 1.. run function bivio:pianeti/vetta/parti
execute if score @s bivio matches 22 if score @s bv.via matches 1.. unless score @s bv.v matches 1.. run function bivio:pianeti/inchiostro/parti
execute if score @s bv.v matches 1.. run function bivio:pianeti/viaggio
execute if dimension bivio:aurelia unless score @s bv.v matches 1.. run function bivio:pianeti/aurelia/tick
execute if dimension bivio:telaria unless score @s bv.v matches 1.. run function bivio:pianeti/telaria/tick
execute if dimension bivio:fari unless score @s bv.v matches 1.. run function bivio:pianeti/fari/tick
execute if dimension bivio:cinerea unless score @s bv.v matches 1.. run function bivio:pianeti/cinerea/tick
execute if dimension bivio:vetta unless score @s bv.v matches 1.. run function bivio:pianeti/vetta/tick
execute if dimension bivio:inchiostro unless score @s bv.v matches 1.. run function bivio:pianeti/inchiostro/tick
