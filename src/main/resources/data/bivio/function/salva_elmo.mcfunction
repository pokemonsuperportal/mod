summon minecraft:item ~ ~ ~ {Tags:["bv.elmo"],Item:{id:"minecraft:stone",count:1}}
item replace entity @e[type=minecraft:item,tag=bv.elmo,limit=1,sort=nearest] contents from entity @s armor.head
tag @e[type=minecraft:item,tag=bv.elmo] remove bv.elmo
