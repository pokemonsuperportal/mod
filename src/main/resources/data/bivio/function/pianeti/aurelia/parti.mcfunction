execute if entity @s[gamemode=creative] run tag @s add bv.creativa
execute in bivio:aurelia run forceload add -48 -48 48 48
execute in bivio:aurelia run tp @s 0 1 -34 0 0
scoreboard players set @s bv.v 220
schedule function bivio:pianeti/aurelia/lavori 3s
title @s title {text:"Aurelia",color:"aqua",bold:true}
title @s subtitle {text:"La città che non dorme più",color:"gray"}
