scoreboard players set @s bv.p2 2
setblock -12 16 20 minecraft:beacon
setblock -12 16 36 minecraft:beacon
setblock 12 16 20 minecraft:beacon
setblock 12 16 36 minecraft:beacon
give @s minecraft:filled_map
playsound minecraft:ui.toast.challenge_complete master @s
dialog show @s bivio:fine_fari
