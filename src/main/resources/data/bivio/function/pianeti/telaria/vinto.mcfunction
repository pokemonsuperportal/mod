scoreboard players set @s bv.p1 2
fill -40 3 -40 40 11 0 minecraft:air replace minecraft:cobweb
fill -40 3 1 40 11 40 minecraft:air replace minecraft:cobweb
give @s minecraft:elytra
playsound minecraft:ui.toast.challenge_complete master @s
dialog show @s bivio:fine_telaria
