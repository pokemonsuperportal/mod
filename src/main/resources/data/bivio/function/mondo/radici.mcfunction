fill -425 159 274 -385 159 314 minecraft:mossy_stone_bricks
fill -425 160 274 -385 167 314 minecraft:air
fill -425 168 274 -385 175 314 minecraft:air
fill -425 160 274 -385 166 274 minecraft:mossy_stone_bricks
fill -425 160 314 -385 166 314 minecraft:mossy_stone_bricks
fill -425 160 274 -425 166 314 minecraft:mossy_stone_bricks
fill -385 160 274 -385 166 314 minecraft:mossy_stone_bricks
fill -425 160 274 -421 172 278 minecraft:mossy_stone_bricks hollow
setblock -423 173 276 minecraft:moss_block
fill -425 160 310 -421 172 314 minecraft:mossy_stone_bricks hollow
setblock -423 173 312 minecraft:moss_block
fill -389 160 274 -385 172 278 minecraft:mossy_stone_bricks hollow
setblock -387 173 276 minecraft:moss_block
fill -389 160 310 -385 172 314 minecraft:mossy_stone_bricks hollow
setblock -387 173 312 minecraft:moss_block
fill -407 160 274 -403 164 274 minecraft:air
fill -412 160 292 -398 170 306 minecraft:mossy_stone_bricks hollow
fill -406 160 292 -404 163 292 minecraft:air
fill -414 150 289 -396 158 307 minecraft:mossy_stone_bricks hollow
fill -412 151 303 -412 159 303 minecraft:mossy_stone_bricks
fill -411 151 303 -411 159 303 minecraft:ladder[facing=east]
setblock -409 151 298 minecraft:spawner{SpawnData:{entity:{id:"minecraft:zombie"}}}
setblock -401 151 298 minecraft:spawner{SpawnData:{entity:{id:"minecraft:skeleton"}}}
setblock -405 151 305 minecraft:chest{LootTable:"minecraft:chests/stronghold_corridor"}
setblock -405 155 298 minecraft:soul_lantern[hanging=false]
summon infinitystones:proxima_midnight -405 161 300 {PersistenceRequired:1b}
