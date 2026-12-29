# --- pianeti: quattro mondi con una storia (eseguito da genera.py) ---
def fill(a, b, m, modo=""): return "fill %d %d %d %d %d %d minecraft:%s %s" % (*a, *b, m, modo)
def blocco(x, y, z, m): return f"setblock {x} {y} {z} minecraft:{m}"

def casa(x, z, muro, angolo, tetto, rovina=0.0):
    """casa 9x9 con finestre, tetto a scalini e interni; porta verso z minore"""
    c = [fill((x,0,z), (x+8,0,z+8), "spruce_planks"), fill((x,1,z), (x+8,5,z+8), muro, "hollow"), fill((x+1,1,z+1), (x+7,4,z+7), "air")]
    c += [fill((x+a,1,z+b), (x+a,5,z+b), angolo) for a in (0,8) for b in (0,8)]
    c += [fill((x+a,2,z+3), (x+a,3,z+5), "glass") for a in (0,8)] + [fill((x+3,2,z+8), (x+5,3,z+8), "glass"), fill((x+4,1,z), (x+4,2,z), "air")]
    for i in range(5):
        c += [fill((x-1+i,6+i,z-1), (x-1+i,6+i,z+9), tetto+"_stairs[facing=east]"), fill((x+9-i,6+i,z-1), (x+9-i,6+i,z+9), tetto+"_stairs[facing=west]")]
        if i < 4: c += [fill((x+i,6+i,z+b), (x+8-i,6+i,z+b), muro) for b in (0,8)]
    c += [fill((x+4,10,z-1), (x+4,10,z+9), tetto+"_planks" if tetto in ("spruce","dark_oak","oak") else muro)]
    c += [blocco(x+1,1,z+7,"red_bed[facing=west,part=head]"), blocco(x+2,1,z+7,"red_bed[facing=west,part=foot]"), fill((x+7,1,z+5), (x+7,3,z+7), "bookshelf"),
          blocco(x+6,1,z+2,"crafting_table"), blocco(x+1,1,z+1,"barrel"), blocco(x+4,4,z+4,"lantern[hanging=true]"), blocco(x+4,5,z+4,muro)]
    if rovina:
        c += [blocco(x+random.randrange(9), random.randrange(2,11), z+random.randrange(9), "air") for _ in range(int(140*rovina))]
    return c

def citta(via, muro, angolo, tetto, rovina=0.0):
    c = [fill((-3,0,-40), (3,0,40), via), fill((-40,0,-3), (40,0,3), via)]
    for x in (-26,-15,7,18):
        for z in (-26,9): c += casa(x, z, muro, angolo, tetto, rovina)
    for p in (-34,-22,-10,10,22,34):
        for x, z in ((p,4), (4,p)):
            c += [fill((x,1,z), (x,3,z), "dark_oak_fence"), blocco(x,4,z,"lantern")]
    return c

def monumento_aurelia():
    c = [fill((-5,1,20), (5,1,30), "polished_andesite")]
    for i, (r, y1, y2) in enumerate(((4,2,12), (3,13,22), (2,23,30))):
        c += [fill((-r,y1,25-r), (r,y2,25+r), "iron_block" if i == 2 else "light_blue_stained_glass", "hollow")]
    return c + [fill((0,31,25), (0,38,25), "iron_bars"), blocco(0,39,25,"redstone_block")]
def monumento_telaria():
    c = []
    for x, z in ((-30,30), (30,30), (-30,-30), (30,-30), (0,30)):
        c += [fill((x-1,1,z-1), (x+1,20,z+1), "dark_oak_log"), fill((x-5,18,z-5), (x+5,22,z+5), "dark_oak_leaves[persistent=true]", "keep")]
    c += [fill((-30,14,30), (30,14,30), "white_wool"), fill((-30,15,30), (30,15,30), "cobweb")]
    c += [blocco(random.randrange(-38,39), random.randrange(3,12), random.randrange(-38,39), "cobweb") for _ in range(160)]
    return c
