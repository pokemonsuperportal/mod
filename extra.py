# --- riscrittura del multiverso, missioni del tiranno, pianeta di casa ---
TELA = "bivio:tela"
j(D/"dimension/tela.json", {"type": "minecraft:overworld", "generator": {"type": "minecraft:flat", "settings": {"biome": "minecraft:the_void", "layers": [], "features": False, "lakes": False, "structure_overrides": []}}})
def no(nome, testo): return dlg(nome, "Non ancora", "gray", testo, "minecraft:barrier", [CHIUDI], True)

dlg("menu", "Il Bivio del Multiverso", "gold", "La tua storia.", "incursions:world_heart",
    [("Apri il diario", 8, "aqua"), ("Il mio regno", 33, "dark_green"), ("Riscrivi il multiverso", 40, "light_purple"), ("Alleanze", 10, "green"), CHIUDI], True)

# carta bianca: sbloccata da chi ha finito la via di Loki, o dal tiranno che ha vinto il patto
canvas = dlg("tela", "Carta bianca", "light_purple", "Questo universo è vuoto. Decidi tu cosa esiste. Mentre sei qui sei in modalità creativa.", "minecraft:nether_star",
    [("Terra: prato", 41, "green"), ("Terra: sabbia", 42, "yellow"), ("Terra: neve", 43, "white"), ("Fai nascere una città", 44, "aqua"), ("Fai crescere una foresta", 45, "dark_green"),
     ("Porta la vita", 46, "gold"), ("Cancella tutto", 48, "red"), ("Torna a casa", 47, "gray"), CHIUDI], True)
f("extra/apri", f"""
execute unless entity @s[tag=bv.scrittore] run return run {no("no_tela", "Il cuore non ti obbedisce ancora. Finisci la tua storia.")}
execute in {TELA} run forceload add -48 -48 48 48
tag @s add bv.tela
gamemode creative @s
execute unless dimension {TELA} in {TELA} run tp @s 0 2 -44 0 0
scoreboard players set @s bv.w 40
""")
f("extra/base", "execute unless score #tela bv.g matches 1 run fill -48 0 -48 48 0 48 minecraft:white_concrete\nscoreboard players set #tela bv.g 1")
for n, m in (("prato","grass_block"), ("sabbia","sand"), ("neve","snow_block")):
    f("extra/terra_"+n, f"fill -48 -1 -48 48 -1 48 minecraft:stone\nfill -48 0 -48 48 0 48 minecraft:{m}")
f("extra/citta", "\n".join(citta("smooth_stone","white_concrete","quartz_pillar","spruce")))
bosco = []
for x in range(-42, 43, 12):
    for z in range(-42, 43, 12):
        h, a, b = random.randrange(5, 9), x+random.randrange(-3,4), z+random.randrange(-3,4)
        bosco += [fill((a-2,h-1,b-2),(a+2,h+1,b+2),"oak_leaves[persistent=true]","keep"), fill((a,1,b),(a,h,b),"oak_log")]
f("extra/bosco", "\n".join(bosco))
f("extra/vita", "\n".join(["summon minecraft:villager %d 1 %d {PersistenceRequired:1b}" % (random.randrange(-30,31), random.randrange(-6,7)) for _ in range(12)]
  + ["summon minecraft:%s %d 1 %d" % (a, random.randrange(-30,31), random.randrange(-30,31)) for a in ("cow","sheep","horse","cat","allay")*2]))
f("extra/cancella", "\n".join([fill((-48,y,-48),(48,y+2,48),"air") for y in range(1,46,3)] + ["kill @e[type=!minecraft:player,distance=0..,x=-48,y=0,z=-48,dx=96,dy=48,dz=96]"]))

# missioni del tiranno
regno = lambda n, testo, azioni: dlg(n, "Il mio regno", "dark_green", testo, "minecraft:netherite_helmet", azioni + [CHIUDI], True)
f("extra/regno", "\n".join(["execute unless score @s bv.via matches 1 run return run " + no("no_regno", "Qui comanda solo chi porta la maschera."),
  "execute if score @s bv.k matches 0 if score @s bv.s matches ..4 run " + regno("regno_0", "Prima missione: prendi i cinque Sigilli nei labirinti dei regni.", [("Vai a Battle World", 4, "gold")]),
  "execute if score @s bv.k matches 0 if score @s bv.s matches 5.. run scoreboard players set @s bv.k 1",
  "execute if score @s bv.k matches 1 run " + regno("regno_1", "Seconda missione: il Re del Cielo non si inchina. Affrontalo nella piazza della capitale.", [("Vai a Battle World", 4, "gold")]),
  "execute if score @s bv.k matches 2 run " + regno("regno_2", "Terza missione: i ribelli marciano sulla capitale. Difendi la tua piazza.", [("Vai a Battle World", 4, "gold")]),
  "execute if score @s bv.k matches 3 run " + regno("regno_3", "Battle World è tuo. Come vuoi governare?", [("Con la pace: guardiani di ferro", 34, "aqua"), ("Con la paura: pattuglie armate", 35, "red")])]))
