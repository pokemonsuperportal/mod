tag @s add bv.avviso
tellraw @s {text:"ATTENTO: questa scelta cambierà il gioco.",color:"red"}
tellraw @s {text:"[Tieni il cuore: diventa il tiranno]",color:"dark_green",click_event:{action:"run_command",command:"/trigger bivio set 1"}}
tellraw @s {text:"[Salva il multiverso: cerca Loki]",color:"gold",click_event:{action:"run_command",command:"/trigger bivio set 2"}}
playsound minecraft:entity.wither.spawn master @s ~ ~ ~ 0.6 0.7