def monumento_fari():
    c = casa(-4, 22, "white_concrete", "blue_concrete", "spruce")
    for x in (-12,12):
        for z in (20,36):
            c += [fill((x-1,1,z-1), (x+1,14,z+1), "quartz_bricks"), blocco(x,15,z,"sea_lantern")]
    return c + [fill((-2,-5,24), (2,-1,29), "stone_bricks", "hollow"), fill((-1,-4,25), (1,-2,28), "air"), blocco(2,0,28,"air"), fill((1,-4,28), (1,0,28), "ladder[facing=west]"),
                blocco(0,-4,27,"cartography_table")]
def monumento_cinerea():
    c = [fill((-6,1,20), (6,1,32), "blackstone")]
    c += [fill((x,2,z), (x,random.randrange(4,14),z), "basalt") for x in (-6,0,6) for z in (20,32)]
    return c + [blocco(0,2,26,"soul_campfire")]

P = [
 dict(id="aurelia", nome="Aurelia", sotto="La città che non dorme più", bioma="plains", suolo="grass_block",
      stile=("smooth_stone","light_gray_concrete","iron_block","oak"), mon=monumento_aurelia, alias="Tu, l'Inventore", colore=10070709,
      arrivo="Le luci sono spente. Sul tavolo di una casa c'è ancora la cena.",
      parla="Sono te, in un mondo dove ho costruito invece di combattere. Le mie macchine si sono rivoltate. Spegnile e ti presto il mio cannone.",
      ricordi=["Diario di un bambino: oggi la torre ha cantato e tutte le lampade si sono spente insieme.",
               "Nota in officina: ho dato loro il compito di proteggerci. Hanno deciso che il pericolo eravamo noi.",
               "Lettera: ci nascondiamo nelle cantine. Se leggi, accendi la torre."],
      nemici=[("infinitystones:ultron_sentry","Macchina ribelle",4)], premio="incursions:world_cannon",
      fine="La torre si riaccende. Il cannone è tuo: quando vuoi, lo facciamo.", cura=[fill((-1,23,25),(1,29,25),"sea_lantern"), blocco(0,39,25,"beacon")]),
 dict(id="telaria", nome="Telaria", sotto="Il mondo appeso a un filo", bioma="dark_forest", suolo="moss_block",
      stile=("mossy_cobblestone","spruce_planks","dark_oak_log","dark_oak"), mon=monumento_telaria, alias="Tu, il Tessitore", colore=5931946,
      arrivo="Fili bianchi legano ogni tetto. Qualcosa li fa vibrare da molto lontano.",
      parla="Qui teniamo insieme il pianeta con le nostre reti. La Madre della Tela le sta mangiando. Aiutami e ti insegno ad arrampicarti senza paura.",
      ricordi=["Avviso al mercato: chi tocca un filo maestro ripara il tratto prima di sera.",
               "Disegno: due persone uguali che tessono insieme. Sotto c'è scritto maestro.",
               "Ultima voce del guardiano: la Madre era piccola. L'abbiamo nutrita noi."],
      nemici=[("minecraft:cave_spider","Figlio della Tela",5), ("minecraft:spider","La Madre della Tela",1)], premio="minecraft:elytra",
      fine="Le reti tornano salde e il cielo si libera. Hai il mantello del Tessitore.", cura=[fill((-40,3,-40),(40,11,0),"air","replace minecraft:cobweb"), fill((-40,3,1),(40,11,40),"air","replace minecraft:cobweb")]),
 dict(id="fari", nome="Quattro Fari", sotto="La casa dei Pionieri", bioma="meadow", suolo="grass_block",
      stile=("polished_diorite","white_concrete","quartz_pillar","spruce"), mon=monumento_fari, alias="Tu, il Custode dei Fari", colore=3368652,
      arrivo="Quattro torri spente circondano una casa. La porta è aperta, nessuno risponde.",
      parla="I quattro Pionieri sono stati rapiti dal Sovrano di Ferro. La mappa è nella cantina della casa, ma i suoi soldati la sorvegliano.",
      ricordi=["Lavagna: se le quattro torri si spengono, qualcuno venga a cercarci.",
               "Registrazione: non aprite. Il Sovrano dice di voler salvare un mondo solo, il suo.",
               "Biglietto sul frigo: torniamo per cena. La data è di un anno fa."],
      nemici=[("minecraft:vindicator","Soldato di Ferro",5)], premio="minecraft:filled_map",
      fine="Hai la mappa. Porta all'arena di Battle World: là aspetta il Sovrano.", cura=[blocco(x,16,z,"beacon") for x in (-12,12) for z in (20,36)]),
 dict(id="cinerea", nome="Cinerea", sotto="Il mondo dove hai perso", bioma="basalt_deltas", suolo="gray_concrete_powder",
      stile=("blackstone","cracked_stone_bricks","basalt","dark_oak"), mon=monumento_cinerea, alias="L'Altro Te", colore=2236962,
      arrivo="Cenere fino alle caviglie. Sulle porte qualcuno ha scritto il tuo nome.",
      parla="Ho preso il cuore e ho scelto solo per me. Guarda cosa è rimasto. Non ti lascerò tornare indietro a fare meglio.",
      ricordi=["Muro graffiato: ci aveva promesso che avrebbe salvato tutti.",
               "Elenco di nomi, tutti cancellati tranne uno: il tuo.",
               "Seme in un barattolo, con un biglietto: piantami quando lui non c'è più."],
      nemici=[("minecraft:zombie","L'Altro Te",1)], premio="minecraft:totem_of_undying",
      fine="Pianti il seme. Dove c'era cenere torna un prato.", cura=[fill((-6,0,18),(6,0,34),"grass_block"), blocco(0,2,26,"air"), blocco(0,2,26,"cherry_sapling")]),
]
def grattacielo(x, z, h, muro, vetro):
    c = [fill((x,1,z), (x+8,h,z+8), muro, "hollow")]
    for y in range(3, h-1, 4):
        c += [fill((x+1,y,z+b), (x+7,y+1,z+b), vetro) for b in (0,8)] + [fill((x+b,y,z+1), (x+b,y+1,z+7), vetro) for b in (0,8)]
        c += [fill((x+1,y+2,z+1), (x+7,y+2,z+7), "smooth_stone"), blocco(x+4,y+1,z+4,"lantern[hanging=true]")]
    return c + [fill((x+4,1,z), (x+4,2,z), "air"), fill((x+4,h+1,z+4), (x+4,h+5,z+4), "iron_bars"), blocco(x+4,h+6,z+4,"sea_lantern")]
