scoreboard players set #sabbie bv.g 2
scoreboard players add @a[distance=..20] bv.s 1
give @s minecraft:echo_shard[custom_name={text:"Sigillo di Sabbie",color:"gold",italic:false},enchantment_glint_override=true]
playsound minecraft:ui.toast.challenge_complete master @s
dialog show @s bivio:sigillo_sabbie
