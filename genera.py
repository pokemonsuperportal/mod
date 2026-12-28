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

j(R/"data/minecraft/tags/function/load.json", {"values": ["bivio:carica"]})
j(R/"data/minecraft/tags/function/tick.json", {"values": ["bivio:tick"]})
f("carica", """
scoreboard objectives add bivio trigger
scoreboard objectives add bv.via dummy
scoreboard objectives add bv.m dummy
scoreboard objectives add bv.t dummy
scoreboard objectives add bv.fuga dummy
scoreboard objectives add bv.g dummy
""")
f("tick", "execute as @a at @s run function bivio:giocatore")
f("giocatore", """
scoreboard players enable @s bivio
execute unless score @s bv.via matches 0.. run scoreboard players set @s bv.via 0
execute if score @s bv.via matches 0 unless entity @s[tag=bv.avviso] if items entity @s container.* incursions:world_heart run function bivio:avviso
execute if score @s bivio matches 1.. run function bivio:comando
execute if score @s bv.via matches 1 unless items entity @s armor.head infinitystones:doom_mask run function bivio:maschera
execute if score @s bv.t matches 1.. run function bivio:scena/tick
execute if score @s bv.m matches 1..4 if dimension bivio:archivio run function bivio:archivio/tick
execute if score @s bv.fuga matches 1.. run function bivio:fuga/tick
""")
f("avviso", "tag @s add bv.avviso\n" + dice("ATTENTO: questa scelta cambierà il gioco.", "red") + "\n"
  + bottone("Tieni il cuore: diventa il tiranno", 1, "dark_green") + "\n"
  + bottone("Salva il multiverso: cerca Loki", 2, "gold") + "\nplaysound minecraft:entity.wither.spawn master @s ~ ~ ~ 0.6 0.7")
f("comando", """
execute if score @s bivio matches 1 if score @s bv.via matches 0 if entity @s[tag=bv.avviso] run function bivio:via/tiranno
execute if score @s bivio matches 2 if score @s bv.via matches 0 if entity @s[tag=bv.avviso] run function bivio:via/custode
execute if score @s bivio matches 3 if score @s bv.m matches 1 if dimension bivio:archivio run function bivio:archivio/accetta
execute if score @s bivio matches 4 if score @s bv.via matches 1..2 run function bivio:mondo/vai
scoreboard players set @s bivio 0
""")
f("maschera", 'item replace entity @s armor.head with infinitystones:doom_mask[enchantments={"minecraft:binding_curse":1}]')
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
f("archivio/dialogo", "tag @s add bv.parlato\n" + dice("Loki: Il cuore resta qui. Qualcosa sta divorando il mio Archivio. Fermalo, e ti dirò cosa sta arrivando.", "green")
  + "\n" + bottone("Accetto la missione", 3, "green"))
f("archivio/accetta", 'scoreboard players set @s bv.m 2\nsummon infinitystones:ebony_maw 0 101 52 {PersistenceRequired:1b,Tags:["bv.boss"]}\n'
  + dice("Loki: È nella sala, dietro di te.", "green"))
f("archivio/vinto", "scoreboard players set @s bv.m 5\nplaysound minecraft:ui.toast.challenge_complete master @s\n"
  + dice("Loki: Gli universi stanno per scontrarsi. Hai tre giorni per trovare un modo di salvarli, o di fuggire.", "green")
  + "\n" + bottone("Parti per Battle World", 4, "gold") + "\nschedule function bivio:incursioni 72000t")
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
         f"fill {cx-r} 160 {cz-r} {cx+r} 175 {cz+r} minecraft:air"]
    c += [f"fill {cx+a} 160 {cz+b} {cx+d} 166 {cz+e} minecraft:{m}" for a,b,d,e in ((-r,-r,r,-r),(-r,r,r,r),(-r,-r,-r,r),(r,-r,r,r))]
    for sx in (-r, r-4):
        for sz in (-r, r-4):
            c += [f"fill {cx+sx} 160 {cz+sz} {cx+sx+4} 172 {cz+sz+4} minecraft:{m} hollow", f"setblock {cx+sx+2} 173 {cz+sz+2} minecraft:{deco}"]
    c += [f"fill {cx-2} 160 {cz-r} {cx+2} 164 {cz-r} minecraft:air",
          f"fill {cx-7} 160 {cz-2} {cx+7} 170 {cz+12} minecraft:{m} hollow", f"fill {cx-1} 160 {cz-2} {cx+1} 163 {cz-2} minecraft:air"]
    return c
def sotterraneo(cx, cz, m):
    return [f"fill {cx-9} 150 {cz-9} {cx+9} 158 {cz+9} minecraft:{m} hollow", f"fill {cx-6} 151 {cz+5} {cx-6} 159 {cz+5} minecraft:ladder[facing=east]",
            f"fill {cx-7} 151 {cz+5} {cx-7} 158 {cz+5} minecraft:{m}",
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
luoghi.append(("capitale", 0, 0, cap))
lavori = []
for k, (nome, cx, cz, cmds) in enumerate(luoghi):
    f("mondo/" + nome, "\n".join(cmds))
    f("mondo/lavoro_" + nome, f"execute in bivio:battleworld run function bivio:mondo/{nome}")
    lavori.append(f"execute in bivio:battleworld run forceload add {cx-32} {cz-32} {cx+32} {cz+76}")
    lavori.append(f"schedule function bivio:mondo/lavoro_{nome} {10+k*3}s")
f("mondo/costruisci", "scoreboard players set #mondo bv.g 1\n" + "\n".join(lavori))
f("mondo/vai", """
execute unless score #mondo bv.g matches 1 run function bivio:mondo/costruisci
execute in bivio:battleworld run tp @s 0 200 -20
effect give @s minecraft:slow_falling 40 0 true
effect give @s minecraft:resistance 40 4 true
title @s title {text:"BATTLE WORLD",color:"dark_green"}
playsound bivio:musica.battleworld master @s ~ ~ ~ 1
""" + "\n".join(dice(f"Regno di {n}: x {x}, z {z}", "gray") for n, x, z, _ in luoghi[:5])
  + '\nexecute if score @s bv.via matches 1 run tellraw @s {text:"Sei il sovrano. Sottometti i cinque regni.",color:"dark_green"}')

# --- fuga di 5 minuti (per il finale) ---
f("fuga/avvia", "scoreboard players set @s bv.fuga 6000")
f("fuga/tick", """
scoreboard players remove @s bv.fuga 1
scoreboard players operation #s bv.g = @s bv.fuga
scoreboard players set #20 bv.g 20
scoreboard players operation #s bv.g /= #20 bv.g
title @s actionbar [{text:"Scappa! Secondi: ",color:"red"},{score:{name:"#s",objective:"bv.g"}}]
execute if score @s bv.fuga matches 0 in bivio:battleworld run tp @s 22 160 18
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