f("extra/re", 'scoreboard players set #re bv.g 1\nsummon minecraft:vindicator 0 160 -10 {Tags:["bv.re"],PersistenceRequired:1b,Glowing:1b,CustomName:"Il Re del Cielo",CustomNameVisible:1b,attributes:[{id:"minecraft:max_health",base:250},{id:"minecraft:scale",base:1.6}],Health:250f}\nsummon minecraft:lightning_bolt 6 160 -10\ntitle @s title {text:"Il Re del Cielo",color:"yellow"}')
f("extra/rivolta", "scoreboard players set #rivolta bv.g 1\n" + "\n".join('summon minecraft:pillager %d 160 %d {Tags:["bv.rib"],PersistenceRequired:1b,CustomName:"Ribelle"}' % (x, z) for x in (-9,-3,3,9) for z in (-18,-8))
  + '\ntitle @s title {text:"La rivolta",color:"red"}')
f("extra/decreto_pace", "\n".join("summon minecraft:iron_golem %d 160 %d {PersistenceRequired:1b}" % p for p in ((-10,-4),(10,-4),(0,18))) + '\ntellraw @a {text:"Decreto: la capitale è protetta.",color:"aqua"}')
f("extra/decreto_paura", "\n".join('summon minecraft:vindicator %d 160 %d {PersistenceRequired:1b,CustomName:"Guardia del Sovrano"}' % p for p in ((-10,-4),(10,-4),(0,18))) + '\ntellraw @a {text:"Decreto: nessuno alza più la voce.",color:"red"}')

f("extra/comando", """
execute if score @s bivio matches 32 if score @s bv.via matches 1.. run function bivio:extra/casa
execute if score @s bivio matches 33 run function bivio:extra/regno
execute if score @s bivio matches 34 if score @s bv.k matches 3 in bivio:battleworld run function bivio:extra/decreto_pace
execute if score @s bivio matches 35 if score @s bv.k matches 3 in bivio:battleworld run function bivio:extra/decreto_paura
execute if score @s bivio matches 34..35 if score @s bv.k matches 3 run scoreboard players set @s bv.k 4
execute if score @s bivio matches 40 run function bivio:extra/apri
execute if score @s bivio matches 41 if entity @s[tag=bv.scrittore] if dimension bivio:tela run function bivio:extra/terra_prato
execute if score @s bivio matches 42 if entity @s[tag=bv.scrittore] if dimension bivio:tela run function bivio:extra/terra_sabbia
execute if score @s bivio matches 43 if entity @s[tag=bv.scrittore] if dimension bivio:tela run function bivio:extra/terra_neve
execute if score @s bivio matches 44 if entity @s[tag=bv.scrittore] if dimension bivio:tela run function bivio:extra/citta
execute if score @s bivio matches 45 if entity @s[tag=bv.scrittore] if dimension bivio:tela run function bivio:extra/bosco
execute if score @s bivio matches 46 if entity @s[tag=bv.scrittore] if dimension bivio:tela run function bivio:extra/vita
execute if score @s bivio matches 48 if entity @s[tag=bv.scrittore] if dimension bivio:tela run function bivio:extra/cancella
execute if score @s bivio matches 47 if dimension bivio:tela in minecraft:overworld run function bivio:extra/a_casa
""")
f("extra/a_casa", "tp @s 0 200 0\neffect give @s minecraft:slow_falling 90 0 true")
f("extra/casa", "\n".join(f"execute if dimension bivio:{p['id']} run spawnpoint @s 0 1 -34" for p in P)
  + '\ntitle @s actionbar {text:"Ora vivi qui: se muori, rinasci in questo mondo.",color:"green"}')
f("extra/giocatore", f"""
execute unless score @s bv.k matches 0.. run scoreboard players set @s bv.k 0
execute unless score @s bv.s matches 0.. run scoreboard players set @s bv.s 0
execute if score @s bv.f matches 6.. run tag @s add bv.scrittore
execute if score #erede bv.g matches 3 if score @s bv.via matches 1 if entity @s[tag=bv.patto] run tag @s add bv.scrittore
execute if score @s bv.w matches 1.. run scoreboard players remove @s bv.w 1
execute if score @s bv.w matches 1 if dimension {TELA} run function bivio:extra/base
execute if score @s bv.w matches 1 if dimension {TELA} run {canvas}
execute if entity @s[tag=bv.tela] unless dimension {TELA} run gamemode survival @s
execute if entity @s[tag=bv.tela] unless dimension {TELA} run tag @s remove bv.tela
execute if score @s bv.via matches 1 if score @s bv.k matches 1 if dimension bivio:battleworld unless score #re bv.g matches 1 positioned 0 160 -10 if entity @s[distance=..20] run function bivio:extra/re
execute if score @s bv.k matches 1 if score #re bv.g matches 1 if dimension bivio:battleworld positioned 0 160 -10 if entity @s[distance=..20] unless entity @e[tag=bv.re,distance=..60] run scoreboard players set @s bv.k 2
execute if score @s bv.via matches 1 if score @s bv.k matches 2 if dimension bivio:battleworld unless score #rivolta bv.g matches 1 positioned 0 160 -12 if entity @s[distance=..20] run function bivio:extra/rivolta
execute if score @s bv.k matches 2 if score #rivolta bv.g matches 1 if dimension bivio:battleworld positioned 0 160 -12 if entity @s[distance=..20] unless entity @e[tag=bv.rib,distance=..80] run scoreboard players set @s bv.k 3
""")
# "Vivi qui" nel messaggio di arrivo di ogni pianeta
for p in P:
    q = D/"dialog"/("arrivo_%s.json" % p["id"]); o = json.loads(q.read_text(encoding="utf-8"))
    o["actions"].insert(0, {"label": {"text": "Vivi qui", "color": "green"}, "width": 260, "action": {"type": "minecraft:run_command", "command": "trigger bivio set 32"}})
    j(q, o)
