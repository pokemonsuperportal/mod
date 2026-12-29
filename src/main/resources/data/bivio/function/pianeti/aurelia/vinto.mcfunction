scoreboard players set @s bv.p0 2
fill -1 23 25 1 29 25 minecraft:sea_lantern
setblock 0 39 25 minecraft:beacon
give @s incursions:world_cannon
playsound minecraft:ui.toast.challenge_complete master @s
dialog show @s bivio:fine_aurelia
