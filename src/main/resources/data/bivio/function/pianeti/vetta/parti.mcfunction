execute if entity @s[gamemode=creative] run tag @s add bv.creativa
execute in bivio:vetta run forceload add -48 -48 48 48
execute in bivio:vetta run tp @s 0 1 -34 0 0
scoreboard players set @s bv.v 220
schedule function bivio:pianeti/vetta/lavori 3s
title @s title {text:"Terra-Vetta",color:"aqua",bold:true}
title @s subtitle {text:"La città dei difensori",color:"gray"}
