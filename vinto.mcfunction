scoreboard players set @s bv.m 5
playsound minecraft:ui.toast.challenge_complete master @s
tellraw @s {text:"Loki: Gli universi stanno per scontrarsi. Hai tre giorni per trovare un modo di salvarli, o di fuggire.",color:"green"}
tellraw @s {text:"[Parti per Battle World]",color:"gold",click_event:{action:"run_command",command:"/trigger bivio set 4"}}
schedule function bivio:incursioni 72000t
