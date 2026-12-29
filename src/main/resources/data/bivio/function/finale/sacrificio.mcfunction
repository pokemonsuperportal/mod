scoreboard players set @s bv.f 2
kill @e[tag=bv.sovrano]
function bivio:finale/uscita
function bivio:fuga/avvia
title @s title {text:"Il sacrificio è iniziato",color:"red"}
title @s subtitle {text:"Non puoi fermarlo: raggiungi il portale a nord"}
playsound minecraft:entity.wither.death master @s ~ ~ ~ 1 0.6
