"""Rigenera storia (.mcfunction), mondi, texture e musiche. Uso: python genera.py (le musiche richiedono ffmpeg)."""
import json, math, random, struct, subprocess, wave, zlib
from pathlib import Path
R = Path(__file__).parent / "src/main/resources"
D = R / "data/bivio"; A = R / "assets/bivio"
random.seed(7)

def f(nome, testo):
    p = D / "function" / (nome + ".mcfunction"); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(l.strip() for l in testo.strip().splitlines()) + "\n", encoding="utf-8")
def j(p, o):
    p.parent.mkdir(parents=True, exist_ok=True); p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")
def dice(testo, colore="white"):
    return 'tellraw @s {text:"%s",color:"%s"}' % (testo, colore)
def bottone(testo, n, colore):
    return 'tellraw @s {text:"[%s]",color:"%s",click_event:{action:"run_command",command:"/trigger bivio set %d"}}' % (testo, colore, n)


# --- pop-up (finestre di dialogo di Minecraft) ---
def dlg(nome, titolo, colore, testo, icona, azioni, chiudi=False):
    j(D/"dialog"/(nome+".json"), {"type": "minecraft:multi_action", "title": {"text": titolo, "color": colore, "bold": True},
      "body": [{"type": "minecraft:item", "item": {"id": icona}}, {"type": "minecraft:plain_message", "width": 320, "contents": {"text": testo}}],
      "actions": [{"label": {"text": a, "color": c}, "width": 260, "action": {"type": "minecraft:run_command", "command": "trigger bivio set %d" % n}} for a, n, c in azioni],
      "columns": 1, "pause": False, "can_close_with_escape": chiudi})
    return "dialog show @s bivio:" + nome
CHIUDI = ("Chiudi", 9, "gray")
j(R/"data/minecraft/tags/function/load.json", {"values": ["bivio:carica"]})
j(R/"data/minecraft/tags/function/tick.json", {"values": ["bivio:tick"]})
f("carica", """
scoreboard objectives add bivio trigger
scoreboard objectives add bv.via dummy
scoreboard objectives add bv.m dummy
scoreboard objectives add bv.t dummy
scoreboard objectives add bv.fuga dummy
scoreboard objectives add bv.g dummy
scoreboard objectives add bv.f dummy
scoreboard objectives add bv.s dummy
scoreboard objectives add bv.c dummy
scoreboard objectives add bv.d deathCount
scoreboard objectives add bv.v dummy
scoreboard objectives add bv.k dummy
scoreboard objectives add bv.w dummy
scoreboard objectives add bv.p4 dummy
scoreboard objectives add bv.p5 dummy
scoreboard objectives add bv.n dummy
scoreboard objectives add bv.r dummy
scoreboard objectives add bv.p0 dummy
scoreboard objectives add bv.p1 dummy
scoreboard objectives add bv.p2 dummy
scoreboard objectives add bv.p3 dummy
""")
f("tick", "execute as @a at @s run function bivio:giocatore\nfunction bivio:pianeti/traffico")
f("giocatore", """
scoreboard players enable @s bivio
execute unless score @s bv.via matches 0.. run scoreboard players set @s bv.via 0
execute if score @s bv.via matches 0 unless entity @s[tag=bv.avviso] if items entity @s container.* incursions:world_heart run function bivio:avviso
function bivio:extra/giocatore
function bivio:pianeti/giocatore
execute if score @s bivio matches 1.. run function bivio:comando
execute if score @s bv.via matches 1 unless items entity @s armor.head infinitystones:doom_mask run function bivio:maschera
execute if score @s bv.t matches 1.. run function bivio:scena/tick
execute if score @s bv.m matches 1..4 if dimension bivio:archivio run function bivio:archivio/tick
execute if score @s bv.fuga matches 1.. run function bivio:fuga/tick
execute if score @s bv.via matches 2 if score @s bv.m matches 5 if dimension bivio:battleworld run function bivio:finale/tick
execute if score @s bv.f matches 5 if dimension bivio:archivio positioned 0 102 65 if entity @s[distance=..3] run function bivio:finale/altare
execute if dimension bivio:archivio run tag @s remove bv.perso
execute unless entity @e[tag=bv.loki,distance=..10] run tag @s remove bv.parlato
execute if dimension bivio:battleworld if score @s bv.via matches 1..2 run function bivio:dungeon/tick
function bivio:multi/tick
execute if score @s bv.m matches 1..2 unless score @s bv.t matches 1.. unless dimension bivio:archivio unless entity @s[tag=bv.perso] run function bivio:archivio/perso
""")
f("avviso", "tag @s add bv.avviso\n" + dlg("avviso", "ATTENTO", "red", "Questa scelta cambierà il gioco. Non potrai tornare indietro.\n\nQuale strada prendi?", "incursions:world_heart",
  [("Tieni il cuore: diventa il tiranno", 1, "dark_green"), ("Salva il multiverso: cerca Loki", 2, "gold")]) + "\nplaysound minecraft:entity.wither.spawn master @s ~ ~ ~ 0.6 0.7")
