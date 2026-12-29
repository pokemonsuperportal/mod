scoreboard players set @s bv.via 1
function bivio:maschera
function bivio:scena/inizio
tellraw @s {text:"La maschera si chiude sul tuo volto. Non si toglie più.",color:"dark_green"}
tellraw @s {text:"[Vai a Battle World]",color:"dark_green",click_event:{action:"run_command",command:"/trigger bivio set 4"}}