def skyline(muro, vetro):
    c = []
    for x in (-44,36):
        for z in (-40,-22,6,26): c += grattacielo(x, z, random.randrange(18,36), muro, vetro)
    return c
def monumento_vetta():
    c = skyline("white_concrete", "light_blue_stained_glass") + grattacielo(-4, 24, 40, "iron_block", "cyan_stained_glass")
    return c + [fill((-9,0,12), (9,0,22), "polished_andesite"), blocco(-7,1,20,"beacon"), blocco(7,1,20,"beacon")]
def monumento_inchiostro():
    c = skyline("white_concrete", "magenta_stained_glass")
    for i, col in enumerate(("pink","magenta","purple","blue","light_blue","cyan","white")):
        c += [fill((-12+i,1,26), (-12+i,14-i,26), col+"_stained_glass"), fill((12-i,1,26), (12-i,14-i,26), col+"_stained_glass"), fill((-12+i,15-i,26), (12-i,15-i,26), col+"_stained_glass")]
    return c
P += [
 dict(id="vetta", nome="Terra-Vetta", sotto="La città dei difensori", bioma="plains", suolo="grass_block",
      stile=("smooth_quartz","light_gray_concrete","quartz_pillar","spruce"), mon=monumento_vetta, alias="Tu, il Difensore", colore=2050204,
      arrivo="Grattacieli, sirene, gente che guarda il cielo. Gli eroi si stanno radunando.",
      parla="Qui sono uno di loro. Un portale sta riversando invasori in piazza: combattiamo insieme.",
      ricordi=["Giornale: i difensori litigano ancora, la città trattiene il fiato.", "Messaggio: se il cielo si apre, raduno alla torre di ferro.", "Scritta di un bambino: grazie di essere tornati."],
      nemici=[("infinitystones:chitauri_soldier","Invasore",6)], premio="infinitystones:vibranium_shield",
      fine="Il portale si chiude e la città festeggia.", cura=[blocco(0,47,28,"beacon")]),
 dict(id="inchiostro", nome="Terra-Inchiostro", sotto="Il mondo dipinto", bioma="cherry_grove", suolo="pink_concrete_powder",
      stile=("white_concrete","pink_concrete","purple_concrete","dark_oak"), mon=monumento_inchiostro, alias="Tu, il Pittore", colore=16729514,
      arrivo="I colori colano dai muri e cambiano mentre li guardi.",
      parla="Questo mondo si dipinge da solo. Le Macchie cancellano tutto ciò che toccano. Fermale.",
      ricordi=["Schizzo: il primo giorno il cielo era solo bianco.", "Appunto: ogni abitante ha scelto il proprio colore.", "Ultima riga: se sbiadisco, ridipingimi."],
      nemici=[("minecraft:enderman","La Macchia",4)], premio="minecraft:spyglass",
      fine="I colori tornano pieni.", cura=[fill((-12,16,26),(12,16,26),"sea_lantern")]),
]
j(D/"loot_table/testa.json", {"pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": "minecraft:player_head",
  "functions": [{"function": "minecraft:fill_player_head", "entity": "this"}]}]}]})