f("comando", """
execute if score @s bivio matches 1 if score @s bv.via matches 0 if entity @s[tag=bv.avviso] run function bivio:via/tiranno
execute if score @s bivio matches 2 if score @s bv.via matches 0 if entity @s[tag=bv.avviso] run function bivio:via/custode
execute if score @s bivio matches 3 if score @s bv.m matches 1 if dimension bivio:archivio run function bivio:archivio/accetta
execute if score @s bivio matches 4 if score @s bv.via matches 1..2 run function bivio:mondo/vai
execute if score @s bivio matches 5 if score @s bv.m matches 1..2 run function bivio:archivio/entra
execute if score @s bivio matches 5 if score @s bv.f matches 5 run function bivio:finale/ritorno
execute if score @s bivio matches 6..7 if score @s bv.f matches 6 run function bivio:finale/scelta
execute if score @s bivio matches 8 run function bivio:diario
execute if score @s bivio matches 10..15 run function bivio:multi/comando
execute if score @s bivio matches 32..48 run function bivio:extra/comando
scoreboard players set @s bivio 0
""")
f("maschera", 'execute if items entity @s armor.head * run function bivio:salva_elmo\nitem replace entity @s armor.head with infinitystones:doom_mask[enchantments={"minecraft:binding_curse":1}]')
f("via/tiranno", "scoreboard players set @s bv.via 1\nfunction bivio:maschera\nfunction bivio:scena/inizio\n"
  + dice("La maschera si chiude sul tuo volto. Non si toglie più.", "dark_green") + "\n" + bottone("Vai a Battle World", 4, "dark_green"))
f("via/custode", "scoreboard players set @s bv.via 2\nscoreboard players set @s bv.m 1\nfunction bivio:archivio/prepara\nfunction bivio:scena/inizio")

# --- cutscene: due pianeti di cubi che si scontrano ---
for nome, x, blocchi in (("a", -12, ["grass_block", "water", "stone"]), ("b", 12, ["red_sandstone", "magma_block", "blackstone"])):
    righe = []
    for i in range(70):
        y = 1 - 2 * (i + .5) / 70; r = math.sqrt(1 - y * y); a = i * 2.39996
        tx, ty, tz = 3 * r * math.cos(a), 3 * y, 3 * r * math.sin(a)
        righe.append('summon minecraft:block_display ~%d ~ ~18 {Tags:["bv.scena","bv.p%s"],teleport_duration:2,block_state:{Name:"minecraft:%s"},'
                     'transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[1.3f,1.3f,1.3f],translation:[%.2ff,%.2ff,%.2ff]}}'
                     % (x, nome, random.choice(blocchi), tx - .65, ty - .65, tz - .65))
    f("scena/pianeta_" + nome, "\n".join(righe))
f("scena/inizio", """
execute if entity @s[gamemode=creative] run tag @s add bv.creativa
summon minecraft:marker ~ ~ ~ {Tags:["bv.ritorno"]}
gamemode spectator @s
tp @s ~ 250 ~ 0 0
execute at @s run function bivio:scena/pianeta_a
execute at @s run function bivio:scena/pianeta_b
playsound bivio:musica.collisione master @s ~ ~ ~ 1
title @s title {text:"INCURSIONE",color:"red"}
scoreboard players set @s bv.t 160
""")
f("scena/tick", """
scoreboard players remove @s bv.t 1
execute if score @s bv.t matches 40.. as @e[tag=bv.pa] at @s run tp @s ~0.075 ~ ~
execute if score @s bv.t matches 40.. as @e[tag=bv.pb] at @s run tp @s ~-0.075 ~ ~
execute if score @s bv.t matches 40 at @s run particle minecraft:explosion_emitter ~ ~ ~18 3 3 3 0 20 force
execute if score @s bv.t matches 40 run playsound minecraft:entity.generic.explode master @s ~ ~ ~ 2 0.5
execute if score @s bv.t matches 40 run kill @e[tag=bv.scena]
execute if score @s bv.t matches 40 run title @s title {text:"I mondi si sono toccati"}
execute if score @s bv.t matches 0 run function bivio:scena/fine
""")
f("scena/fine", """
tp @s @e[type=minecraft:marker,tag=bv.ritorno,limit=1,sort=nearest]
execute at @s run kill @e[type=minecraft:marker,tag=bv.ritorno,limit=1,sort=nearest]
gamemode survival @s[tag=!bv.creativa]
gamemode creative @s[tag=bv.creativa]
tag @s remove bv.creativa
execute if score @s bv.via matches 2 run function bivio:archivio/entra
""")

# --- Archivio del Tempo: missione di Loki ---
j(D/"dimension/archivio.json", {"type": "minecraft:overworld", "generator": {"type": "minecraft:flat",
    "settings": {"layers": [], "biome": "minecraft:the_void", "structure_overrides": [], "features": False, "lakes": False}}})
f("archivio/prepara", "execute in bivio:archivio run forceload add -16 -16 16 96\nschedule function bivio:archivio/avvia_lavori 3s")
f("archivio/avvia_lavori", "execute unless score #archivio bv.g matches 1 in bivio:archivio run function bivio:archivio/costruisci")
stanze = ["scoreboard players set #archivio bv.g 1"]
for z1, z2 in ((0, 22), (44, 68)):
    stanze += [f"fill -8 100 {z1} 8 109 {z2} minecraft:polished_deepslate hollow", f"fill -6 100 {z1+2} 6 100 {z2-2} minecraft:waxed_cut_copper"]
    stanze += [f"setblock {x} 104 {z} minecraft:sea_lantern" for x in (-7, 7) for z in range(z1 + 4, z2, 6)]
stanze += ["fill -1 101 22 1 103 22 minecraft:iron_bars", "fill -1 101 44 1 103 44 minecraft:air"]
# sala sospesa: piattaforme da saltare
stanze += [f"fill {x-1} 100 {z} {x+1} 100 {z+1} minecraft:purpur_block" for x, z in ((0,23),(2,27),(-1,31),(-3,35),(0,39),(0,42))]
stanze += ["fill -2 101 64 2 101 66 minecraft:gold_block", "setblock 0 102 65 minecraft:end_rod",
           'summon infinitystones:loki 0 102 63 {NoAI:1b,Invulnerable:1b,PersistenceRequired:1b,Tags:["bv.loki"]}',
           "summon bivio:sentinella -4 101 62 {PersistenceRequired:1b}", "summon bivio:sentinella 4 101 62 {PersistenceRequired:1b}"]
