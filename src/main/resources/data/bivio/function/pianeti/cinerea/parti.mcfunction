execute if entity @s[gamemode=creative] run tag @s add bv.creativa
execute in bivio:cinerea run forceload add -48 -48 48 48
execute in bivio:cinerea run tp @s 0 1 -34 0 0
scoreboard players set @s bv.v 220
schedule function bivio:pianeti/cinerea/lavori 3s
title @s title {text:"Cinerea",color:"aqua",bold:true}
title @s subtitle {text:"Il mondo dove hai perso",color:"gray"}
