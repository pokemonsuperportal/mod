tag @s add bv.parlato
tellraw @s {text:"Loki: Il cuore resta qui. Qualcosa sta divorando il mio Archivio. Fermalo, e ti dirò cosa sta arrivando.",color:"green"}
tellraw @s {text:"[Accetto la missione]",color:"green",click_event:{action:"run_command",command:"/trigger bivio set 3"}}