stanze += [f'summon minecraft:husk {x} 101 16 {{PersistenceRequired:1b,Tags:["bv.a1"]}}' for x in (-4, -1, 2, 5)]
f("archivio/costruisci", "\n".join(stanze))
f("archivio/entra", "execute in bivio:archivio run tp @s 0 101 3 0 0\n" + dice("Archivio del Tempo. Sconfiggi i custodi corrotti, poi attraversa il vuoto.", "gold")
  + "\nplaysound bivio:musica.archivio master @s ~ ~ ~ 1")
f("archivio/tick", """
execute if score @s bv.m matches 1.. unless entity @e[tag=bv.a1,distance=..40] positioned 0 101 22 if entity @s[distance=..8] run fill -1 101 22 1 103 22 minecraft:air
execute positioned ~ ~ ~ if entity @s[y=60,dy=30] run tp @s 0 101 19
execute if score @s bv.m matches 1 unless entity @s[tag=bv.parlato] if entity @e[tag=bv.loki,distance=..6] run function bivio:archivio/dialogo
execute if score @s bv.m matches 2 unless entity @e[tag=bv.boss,distance=..60] run function bivio:archivio/vinto
""")
f("archivio/dialogo", "tag @s add bv.parlato\n" + dlg("loki", "Loki", "green", "Il cuore resta qui. Qualcosa sta divorando il mio Archivio.\n\nFermalo, e ti dirò cosa sta arrivando.", "minecraft:clock",
  [("Accetto la missione", 3, "green"), ("Non ancora", 9, "gray")], True))
f("archivio/accetta", 'scoreboard players set @s bv.m 2\nsummon infinitystones:ebony_maw 0 101 52 {PersistenceRequired:1b,Tags:["bv.boss"]}\n'
  + dlg("caccia", "Loki", "green", "È nella sala, dietro di te. Non farlo arrivare all'altare.", "minecraft:iron_sword", [CHIUDI], True))
f("archivio/vinto", "scoreboard players set @s bv.m 5\nplaysound minecraft:ui.toast.challenge_complete master @s\n"
  + dlg("vinto", "Missione compiuta", "gold", "Gli universi stanno per scontrarsi. Hai tre giorni per trovare un modo di salvarli, o di fuggire.", "minecraft:clock", [("Parti per Battle World", 4, "gold")]) + "\nschedule function bivio:incursioni 72000t")
f("incursioni", 'tellraw @a {text:"I tre giorni sono finiti: le incursioni iniziano.",color:"red"}\n# aggiungi qui il comando /incursion di Incursions (cercalo col TAB)')

# --- Battle World: 5 regni, capitale, arena, dungeon ---
biomi = ["badlands", "snowy_plains", "dark_forest", "desert", "swamp"]
clima = [(0.8,-0.8), (-0.8,0), (0,0.8), (0.8,0), (0,-0.2)]
j(D/"dimension/battleworld.json", {"type": "minecraft:overworld", "generator": {"type": "minecraft:noise", "settings": "minecraft:overworld",
  "biome_source": {"type": "minecraft:multi_noise", "biomes": [{"biome": "minecraft:" + b, "parameters": {"temperature": t, "humidity": h,
  "continentalness": 0.3, "erosion": 0, "weirdness": 0, "depth": 0, "offset": 0}} for b, (t, h) in zip(biomi, clima)]}}})
regni = [("cenere","polished_blackstone_bricks","magma_block","infinitystones:hela"), ("brina","packed_ice","blue_ice","infinitystones:laufey"),
         ("radici","mossy_stone_bricks","moss_block","infinitystones:proxima_midnight"), ("sabbie","cut_sandstone","gold_block","infinitystones:ronan"),
         ("abisso","deepslate_tiles","crying_obsidian","infinitystones:cull_obsidian")]
def fortezza(cx, cz, m, deco, r):
    c = [f"fill {cx-r} 159 {cz-r} {cx+r} 159 {cz+r} minecraft:{m}",
         f"fill {cx-r} 160 {cz-r} {cx+r} 167 {cz+r} minecraft:air",
         f"fill {cx-r} 168 {cz-r} {cx+r} 175 {cz+r} minecraft:air"]
    c += [f"fill {cx+a} 160 {cz+b} {cx+d} 166 {cz+e} minecraft:{m}" for a,b,d,e in ((-r,-r,r,-r),(-r,r,r,r),(-r,-r,-r,r),(r,-r,r,r))]
    for sx in (-r, r-4):
        for sz in (-r, r-4):
            c += [f"fill {cx+sx} 160 {cz+sz} {cx+sx+4} 172 {cz+sz+4} minecraft:{m} hollow", f"setblock {cx+sx+2} 173 {cz+sz+2} minecraft:{deco}"]
    c += [f"fill {cx-2} 160 {cz-r} {cx+2} 164 {cz-r} minecraft:air",
          f"fill {cx-7} 160 {cz-2} {cx+7} 170 {cz+12} minecraft:{m} hollow", f"fill {cx-1} 160 {cz-2} {cx+1} 163 {cz-2} minecraft:air"]
    return c
def sotterraneo(cx, cz, m):
    return [f"fill {cx-9} 150 {cz-9} {cx+9} 158 {cz+9} minecraft:{m} hollow", f"fill {cx-7} 151 {cz+5} {cx-7} 159 {cz+5} minecraft:{m}",
            f"fill {cx-6} 151 {cz+5} {cx-6} 159 {cz+5} minecraft:ladder[facing=east]",
            *[f'setblock {cx+x} 151 {cz} minecraft:spawner{{SpawnData:{{entity:{{id:"minecraft:{e}"}}}}}}' for x, e in ((-4,"zombie"),(4,"skeleton"))],
            f'setblock {cx} 151 {cz+7} minecraft:chest{{LootTable:"minecraft:chests/stronghold_corridor"}}',
            f"setblock {cx} 155 {cz} minecraft:soul_lantern[hanging=false]"]
