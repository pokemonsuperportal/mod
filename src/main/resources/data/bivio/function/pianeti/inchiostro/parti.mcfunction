execute if entity @s[gamemode=creative] run tag @s add bv.creativa
execute in bivio:inchiostro run forceload add -48 -48 48 48
execute in bivio:inchiostro run tp @s 0 1 -34 0 0
scoreboard players set @s bv.v 220
schedule function bivio:pianeti/inchiostro/lavori 3s
title @s title {text:"Terra-Inchiostro",color:"aqua",bold:true}
title @s subtitle {text:"Il mondo dipinto",color:"gray"}
