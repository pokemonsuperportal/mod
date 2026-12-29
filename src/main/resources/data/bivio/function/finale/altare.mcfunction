execute unless items entity @s container.* incursions:world_heart run return 0
clear @s incursions:world_heart 1
scoreboard players set @s bv.f 6
title @s title {text:"Il multiverso respira"}
dialog show @s bivio:altare