luoghi = []
for i, (nome, m, deco, boss) in enumerate(regni):
    a = i * 2 * math.pi / 5; cx, cz = round(500*math.cos(a)), round(500*math.sin(a))
    luoghi.append((nome, cx, cz, fortezza(cx, cz, m, deco, 20) + sotterraneo(cx, cz+4, m) +
        [f'summon {boss} {cx} 161 {cz+6} {{PersistenceRequired:1b}}']))
cap = fortezza(0, 0, "quartz_bricks", "beacon", 30)
for x in (-20, 14):
    for z in (-22, -12):
        cap += [f"fill {x} 160 {z} {x+6} 165 {z+6} minecraft:bricks hollow", f"fill {x+3} 160 {z} {x+3} 161 {z} minecraft:air"]
cap += ["fill -16 159 40 16 159 72 minecraft:smooth_sandstone", "fill -16 160 40 16 165 72 minecraft:stone_bricks hollow",
        "fill -15 165 41 15 165 71 minecraft:air", "fill -2 160 40 2 163 40 minecraft:air",
        "fill 20 160 16 25 164 21 minecraft:iron_bars hollow"]
cap += [f"summon minecraft:villager {x} 160 {z}" for x, z in ((-8,-15),(8,-15),(0,-8),(-12,6),(12,6))]
cap += ["fill -2 160 30 2 164 30 minecraft:air", "fill -2 159 31 2 159 39 minecraft:smooth_sandstone"]
luoghi.append(("capitale", 0, 0, cap))
lavori = []
for k, (nome, cx, cz, cmds) in enumerate(luoghi):
    f("mondo/" + nome, "\n".join(cmds))
    f("mondo/lavoro_" + nome, f"execute in bivio:battleworld run function bivio:mondo/{nome}")
    lavori.append(f"execute in bivio:battleworld run forceload add {cx-32} {cz-32} {cx+32} {cz+76}")
    lavori.append(f"schedule function bivio:mondo/lavoro_{nome} {3 if nome == "capitale" else 6+k*3}s")
f("mondo/costruisci", "scoreboard players set #mondo bv.g 1\n" + "\n".join(lavori))
f("mondo/vai", """
execute unless score #mondo bv.g matches 1 run function bivio:mondo/costruisci
execute in bivio:battleworld run tp @s 0 200 -20
effect give @s minecraft:slow_falling 40 0 true
effect give @s minecraft:resistance 40 4 true
title @s title {text:"BATTLE WORLD",color:"dark_green"}
playsound bivio:musica.battleworld master @s ~ ~ ~ 1
""" + "\n".join(dice(f"Regno di {n}: x {x}, z {z}", "gray") for n, x, z, _ in luoghi[:5])
   + "\n"
  + "execute if score @s bv.via matches 1 run " + dlg("arrivo_tiranno", "Sei il sovrano", "dark_green", "Cinque regni non ti riconoscono. Scendi nei loro labirinti e prendi i cinque Sigilli.\n\nPremi G per il diario.", "minecraft:netherite_helmet", [CHIUDI], True)
  + "\nexecute if score @s bv.via matches 2 run " + dlg("arrivo_custode", "Battle World", "gold", "L'arena è a sud della capitale. Nei labirinti dei regni trovi Sigilli e tesori.\n\nPremi G per il diario.", "minecraft:compass", [CHIUDI], True))


# --- labirinti dei regni ---
j(D/"loot_table/tesoro.json", {"type": "minecraft:chest", "pools": [{"rolls": 5, "entries": [{"type": "minecraft:item", "name": n, "weight": w} for n, w in
  (("minecraft:golden_apple", 4), ("minecraft:diamond", 4), ("minecraft:arrow", 8), ("minecraft:cooked_beef", 8), ("minecraft:ender_pearl", 3),
   ("infinitystones:vibranium_ingot", 2), ("infinitystones:uru_ingot", 1))]}]})
guardiani = {"cenere": ("piglin_brute", "Il Fonditore", "IsImmuneToZombification:1b,"), "brina": ("stray", "La Regina Muta", ""),
             "radici": ("ravager", "La Bestia Radice", ""), "sabbie": ("husk", "Il Re Vuoto", ""), "abisso": ("vindicator", "Il Carceriere", "")}
