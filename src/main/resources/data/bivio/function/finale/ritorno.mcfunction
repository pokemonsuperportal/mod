kill @e[tag=bv.loki]
function bivio:archivio/entra
execute in bivio:archivio run tp @s 0 101 52
tellraw @s {text:"Loki non c'è più. Resta solo l'altare.",color:"gray"}
