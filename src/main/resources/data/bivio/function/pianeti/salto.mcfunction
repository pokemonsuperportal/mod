ride @s dismount
execute store result score @s bv.r run random value 0..5
execute if score @s bv.r matches 0 run function bivio:pianeti/aurelia/parti
execute if score @s bv.r matches 1 run function bivio:pianeti/telaria/parti
execute if score @s bv.r matches 2 run function bivio:pianeti/fari/parti
execute if score @s bv.r matches 3 run function bivio:pianeti/cinerea/parti
execute if score @s bv.r matches 4 run function bivio:pianeti/vetta/parti
execute if score @s bv.r matches 5 run function bivio:pianeti/inchiostro/parti