tick = []
for i, (nome, m, deco, boss) in enumerate(regni):
    a = i * 2 * math.pi / 5; cx, cz = round(500*math.cos(a)), round(500*math.sin(a))
    ox, oz = cx - 14, cz - 10
    c = [f"fill {ox} 130 {oz} {ox+28} 135 {oz+28} minecraft:{m}"]
    def aria(x1, z1, x2, z2): c.append(f"fill {ox+x1} 131 {oz+z1} {ox+x2} 134 {oz+z2} minecraft:air")
    pila, visti, gradi = [(1, 1)], {(1, 1)}, {}
    while pila:
        u, v = pila[-1]
        vic = [(u+a, v+b) for a, b in ((1,0),(-1,0),(0,1),(0,-1)) if 0 <= u+a < 7 and 0 <= v+b < 7 and (u+a, v+b) not in visti]
        if not vic: pila.pop(); continue
        p, q = random.choice(vic); visti.add((p, q)); pila.append((p, q))
        gradi[(u, v)] = gradi.get((u, v), 0) + 1; gradi[(p, q)] = gradi.get((p, q), 0) + 1
        aria(4*min(u,p)+1, 4*min(v,q)+1, 4*max(u,p)+3, 4*max(v,q)+3)
    ciechi = sorted(k for k, g in gradi.items() if g == 1 and k != (1, 1)); random.shuffle(ciechi)
    for n, (u, v) in enumerate(ciechi):
        x, z = ox + 4*u + 2, oz + 4*v + 2
        if n % 3 == 0: c.append(f'setblock {x} 131 {z} minecraft:chest{{LootTable:"bivio:tesoro"}}')
        elif n % 3 == 1: c.append(f'setblock {x} 131 {z} minecraft:spawner{{SpawnData:{{entity:{{id:"minecraft:{random.choice(["zombie","skeleton","spider"])}"}}}}}}')
        else: c += [f"setblock {x} 130 {z} minecraft:magma_block", f"setblock {x+1} 132 {z+1} minecraft:cobweb"]
    for u in range(0, 7, 2):
        for v in range(0, 7, 2): c.append(f"setblock {ox+4*u+2} 134 {oz+4*v+2} minecraft:soul_lantern[hanging=true]")
    # sala del guardiano, a est
    zc = oz + 4*random.randrange(1, 6) + 2
    c += [f"fill {ox+28} 130 {zc-6} {ox+40} 138 {zc+6} minecraft:{m} hollow", f"fill {ox+28} 131 {zc-1} {ox+28} 133 {zc+1} minecraft:air"]
    c += [f"setblock {ox+x} 131 {zc+z} minecraft:{deco}" for x in (31, 37) for z in (-4, 4)]
    c += [f"setblock {ox+x} 137 {zc} minecraft:sea_lantern" for x in (31, 37)]
    # scala dalla stanza della fortezza
    c += [f"fill {cx-9} 131 {cz-4} {cx-9} 151 {cz-4} minecraft:{m}", f"fill {cx-8} 131 {cz-4} {cx-8} 151 {cz-4} minecraft:ladder[facing=east]"]
    f("dungeon/" + nome, "\n".join(c))
    f("mondo/lavoro_" + nome, f"execute in bivio:battleworld run function bivio:mondo/{nome}\nexecute in bivio:battleworld run function bivio:dungeon/{nome}")
    mob, titolo, extra = guardiani[nome]; gx = ox + 34
    tick += [f"execute if score #{nome} bv.g matches 1 positioned {gx} 131 {zc} if entity @s[distance=..6] unless entity @e[tag=bv.g_{nome}] run function bivio:dungeon/vinto_{nome}",
             f"execute unless score #{nome} bv.g matches 1.. positioned {gx} 131 {zc} if entity @s[distance=..6] run function bivio:dungeon/sveglia_{nome}"]
    f("dungeon/sveglia_" + nome, f"""
    scoreboard players set #{nome} bv.g 1
    summon minecraft:{mob} {gx+2} 131 {zc} {{{extra}Tags:["bv.g_{nome}"],PersistenceRequired:1b,CustomName:"{titolo}",CustomNameVisible:1b,attributes:[{{id:"minecraft:max_health",base:160}},{{id:"minecraft:scale",base:1.3}}],Health:160f}}
    title @s title {{text:"{titolo}",color:"red"}}
    playsound bivio:musica.finale master @s ~ ~ ~ 0.8""")
    f("dungeon/vinto_" + nome, f"""
    scoreboard players set #{nome} bv.g 2
    scoreboard players add @a[distance=..20] bv.s 1
    give @s minecraft:echo_shard[custom_name={{text:"Sigillo di {nome.capitalize()}",color:"gold",italic:false}},enchantment_glint_override=true]
    playsound minecraft:ui.toast.challenge_complete master @s
    """ + dlg("sigillo_"+nome, "Sigillo di " + nome.capitalize(), "gold", titolo + " è caduto. Il regno ora ti riconosce.\n\nApri il diario con G per vedere quanti Sigilli hai.", "minecraft:echo_shard", [CHIUDI], True))
f("dungeon/tick", "\n".join(tick))

# --- diario (tasto G) ---
dove = "\n".join(f"{n.capitalize()}: x {x}, z {z}" for n, x, z, _ in luoghi[:5])
righe = []
for n in range(6):
    stato = "Battle World è tutto tuo." if n == 5 else "Sigilli: %d su 5" % n
    cmd = dlg("diario_%d" % n, "Diario", "aqua", stato + "\n\n" + dove + "\n\nI labirinti sono sotto le fortezze: scendi dalla scala.", "minecraft:writable_book", [("Vai a Battle World", 4, "gold"), CHIUDI], True)
    righe.append(f"execute if score @s bv.s matches {n} run {cmd}")
f("diario", "execute unless score @s bv.s matches 0.. run scoreboard players set @s bv.s 0\n" + "\n".join(righe))
dlg("menu", "Il Bivio del Multiverso", "gold", "La tua storia.", "incursions:world_heart", [("Apri il diario", 8, "aqua"), CHIUDI], True)
j(R/"data/minecraft/tags/dialog/quick_actions.json", {"values": ["bivio:menu"]})

# --- fuga di 5 minuti (per il finale) ---
f("fuga/avvia", "scoreboard players set @s bv.fuga 6000")
f("fuga/tick", """
scoreboard players remove @s bv.fuga 1
scoreboard players operation #s bv.g = @s bv.fuga
scoreboard players set #20 bv.g 20
scoreboard players operation #s bv.g /= #20 bv.g
title @s actionbar [{text:"Scappa! Secondi: ",color:"red"},{score:{name:"#s",objective:"bv.g"}}]
scoreboard players operation #c bv.g = @s bv.fuga
scoreboard players operation #c bv.g %= #20 bv.g
execute if score #c bv.g matches 0 run function bivio:finale/crollo
execute if score @s bv.fuga matches 0 run function bivio:finale/preso
execute if dimension bivio:battleworld if entity @s[x=-3,y=159,z=-86,dx=6,dy=4,dz=6] run function bivio:finale/fuggito
""")

