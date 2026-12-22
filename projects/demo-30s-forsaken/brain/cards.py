import json, pathlib
H=pathlib.Path(__file__).parent
cross={"id":"cross","asset":"ch-jesus-cross-01","pos":[0.27,0.97],"height":0.82,"enter":"cut","motion":"none","role":"hero"}
hill={"id":"hill","asset":"bg-golgotha-dusk-01"}
sold=lambda e:{"id":"soldiers","asset":"ch-soldiers-dice-01","pos":[0.72,0.97],"height":0.36,"enter":e,"motion":"sway","role":"support"}
nails=lambda e:{"id":"nails","asset":"pr-hammer-nails-01","pos":[0.72,0.46],"height":0.25,"enter":e,"motion":"float","state":"aura"}
R={"tone":"red"}
S=[
{"shot":1,"chapter":"c01","sentences":["\"My God, my God, why have you forsaken me?\""],"idea":"start inside the hardest moment; the cry builds beside him","world":"CURSE",
 "camera":{"move":"push_in","amount":1.24},"layers":[hill,cross,{"id":"mourners","asset":"ch-mourners-crowd-01","pos":[0.72,0.99],"height":0.25,"enter":"cut","motion":"sway","role":"support"}],
 "texts":[{"style":"keyword","text":"MY GOD, MY GOD","at":0,"pos":[0.69,0.27],"anim":"type"},{"style":"keyword","text":"WHY HAVE YOU","at":"why","pos":[0.69,0.42],"anim":"slide_up"},{"style":"keyword","text":"FORSAKEN ME?","at":"forsaken","pos":[0.69,0.57],"size":"big","anim":"slam",**R}],
 "beats":[{"at":"why","do":"question"},{"at":"forsaken","do":"red slam"}],"alive":["dust","slow push"],"links":["mourners looks_at cross"],
 "handover":{"type":"T5","keep":[]},"transition_in":"cut","sfx":["wind_gust@0","thunder@forsaken"],"devices":["quote_build"]},
{"shot":2,"chapter":"c01","sentences":["Did God really leave him?"],"idea":"the doubt drains the colour; same place, no music feeling","world":"CURSE","grade":"bw",
 "camera":{"move":"push_in","amount":1.3},"layers":[hill,dict(cross)],
 "texts":[{"style":"keyword","text":"DID GOD","at":"god","pos":[0.69,0.4],"anim":"slide_up","tone":"white"},{"style":"keyword","text":"LEAVE HIM?","at":"leave","pos":[0.69,0.56],"anim":"slam_big","tone":"red"}],
 "beats":[{"at":"leave","do":"the word GONE?"}],"alive":["dust","slow push"],"links":["cross relation text"],
 "handover":{"type":"cut","reason":"the light returns when we look closer"},"transition_in":"cut","sfx":["heartbeat@0"],"devices":["colour_drain"]},
{"shot":3,"chapter":"c01","sentences":["Soldiers throw dice for his clothes.","Nails go through his hands."],"idea":"two clues enter the same picture; remember them","world":"CURSE",
 "camera":{"move":"push_in","amount":1.24},"layers":[hill,dict(cross),sold("slide_r@soldiers"),nails("drop@nails")],
 "texts":[{"style":"label","size":"big","text":"DICE","at":"dice","pos":[0.9,0.62]},{"style":"label","size":"big","text":"NAILS","at":"nails","pos":[0.52,0.36]}],
 "beats":[{"at":"soldiers","do":"soldiers slide in"},{"at":"dice","do":"label"},{"at":"nails","do":"nails drop"}],"alive":["dust","slow push"],
 "links":["cross relation soldiers","nails relation cross"],"handover":{"type":"cut","reason":"time jump"},"transition_in":"flash","sfx":["whoosh_soft@0","click@dice","hammer_clang@nails"],"devices":["clue_drop"]},
{"shot":4,"chapter":"c02","sentences":["Now open a song, written about a thousand years before."],"idea":"time jump: an old king and his song","world":"DESERT","grade":"sepia",
 "camera":{"move":"push_in","amount":1.24},"layers":[{"id":"court","asset":"bg-temple-court-01"},{"id":"king","asset":"ch-king-throne-01","pos":[0.27,0.97],"height":0.74,"enter":"cut","role":"hero"},
  {"id":"scroll","asset":"pr-open-scroll-01","pos":[0.7,0.86],"height":0.42,"enter":"rise@song","motion":"float"}],
 "texts":[{"style":"keyword","text":"PSALM 22","at":"song","on":"scroll","anim":"wipe"},{"style":"keyword","text":"1,000 YEARS BEFORE","at":"written","pos":[0.69,0.29],"anim":"wipe","tone":"white"}],
 "beats":[{"at":"song","do":"scroll rises"},{"at":"written","do":"date"}],"alive":["dust","slow push"],"links":["king looks_at scroll"],
 "handover":{"type":"T1","keep":[]},"transition_in":"flash","sfx":["page_turn@0","stamp@written"],"devices":["time_jump"]},
{"shot":5,"chapter":"c02","sentences":["\"They cast lots for my clothing.\"","\"They have pierced my hands and feet.\""],"idea":"the same soldiers and nails, at the same spot, now beside the song","world":"PAPER",
 "camera":{"move":"push_in","amount":1.24},"layers":[{"id":"paper","asset":"bg-builtin-grid"},{"id":"slip2","asset":"pr-papyrus-01","pos":[0.27,0.97],"height":0.36,"enter":"cut","motion":"none","role":"hero"},{"id":"slip1","asset":"pr-greek-scroll-01","pos":[0.27,0.52],"height":0.3,"enter":"slide_l@pierced","motion":"none","role":"support"},
  sold("cut"),nails("drop@pierced")],
 "texts":[{"style":"keyword","text":"CAST LOTS","at":"cast","on":"slip2","anim":"wipe"},{"style":"keyword","text":"PIERCED","at":"pierced","on":"slip1","anim":"wipe","tone":"red"},{"style":"label","text":"PSALM 22:18","at":"they","pos":[0.27,0.93]},{"style":"label","text":"PSALM 22:16","at":"pierced","pos":[0.27,0.48]}],
 "beats":[{"at":"lots","do":"same soldiers return"},{"at":"pierced","do":"same nails return"}],"alive":["dust","slow push"],"links":["slip2 points_to soldiers @ lots","slip1 points_to nails @ pierced"],
 "handover":{"type":"cut","reason":"back to the first picture"},"transition_in":"dissolve","sfx":["paper_snap@0","ding@lots","rock_strike@pierced"],"devices":["same_spot_match"]},
{"shot":6,"chapter":"c02","sentences":["And how does that song begin?","\"My God, my God, why have you forsaken me?\"","He was pointing to the whole song."],"idea":"the first shot again, but now the same words are line 1 of a song","world":"CURSE",
 "camera":{"move":"push_in","amount":1.24},"layers":[hill,dict(cross),{"id":"scroll","asset":"pr-open-scroll-01","pos":[0.7,0.86],"height":0.52,"enter":"rise@begin","motion":"none"}],
 "texts":[{"style":"stamp","text":"LINE 1","at":"my","pos":[0.7,0.25]},{"style":"keyword","text":"WHY HAVE YOU","at":"why","pos":[0.7,0.53],"on_asset":"pr-open-scroll-01","anim":"type"},{"style":"keyword","text":"FORSAKEN ME?","at":"forsaken","pos":[0.7,0.68],"on_asset":"pr-open-scroll-01","anim":"slam","tone":"red"}],
 "beats":[{"at":"begin","do":"scroll rises"},{"at":"my","do":"LINE 1"},{"at":"why","do":"the cry on the scroll"},{"at":"pointing","do":"riser"}],"alive":["dust","slow push"],"links":["cross relation scroll"],
 "handover":{"type":"T4","keep":[]},"transition_in":"cut","sfx":["curtain_whoosh@0","riser@pointing"],"devices":["callback"]},
{"shot":7,"chapter":"c02","sentences":["And its last line says, he has done it."],"idea":"last frame answers the first: same spot, empty cross, light","world":"GLORY",
 "camera":{"move":"push_in","amount":1.24},"layers":[{"id":"sky","asset":"bg-heaven-sky-01"},{"id":"empty","asset":"pr-roman-cross-01","pos":[0.27,0.97],"height":0.82,"enter":"cut","motion":"none","role":"hero","state":"aura"}],
 "texts":[{"style":"label","text":"THE LAST LINE","at":"last","pos":[0.69,0.3]},{"style":"keyword","text":"HE HAS","at":"says","pos":[0.69,0.47],"anim":"slide_up"},{"style":"keyword","size":"big","text":"DONE IT","at":"done","pos":[0.69,0.64],"anim":"slam_big"},{"style":"quiet","text":"Psalm 22:31","at":"last","pos":[0.69,0.82]}],
 "beats":[{"at":"last","do":"LAST LINE"},{"at":"says","do":"he has"},{"at":"done","do":"DONE IT"}],"alive":["light rays","slow push"],"links":["empty relation text"],
 "handover":{"type":"cut","reason":"end"},"transition_in":"flash","sfx":["choir_swell@0","boom_low@done"],"devices":["bookend"]}]
for c,f in zip(S,['hero_text', 'same_place_changed', 'clues', 'hero_symbol', 'match', 'callback', 'bookend']): c["family"]=f
V={"title":"Why Did Jesus Cry Why Have You Forsaken Me?","minutes":0.5,"opening":"quote_open","symbol":{"asset":"pr-open-scroll-01","draw":"scroll","meaning":"the song"},"anchors":[{"asset":"pr-hammer-nails-01","meaning":"the clue returns"}],
 "worlds":{"c01":"CURSE","c02":"DESERT"},"music":{"c01":"somber","c02":"reverent"}}
json.dump({"video":V,"shots":S},open(H/"3_shots.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
json.dump({"bg-golgotha-dusk-01":{"reuse_reason":"master picture: colour, no colour, clues, callback"}},open(H/"4_assets.json","w"),indent=1)
