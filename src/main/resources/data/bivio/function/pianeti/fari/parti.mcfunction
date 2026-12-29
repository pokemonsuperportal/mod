execute if entity @s[gamemode=creative] run tag @s add bv.creativa
execute in bivio:fari run forceload add -48 -48 48 48
execute in bivio:fari run tp @s 0 1 -34 0 0
scoreboard players set @s bv.v 220
schedule function bivio:pianeti/fari/lavori 3s
title @s title {text:"Quattro Fari",color:"aqua",bold:true}
title @s subtitle {text:"La casa dei Pionieri",color:"gray"}