# --- texture ---
def png(p, px):
    h, w = len(px), len(px[0]); raw = b"".join(b"\0" + bytes(v for c in r for v in c) for r in px)
    b = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b"\x89PNG\r\n\x1a\n" + b(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) + b(b"IDAT", zlib.compress(raw)) + b(b"IEND", b""))
px = [[(0,0,0,255)] * 64 for _ in range(64)]
for y in range(64):
    for x in range(64):
        c = (176,124,58) if y < 16 else (38,58,66) if y < 40 else (210,170,80)
        if y < 16 and 32 <= x < 48: c = (240,220,140)
        if y < 16 and x >= 48: c = (90,240,220)
        if y >= 40 and x >= 16: c = (150,230,235)
        if 16 <= y < 40 and (y % 6 == 0): c = (176,124,58)
        d = random.randint(-12, 12); px[y][x] = tuple(max(0, min(255, v + d)) for v in c) + (255,)
png(A/"textures/entity/sentinella.png", px)
j(A/"lang/it_it.json", {"entity.bivio.sentinella": "Sentinella del Tempo"})

# --- musiche originali sintetizzate ---
def musica(nome, accordi, passo, battito):
    sr = 22050; out = []
    for acc in accordi * 3:
        for n in range(int(sr * passo)):
            t = n / sr; env = min(1, t * 4, (passo - t) * 4)
            v = sum(math.sin(2*math.pi*fr*t) for fr in acc) / len(acc) * .5
            nota = acc[int(t * 4) % len(acc)] * 2
            v += .15 * math.sin(2*math.pi*nota*t) * math.exp(-8 * (t % .25))
            if battito: v += .5 * math.sin(2*math.pi*55*t) * math.exp(-12 * (t % .5))
            out.append(int(max(-1, min(1, v * env)) * 28000))
    tmp = Path(nome + ".wav")
    with wave.open(str(tmp), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(struct.pack("<%dh" % len(out), *out))
    (A/"sounds").mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp), "-c:a", "libvorbis", str(A/"sounds"/(nome+".ogg"))], check=True)
    tmp.unlink()
musica("archivio", [(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7),(164.8,207.7,246.9)], 2.5, False)
musica("battleworld", [(146.8,174.6,220),(116.5,146.8,174.6),(130.8,164.8,196),(110,138.6,164.8)], 2.0, True)
musica("collisione", [(73.4,77.8,110),(69.3,103.8,146.8)], 1.4, True)
j(A/"sounds.json", {"musica."+n: {"sounds": [{"name": "bivio:"+n, "stream": True}]} for n in ("archivio","battleworld","collisione")})

# --- scontro finale (via di Loki) ---
def sovrano(vita):
    return ('summon minecraft:wither_skeleton 0 160 62 {Tags:["bv.sovrano"],PersistenceRequired:1b,CustomName:"Il Sovrano di Ferro",CustomNameVisible:1b,'
            'attributes:[{id:"minecraft:max_health",base:%d},{id:"minecraft:attack_damage",base:9},{id:"minecraft:scale",base:1.4}],Health:%df,'
            'equipment:{head:{id:"minecraft:netherite_helmet"},chest:{id:"minecraft:netherite_chestplate"},mainhand:{id:"minecraft:netherite_sword"}}}' % (vita, vita))
f("archivio/perso", "tag @s add bv.perso\n" + bottone("Torna nell'Archivio", 5, "gold"))
f("finale/tick", """
execute unless score @s bv.f matches 0.. run scoreboard players set @s bv.f 0
execute if score @s bv.f matches 0 positioned 0 160 56 if entity @s[distance=..14] run function bivio:finale/primo
execute if score @s bv.f matches 1 store result score #vita bv.g run data get entity @e[tag=bv.sovrano,limit=1] Health
execute if score @s bv.f matches 1 if entity @e[tag=bv.sovrano] if score #vita bv.g matches ..150 run function bivio:finale/sacrificio
execute if score @s bv.f matches 3 positioned 0 160 56 if entity @s[distance=..14] run function bivio:finale/ondata
execute if score @s bv.f matches 4 positioned 0 160 56 if entity @s[distance=..30] unless entity @e[tag=bv.alleato] unless entity @e[tag=bv.sovrano] run function bivio:finale/duello
execute if score @s bv.f matches 7 positioned 0 160 56 if entity @s[distance=..30] unless entity @e[tag=bv.sovrano] run function bivio:finale/vittoria
""")
f("finale/primo", "scoreboard players set @s bv.f 1\n" + sovrano(400) + """
title @s title {text:"Il Sovrano di Ferro",color:"dark_red"}
playsound bivio:musica.finale master @s ~ ~ ~ 1""")
nord = ["fill -2 159 -80 2 159 -31 minecraft:polished_blackstone", "fill -4 159 -87 4 159 -79 minecraft:crying_obsidian",
        "fill -3 160 -86 -3 164 -86 minecraft:sea_lantern", "fill 3 160 -86 3 164 -86 minecraft:sea_lantern", "fill -3 165 -86 3 165 -86 minecraft:sea_lantern"]