RICORDI = [(-22,1,-19), (11,1,16), (22,1,-19)]

mappa = [("%s: %s" % (p["nome"], p["sotto"]), 17+i, "aqua") for i, p in enumerate(P)]
dlg("mappa", "Mappa dei mondi", "aqua", "Ogni mondo ha vissuto una storia. Scegli dove andare.", "minecraft:recovery_compass", mappa + [("Torna a Battle World", 4, "gold"), CHIUDI], True)
dlg("menu", "Il Bivio del Multiverso", "gold", "La tua storia.", "incursions:world_heart", [("Apri il diario", 8, "aqua"), ("Alleanze", 10, "green"), CHIUDI], True)

tick_g = ["execute if score @s bivio matches 16 if score @s bv.via matches 1.. run dialog show @s bivio:mappa"]
per_tick = []
for i, p in enumerate(P):
    k, s_ = p["id"], "bv.p%d" % i
    dim = "bivio:" + k
    j(D/"dimension"/(k+".json"), {"type": "minecraft:overworld", "generator": {"type": "minecraft:flat", "settings": {"biome": "minecraft:"+p["bioma"],
      "layers": [{"block": "minecraft:bedrock", "height": 1}, {"block": "minecraft:stone", "height": 60}, {"block": "minecraft:dirt", "height": 3},
                 {"block": "minecraft:"+p["suolo"], "height": 1}], "features": False, "lakes": False, "structure_overrides": []}}})
    opere = citta(*p["stile"], rovina=0.45 if k == "cinerea" else 0.0) + p["mon"]()
    opere += [f"setblock {x} {y} {z} minecraft:lectern" for x, y, z in RICORDI]
    opere += ['summon minecraft:mannequin 0 1 12 {Tags:["bv.var"],Invulnerable:1b,immovable:1b,CustomName:"%s",CustomNameVisible:1b,'
              'equipment:{chest:{id:"minecraft:leather_chestplate",components:{"minecraft:dyed_color":%d}},legs:{id:"minecraft:leather_leggings",components:{"minecraft:dyed_color":%d}}}}' % (p["alias"], p["colore"], p["colore"])]
    def pezzo(x, y, z, m, sx, sy, sz):
        return ('summon minecraft:block_display %d 1 %d {Tags:["bv.auto"],teleport_duration:2,block_state:{Name:"minecraft:%s"},transformation:{left_rotation:[0f,0f,0f,1f],'
                'right_rotation:[0f,0f,0f,1f],translation:[%.2ff,%.2ff,%.2ff],scale:[%.2ff,%.2ff,%.2ff]}}' % (x, z, m, sx/-2, y, sz/-2, sx, sy, sz))
    for x, z, col in ((-2,-25,"red"), (2,-5,"yellow"), (-2,15,"blue"), (2,30,"lime")):
        opere += [pezzo(x,.3,z,col+"_concrete",1.6,.6,2.8), pezzo(x,.9,z,"light_blue_stained_glass",1.4,.6,1.4)]
        opere += ['summon minecraft:block_display %d 1 %d {Tags:["bv.auto"],teleport_duration:2,block_state:{Name:"minecraft:black_concrete"},transformation:{left_rotation:[0f,0f,0f,1f],'
                  'right_rotation:[0f,0f,0f,1f],translation:[%.2ff,0f,%.2ff],scale:[0.3f,0.5f,0.5f]}}' % (x, z, a, b) for a in (-.95,.65) for b in (-1.1,.6)]
    if k != "cinerea":
        opere += ['summon minecraft:villager %d 1 %d {Tags:["bv.civ"],PersistenceRequired:1b}' % (random.choice((-1,1))*random.randrange(5,30), random.randrange(-6,8)) for _ in range(14)]
        opere += ["summon minecraft:cat %d 1 4" % x for x in (-12,9,24)] + ["summon minecraft:iron_golem 6 1 -8"]
    if k == "vetta":
        opere += ['summon infinitystones:%s %d 1 16 {PersistenceRequired:1b}' % (e, x) for e, x in (("storm",-8),("cyclops",-5),("wolverine",5),("jean_grey",8),("vision",2))]
    f("pianeti/%s/costruisci" % k, "\n".join(opere))
    f("pianeti/%s/lavori" % k, f"execute unless score #{k} bv.g matches 9 in {dim} run function bivio:pianeti/{k}/costruisci\nscoreboard players set #{k} bv.g 9")
    tick_g.append(f"execute if score @s bivio matches {17+i} if score @s bv.via matches 1.. unless score @s bv.v matches 1.. run function bivio:pianeti/{k}/parti")
    f("pianeti/%s/parti" % k, f"""
    execute if entity @s[gamemode=creative] run tag @s add bv.creativa
    execute in {dim} run forceload add -48 -48 48 48
    execute in {dim} run tp @s 0 1 -34 0 0
    scoreboard players set @s bv.v 220
    schedule function bivio:pianeti/{k}/lavori 3s
    title @s title {{text:"{p['nome']}",color:"aqua",bold:true}}
    title @s subtitle {{text:"{p['sotto']}",color:"gray"}}""")
    arrivo = dlg("arrivo_"+k, p["nome"], "aqua", p["arrivo"] + "\n\nTre leggii custodiscono i ricordi. Qualcuno ti aspetta nella piazza.", "minecraft:spyglass", [CHIUDI], True)
    f("pianeti/%s/arrivato" % k, f"""
    gamemode survival @s[tag=!bv.creativa]
    gamemode creative @s[tag=bv.creativa]
    tag @s remove bv.creativa
    tp @s 0 1 -34 0 0
    loot replace entity @e[type=minecraft:mannequin,tag=bv.var,limit=1,sort=nearest] armor.head loot bivio:testa
    data modify entity @e[type=minecraft:mannequin,tag=bv.var,limit=1,sort=nearest] profile set from entity @e[type=minecraft:mannequin,tag=bv.var,limit=1,sort=nearest] equipment.head.components."minecraft:profile"
    item replace entity @e[type=minecraft:mannequin,tag=bv.var,limit=1,sort=nearest] armor.head with minecraft:air
    playsound bivio:musica.{k} record @s ~ ~ ~ 1
    {arrivo}""")
    parla = dlg("parla_"+k, p["alias"], "gold", p["parla"], "minecraft:player_head", [("Affronto la minaccia", 30, "green"), ("Non ancora", 9, "gray")], True)
    righe = [f"execute unless score @s {s_} matches 0.. run scoreboard players set @s {s_} 0",
             f"execute if score @s {s_} matches 0 positioned 0 1 12 if entity @s[distance=..4] unless entity @s[tag=bv.udito] run function bivio:pianeti/{k}/parla",
             "execute positioned 0 1 12 unless entity @s[distance=..8] run tag @s remove bv.udito",
             f"execute if score @s {s_} matches 0 if score @s bivio matches 30 run function bivio:pianeti/{k}/sfida",
             f"execute if score @s {s_} matches 1 unless entity @e[tag=bv.n_{k},distance=..90] run function bivio:pianeti/{k}/vinto"]
    for n, ((x, y, z), testo) in enumerate(zip(RICORDI, p["ricordi"])):
        cmd = dlg(f"ric_{k}_{n}", "Ricordo %d di 3" % (n+1), "yellow", testo, "minecraft:writable_book", [CHIUDI], True)
        righe.append(f"execute positioned {x} {y} {z} if entity @s[distance=..2.5] unless entity @s[tag=bv.r_{k}{n}] run function bivio:pianeti/{k}/ricordo_{n}")
        f(f"pianeti/{k}/ricordo_{n}", f"tag @s add bv.r_{k}{n}\nplaysound minecraft:item.book.page_turn master @s\n{cmd}")
    f("pianeti/%s/tick" % k, "\n".join(righe))
    f("pianeti/%s/parla" % k, "tag @s add bv.udito\n" + parla)
    evoca = []
    for mob, nome, quanti in p["nemici"]:
        capo = nome.startswith(("La ", "L'"))
        extra = ',attributes:[{id:"minecraft:max_health",base:120},{id:"minecraft:scale",base:%s}],Health:120f' % (2.2 if "Madre" in nome else 1.1) if capo else ""
        for q in range(quanti):
            evoca.append('summon %s %d 1 %d {Tags:["bv.n_%s"],PersistenceRequired:1b,CustomName:"%s"%s}' % (mob, -8+q*4, 18 if quanti > 1 else 17, k, nome, extra))
    if k == "cinerea":
        evoca.append("loot replace entity @e[tag=bv.n_cinerea,limit=1,sort=nearest] armor.head loot bivio:testa")
    f("pianeti/%s/sfida" % k, f"scoreboard players set @s {s_} 1\n" + "\n".join(evoca) + f"\ntitle @s actionbar {{text:\"Liberati dei nemici di {p['nome']}\",color:\"red\"}}\nplaysound minecraft:event.raid.horn master @s ~ ~ ~ 64")
    esito = dlg("fine_"+k, p["nome"] + " è libero", "green", p["fine"], p["premio"], ([("Segui la mappa", 4, "gold")] if k == "fari" else []) + [CHIUDI], True)
    f("pianeti/%s/vinto" % k, f"scoreboard players set @s {s_} 2\n" + "\n".join(p["cura"]) + f"\ngive @s {p['premio']}\nplaysound minecraft:ui.toast.challenge_complete master @s\n{esito}")
    righe.append('execute positioned as @s if entity @e[tag=bv.civ,distance=..3] unless entity @s[tag=bv.chiacchiera] run function bivio:pianeti/%s/voce' % k)
    righe.append("execute unless entity @e[tag=bv.civ,distance=..6] run tag @s remove bv.chiacchiera")
    f("pianeti/%s/tick" % k, "\n".join(righe))
    f("pianeti/%s/voce" % k, 'tag @s add bv.chiacchiera\nplaysound minecraft:entity.villager.ambient master @s\ntitle @s actionbar {text:"Passante: %s"}' % random.choice(p["ricordi"]).split(": ",1)[1].replace('"',""))
    per_tick.append(f"execute if dimension {dim} unless score @s bv.v matches 1.. run function bivio:pianeti/{k}/tick")

