fill -425 159 -314 -385 159 -274 minecraft:cut_sandstone
fill -425 160 -314 -385 167 -274 minecraft:air
fill -425 168 -314 -385 175 -274 minecraft:air
fill -425 160 -314 -385 166 -314 minecraft:cut_sandstone
fill -425 160 -274 -385 166 -274 minecraft:cut_sandstone
fill -425 160 -314 -425 166 -274 minecraft:cut_sandstone
fill -385 160 -314 -385 166 -274 minecraft:cut_sandstone
fill -425 160 -314 -421 172 -310 minecraft:cut_sandstone hollow
setblock -423 173 -312 minecraft:gold_block
fill -425 160 -278 -421 172 -274 minecraft:cut_sandstone hollow
setblock -423 173 -276 minecraft:gold_block
fill -389 160 -314 -385 172 -310 minecraft:cut_sandstone hollow
setblock -387 173 -312 minecraft:gold_block
fill -389 160 -278 -385 172 -274 minecraft:cut_sandstone hollow
setblock -387 173 -276 minecraft:gold_block
fill -407 160 -314 -403 164 -314 minecraft:air
fill -412 160 -296 -398 170 -282 minecraft:cut_sandstone hollow
fill -406 160 -296 -404 163 -296 minecraft:air
fill -414 150 -299 -396 158 -281 minecraft:cut_sandstone hollow
fill -412 151 -285 -412 159 -285 minecraft:cut_sandstone
fill -411 151 -285 -411 159 -285 minecraft:ladder[facing=east]
setblock -409 151 -290 minecraft:spawner{SpawnData:{entity:{id:"minecraft:zombie"}}}
setblock -401 151 -290 minecraft:spawner{SpawnData:{entity:{id:"minecraft:skeleton"}}}
setblock -405 151 -283 minecraft:chest{LootTable:"minecraft:chests/stronghold_corridor"}
setblock -405 155 -290 minecraft:soul_lantern[hanging=false]
summon infinitystones:ronan -405 161 -288 {PersistenceRequired:1b}