f("finale/uscita", "forceload add -16 -96 16 -32\n" + "\n".join(nord))
f("finale/sacrificio", """
scoreboard players set @s bv.f 2
kill @e[tag=bv.sovrano]
function bivio:finale/uscita
function bivio:fuga/avvia
title @s title {text:"Il sacrificio è iniziato",color:"red"}
title @s subtitle {text:"Non puoi fermarlo: raggiungi il portale a nord"}
playsound minecraft:entity.wither.death master @s ~ ~ ~ 1 0.6
""")
f("finale/crollo", """
execute at @s run particle minecraft:explosion_emitter ~4 ~2 ~-3 3 1 3 0 2
execute at @s run playsound minecraft:entity.generic.explode master @s ~ ~ ~ 0.6 0.7
execute at @s run particle minecraft:ash ~ ~6 ~ 8 3 8 0 400
""")
f("finale/fuggito", "scoreboard players set @s bv.fuga 0\nscoreboard players set @s bv.f 3\ntp @s 0 160 -20\n"
  + dlg("fuggito", "Sei fuggito", "gold", "Il sacrificio è compiuto e Battle World è sua. Torna nell'arena quando sei pronto.", "minecraft:ender_pearl", [CHIUDI], True))
f("finale/preso", "scoreboard players set @s bv.f 3\ntp @s 22 161 18\n"
  + dlg("preso", "Prigioniero", "red", "Ti hanno chiuso in cella. Tra poco apriranno: l'arena ti aspetta.", "minecraft:iron_bars", [CHIUDI], True) + "\nschedule function bivio:finale/apri 30s")
f("finale/apri", "execute in bivio:battleworld run fill 20 161 17 20 162 20 minecraft:air")
ond = ['summon minecraft:vindicator %d 160 66 {Tags:["bv.alleato"],PersistenceRequired:1b,CustomName:"%s"}' % (x, n)
       for x, n in ((-6,"L'amico che ti tradisce"),(0,"Il vecchio alleato"),(6,"La compagna perduta"))]
ond += ['summon minecraft:evoker 0 160 69 {Tags:["bv.alleato"],PersistenceRequired:1b,CustomName:"Il consigliere"}']
f("finale/ondata", "scoreboard players set @s bv.f 4\n" + "\n".join(ond) + "\n" + dice("Quelli che ti aiutavano ora combattono per lui.", "red"))
f("finale/duello", "scoreboard players set @s bv.f 7\n" + sovrano(500) + "\ntitle @s title {text:\"Ora è mortale\",color:\"gold\"}\nplaysound bivio:musica.finale master @s ~ ~ ~ 1")
f("finale/vittoria", "scoreboard players set @s bv.f 5\ngive @s incursions:world_heart\nplaysound minecraft:ui.toast.challenge_complete master @s\n"
  + dlg("vittoria", "Il cuore è tuo", "gold", "Il Sovrano di Ferro è caduto. Riporta il cuore all'altare.", "incursions:world_heart", [("Torna all'Archivio", 5, "gold")]))
f("finale/ritorno", "kill @e[tag=bv.loki]\nfunction bivio:archivio/entra\nexecute in bivio:archivio run tp @s 0 101 52\n" + dice("Loki non c'è più. Resta solo l'altare.", "gray"))
f("finale/altare", "execute unless items entity @s container.* incursions:world_heart run return 0\nclear @s incursions:world_heart 1\nscoreboard players set @s bv.f 6\n"
  + "title @s title {text:\"Il multiverso respira\"}\n" + dlg("altare", "La tua ultima scelta", "aqua", "Il cuore è al suo posto. Dove vuoi vivere?", "minecraft:end_crystal", [("Torna a casa", 6, "aqua"), ("Resta a Battle World", 7, "green")]))
f("finale/scelta", """
execute if score @s bivio matches 6 in minecraft:overworld run tp @s 0 200 0
execute if score @s bivio matches 6 run effect give @s minecraft:slow_falling 90 0 true
execute if score @s bivio matches 7 run function bivio:mondo/vai
scoreboard players set @s bv.f 8
""")
musica("finale", [(110,130.8,164.8),(87.3,110,130.8),(98,123.5,146.8),(82.4,103.8,123.5)], 1.6, True)
j(A/"sounds.json", {"musica."+n: {"sounds": [{"name": "bivio:"+n, "stream": True}]} for n in ("archivio","battleworld","collisione","finale")})