cam = "execute at @s rotated as @e[type=minecraft:marker,tag=bv.cam,limit=1] positioned 0 48 6 run tp @s ^ ^ ^-58 facing 0 6 6"
f("pianeti/viaggio", """
scoreboard players remove @s bv.v 1
execute if score @s bv.v matches 140 run gamemode spectator @s
execute if score @s bv.v matches 140 unless entity @e[type=minecraft:marker,tag=bv.cam] run summon minecraft:marker 0 1 0 {Tags:["bv.cam"]}
execute if score @s bv.v matches 1..140 as @e[type=minecraft:marker,tag=bv.cam] at @s run tp @s ~ ~ ~ ~1.8 ~
execute if score @s bv.v matches 1..140 run """ + cam.replace("execute at @s ", "execute ") + "\n" +
"\n".join(f"execute if score @s bv.v matches 0 if dimension bivio:{p['id']} run function bivio:pianeti/{p['id']}/arrivato" for p in P))
f("pianeti/giocatore", "\n".join(tick_g + ["execute if score @s bv.v matches 1.. run function bivio:pianeti/viaggio"] + per_tick))

for n, note in (("aurelia", [(261.6,329.6,392),(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7)]), ("telaria", [(164.8,196,246.9),(174.6,207.7,261.6),(146.8,174.6,220),(155.6,185,233)]),
                ("vetta", [(130.8,164.8,196),(146.8,185,220),(174.6,220,261.6),(196,246.9,293.7)]), ("inchiostro", [(293.7,370,440),(246.9,311.1,370),(329.6,392,493.9),(261.6,329.6,392)]),
                ("fari", [(196,246.9,293.7),(261.6,329.6,392),(220,277.2,329.6),(174.6,220,261.6)]), ("cinerea", [(82.4,98,123.5),(77.8,92.5,116.5),(69.3,82.4,103.8),(73.4,87.3,110)])):
    musica(n, note, 3.0, False)
