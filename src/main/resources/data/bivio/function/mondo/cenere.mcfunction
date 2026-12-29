fill 480 159 -20 520 159 20 minecraft:polished_blackstone_bricks
fill 480 160 -20 520 167 20 minecraft:air
fill 480 168 -20 520 175 20 minecraft:air
fill 480 160 -20 520 166 -20 minecraft:polished_blackstone_bricks
fill 480 160 20 520 166 20 minecraft:polished_blackstone_bricks
fill 480 160 -20 480 166 20 minecraft:polished_blackstone_bricks
fill 520 160 -20 520 166 20 minecraft:polished_blackstone_bricks
fill 480 160 -20 484 172 -16 minecraft:polished_blackstone_bricks hollow
setblock 482 173 -18 minecraft:magma_block
fill 480 160 16 484 172 20 minecraft:polished_blackstone_bricks hollow
setblock 482 173 18 minecraft:magma_block
fill 516 160 -20 520 172 -16 minecraft:polished_blackstone_bricks hollow
setblock 518 173 -18 minecraft:magma_block
fill 516 160 16 520 172 20 minecraft:polished_blackstone_bricks hollow
setblock 518 173 18 minecraft:magma_block
fill 498 160 -20 502 164 -20 minecraft:air
fill 493 160 -2 507 170 12 minecraft:polished_blackstone_bricks hollow
fill 499 160 -2 501 163 -2 minecraft:air
fill 491 150 -5 509 158 13 minecraft:polished_blackstone_bricks hollow
fill 493 151 9 493 159 9 minecraft:polished_blackstone_bricks
fill 494 151 9 494 159 9 minecraft:ladder[facing=east]
setblock 496 151 4 minecraft:spawner{SpawnData:{entity:{id:"minecraft:zombie"}}}
setblock 504 151 4 minecraft:spawner{SpawnData:{entity:{id:"minecraft:skeleton"}}}
setblock 500 151 11 minecraft:chest{LootTable:"minecraft:chests/stronghold_corridor"}
setblock 500 155 4 minecraft:soul_lantern[hanging=false]
summon infinitystones:hela 500 161 6 {PersistenceRequired:1b}