# --- multiplayer: alleanza, sfida, patto ---
f("salva_elmo", """
summon minecraft:item ~ ~ ~ {Tags:["bv.elmo"],Item:{id:"minecraft:stone",count:1}}
item replace entity @e[type=minecraft:item,tag=bv.elmo,limit=1,sort=nearest] contents from entity @s armor.head
tag @e[type=minecraft:item,tag=bv.elmo] remove bv.elmo
""")
j(R/"data/minecraft/tags/dialog/quick_actions.json", {"values": ["bivio:menu"]})
dlg("menu", "Il Bivio del Multiverso", "gold", "La tua storia.", "incursions:world_heart", [("Apri il diario", 8, "aqua"), ("Alleanze", 10, "green"), CHIUDI], True)
f("multi/comando", """
execute if score @s bivio matches 10 if score @s bv.via matches 1 run function bivio:multi/invita
execute if score @s bivio matches 10 if entity @s[tag=bv.rivale] run """ + dlg("rivale", "Sei il suo rivale", "aqua", "Puoi crescere con i Sigilli e batterlo (ne servono almeno 3), oppure proporre un patto per salvare tutto.", "minecraft:shield", [("Proponi il patto", 13, "green"), CHIUDI], True) + """
execute if score @s bivio matches 11 if entity @s[tag=bv.invitato] run """ + dlg("conferma", "Sei sicuro?", "red", "La maschera crescerà poco a poco e non potrai più toglierla. Prima togli tutta l'armatura.", "minecraft:leather_chestplate", [("Sì, lo aiuto", 15, "dark_green"), ("No", 12, "aqua")]) + """
execute if score @s bivio matches 12 if entity @s[tag=bv.invitato] run function bivio:multi/rifiuta
execute if score @s bivio matches 13 if entity @s[tag=bv.rivale] as @a if score @s bv.via matches 1 run """ + dlg("patto", "Una proposta", "green", "Il tuo rivale propone un patto: affrontare insieme ciò che custodisce il potere del cuore.", "minecraft:totem_of_undying", [("Accetto il patto", 14, "green"), ("Rifiuto", 9, "red")], True) + """
execute if score @s bivio matches 14 if score @s bv.via matches 1 if entity @a[tag=bv.rivale] run function bivio:multi/patto
execute if score @s bivio matches 15 if entity @s[tag=bv.invitato] run function bivio:multi/aiuta
""")
f("multi/invita", "execute as @a unless score @s bv.via matches 1 unless score @s bv.c matches 1.. run function bivio:multi/invitato")
f("multi/invitato", "tag @s add bv.invitato\n" + dlg("invito", "Il tiranno ti chiama", "dark_green", "Vuole che tu governi al suo fianco. Cosa rispondi?", "minecraft:netherite_helmet", [("Lo aiuto", 11, "dark_green"), ("Mi oppongo", 12, "aqua")]))
f("multi/rifiuta", "tag @s remove bv.invitato\ntag @s add bv.rivale\nfunction bivio:mondo/vai")
f("multi/aiuta", """
execute if items entity @s armor.* * run return run """ + dlg("armatura", "Prima spogliati", "red", "Togli tutta l'armatura, poi fatti richiamare dal tiranno.", "minecraft:armor_stand", [CHIUDI], True) + """
tag @s remove bv.invitato
tag @s remove bv.rivale
scoreboard players set @s bv.c 1
""")
pezzo = lambda slot, oggetto: f'execute unless items entity @s armor.{slot} * run item replace entity @s armor.{slot} with minecraft:{oggetto}[dyed_color=2375214,unbreakable={{}},enchantments={{"minecraft:binding_curse":1}}]'
f("multi/passo_1", pezzo("feet", "leather_boots") + "\nplaysound minecraft:item.armor.equip_netherite master @s")
f("multi/passo_2", pezzo("legs", "leather_leggings") + "\nplaysound minecraft:item.armor.equip_netherite master @s")
f("multi/passo_3", pezzo("chest", "leather_chestplate") + "\nplaysound minecraft:entity.wither.ambient master @s")
f("multi/passo_4", 'scoreboard players set @s bv.via 1\nfunction bivio:maschera\ntitle @s title {text:"La maschera è tua",color:"dark_green"}\nplaysound minecraft:entity.ender_dragon.growl master @s ~ ~ ~ 1 0.6')
f("multi/trasforma", """
scoreboard players add @s bv.c 1
particle minecraft:witch ~ ~1.6 ~ 0.3 0.3 0.3 0 2
execute if score @s bv.c matches 100 run function bivio:multi/passo_1
execute if score @s bv.c matches 400 run function bivio:multi/passo_2
execute if score @s bv.c matches 800 run function bivio:multi/passo_3
execute if score @s bv.c matches 1200 run function bivio:multi/passo_4
""")
f("multi/tick", """
execute if score @s bv.c matches 1..1199 run function bivio:multi/trasforma
execute if entity @s[tag=bv.rivale] if score @s bv.s matches 1.. run effect give @s minecraft:health_boost 15 1 true
execute if entity @s[tag=bv.rivale] if score @s bv.s matches 3.. run effect give @s minecraft:strength 15 0 true
execute if score @s bv.d matches 1.. if score @s bv.via matches 1 if entity @a[tag=bv.rivale,distance=..16,scores={bv.s=3..}] run function bivio:multi/deposto
execute if score @s bv.d matches 1.. run scoreboard players set @s bv.d 0
execute if score #erede bv.g matches 1 if entity @s[tag=bv.patto] if dimension bivio:battleworld positioned 0 160 56 if entity @s[distance=..14] run function bivio:multi/erede
execute if score #erede bv.g matches 2 if entity @s[tag=bv.patto] if dimension bivio:battleworld positioned 0 160 56 if entity @s[distance=..24] unless entity @e[tag=bv.erede] run function bivio:multi/vinto
""")
f("multi/deposto", "scoreboard players set @s bv.via 3\nclear @s infinitystones:doom_mask\ntellraw @a [{selector:\"@s\"},{text:\" è stato deposto: la maschera si è spezzata.\",color:\"gold\"}]")
f("multi/patto", "tag @s add bv.patto\ntag @a[tag=bv.rivale] add bv.patto\nscoreboard players set #erede bv.g 1\nexecute as @a[tag=bv.patto] run "
  + dlg("alleati", "Patto stretto", "green", "Andate insieme nell'arena, a sud della capitale. L'Erede Corrotto non cederà il potere.", "minecraft:totem_of_undying", [("Vai a Battle World", 4, "gold"), CHIUDI], True))
f("multi/erede", """
scoreboard players set #erede bv.g 2
summon minecraft:evoker 0 160 64 {Tags:["bv.erede"],PersistenceRequired:1b,Glowing:1b,CustomName:"L'Erede Corrotto",CustomNameVisible:1b,attributes:[{id:"minecraft:max_health",base:350},{id:"minecraft:scale",base:0.8}],Health:350f}
title @a[tag=bv.patto] title {text:"L'Erede Corrotto",color:"light_purple"}
execute as @a[tag=bv.patto] at @s run playsound bivio:musica.finale master @s
""")
f("multi/vinto", "scoreboard players set #erede bv.g 3\nexecute as @a[tag=bv.patto] run "
  + dlg("potere", "Il potere torna libero", "gold", "L'Erede è sconfitto. Il Sovrano può ora riscrivere il multiverso: la riscrittura arriverà con il prossimo aggiornamento.", "minecraft:nether_star", [CHIUDI], True))

exec((Path(__file__).parent/"pianeti.py").read_text(encoding="utf-8"))
exec((Path(__file__).parent/"extra.py").read_text(encoding="utf-8"))