j(A/"sounds.json", {"musica."+n: {"sounds": [{"name": "bivio:"+n, "stream": True}]} for n in ("archivio","battleworld","collisione","finale","aurelia","telaria","fari","cinerea","vetta","inchiostro")})

# --- salto casuale: dal razzo o durante un'incursione ---
j(D/"tags/entity_type/navi.json", {"values": ["incursions:skiff", "incursions:voyager", "incursions:escape_pod"]})
salto = dlg("salto", "Incursione rilevata", "red", "Un altro universo è in rotta di collisione. Vuoi saltarci prima dell'impatto?", "minecraft:ender_eye", [("Salta", 31, "red"), ("Resta", 9, "gray")])
f("pianeti/rileva", "scoreboard players set @s bv.n 2400\nplaysound minecraft:block.bell.resonate master @s\n" + salto)
f("pianeti/salto", "ride @s dismount\nexecute store result score @s bv.r run random value 0..%d\n" % (len(P)-1)
  + "\n".join(f"execute if score @s bv.r matches {i} run function bivio:pianeti/{p['id']}/parti" for i, p in enumerate(P)))
f("incursione", "execute as @a[scores={bv.via=1..}] at @s run function bivio:pianeti/rileva")
corse = []
for p in P:
    d = "execute in bivio:%s " % p["id"]
    corse += [d + "as @e[tag=bv.auto,distance=0..] at @s run tp @s ~ ~ ~0.2",
              d + "as @e[tag=bv.auto,x=-6,y=0,z=40,dx=12,dy=4,dz=8] at @s run tp @s ~ ~ ~-80"]
f("pianeti/traffico", "\n".join(corse))
base = (D/"function/pianeti/giocatore.mcfunction").read_text(encoding="utf-8").strip().splitlines()
base[0:1] = ["execute unless score @s bv.n matches 0.. run scoreboard players set @s bv.n 0", "execute if score @s bv.n matches 1.. run scoreboard players remove @s bv.n 1",
  "execute if score @s bivio matches 31 if score @s bv.via matches 1.. unless score @s bv.v matches 1.. run function bivio:pianeti/salto",
  "execute if score @s bv.via matches 1.. if score @s bv.n matches 0 if dimension incursions:space on vehicle if entity @s[type=#bivio:navi] on passengers if entity @s[type=minecraft:player] run function bivio:pianeti/rileva",
  "execute if score @s bv.via matches 1.. if score @s bv.n matches 0 if entity @s[y=300,dy=2000] on vehicle if entity @s[type=#bivio:navi] on passengers if entity @s[type=minecraft:player] run function bivio:pianeti/rileva"]
f("pianeti/giocatore", "\n".join(base))
