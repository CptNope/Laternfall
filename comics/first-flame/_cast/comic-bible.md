# Lanternfall: The First Flame — series bible

The look and every description live in **`project.yaml`** next to the issues: every issue is painted from it, word for word. This bible explains them. If the two ever disagree, `project.yaml` is what gets painted; fix it there and here together. The full plan, page by page, is `comics/PLAN.md` in the Laternfall repo.

## The series

| # | Title | Light | What happens | Game hook | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | **Two Halves of One Crown** | Gold day, indigo night, split down the page | Two brothers are crowned together and split the world between them. | Crown of Dusk & Dawn; Orun's lullaby | Pilot: scripted |
| 2 | **The Long Night** | Starless black, one coral glow | The crown takes Orun, and the world goes dark. | Nerith, Nereus, Mother Ysolde | Outline |
| 3 | **The Fifth Flame** | Cold starlight, violet | The first kings try to fix the sky and lose the fifth star. | Starfall Observatory, the fifth star, the Astral Wyrm | Outline |
| 4 | **A Cage of Light** | Four lantern colours: ember, tide, stone, dawn | Ozymar lights four Lanterns, knowing who they will chain. | The four Lanterns; Lastlight under the sea | Outline |
| 5 | **Bound Beneath the Sand** | Desert sunset to tomb dark | The gods bind Ozymar beneath the sand for the flame he could not keep. | Tomb of the First King, the *Aurora*, the Sun Seal | Outline |
| 6 | **The Lamplighter's Rounds** | Warm amber dusk, lamps coming on | An ordinary evening in Brightwater, with everything the game has lost still in it. | Father's Ledger, the 12 roadside lamps, lanternmoths | Outline |
| 7 | **The Night Mother Died** | Fire orange against Hollow-black | The Night reaches for the Ember Lantern, and the heroes lose everything. | Mother's Grimoire, the Lamp-Eater, Vesper's origin | Outline |
| 8 | **Small Lights** | Ironhold forge red; Port Halden fog grey | The same night, two more of the heroes begin. | Vane, the Undercity, Tessaly's bell | Outline |
| 9 | **Herald** | Black and magenta, no warm colour at all | Seven years in the dark, told by the girl who lived them. | Vesper, the Hollow Spire, Vesper's Echo | Outline |
| 10 | **The Ember Goes Out** | Green spore glow over Whisperwood | The night the game begins, told up to its first line. | The game's first scene | Outline |

Arc I (1–5) is a thousand years ago, narrated by Ione's ancestor. Arc II (6–10) is seven years before the game, narrated by Elder Maren. Issue 10's last page is the game's first scene.

## Rules for the image model

- **No names in prompts.** Never write a name in `art`, `characters` or `places`: the model paints it as text. Say "the younger brother", "the girl in the plum dress". `names:` in `project.yaml` lists every name, and `comic.py check` warns when one slips into a prompt.
- **One look, one cast name.** Each age or form is its own cast name (`ARIN@12`, `ARIN@19`, `ORUN@young`, `ORUN@turning`, `ORUN@hollow`). Never edit a description between issues; add a new cast name instead.
- **Don't describe the cast in `art`.** Their looks come from `characters`. `art` says what they do and where they stand.
- **Frame every shot first** (very wide, wide, medium, close-up, extreme close-up, over the shoulder, from below). It changes the picture more than any adjective.
- **Name the side.** In a two-shot, say who is on the LEFT and who is on the RIGHT, from the reader's view. Props are on a side from the character's own view (his LEFT hip).
- **At most three named people in a panel.** Others are background figures described by role and clothing.
- **One key light per panel**, named in `mood` (a fire bowl, a lantern, the moon, the sun, the lamplighter's flame).
- **Night is deep blue, never black.** Black is the Night itself: flat void black with a thin violet rim (cast `NIGHT`).
- **State every Lantern:** lit, dimming or dark. A dark Lantern has cold grey glass and no glow.
- **Flashbacks:** put `faded memory, softer lines, muted colour` in `mood`.
- **Arc I has no glass lanterns before issue 4.** Light comes from open fire bowls and braziers; the Lanterns are the first.
- **No background figure shares a lead's signature:** red cape, pointed purple hat, long copper hair, long dark-red hair, black hood, bald head with a grey beard, green hooded jacket with a high ponytail.
- **Lettering is never painted.** Carved words, signs, book pages: lettered as captions or left as marks.

## Eras

| | Arc I: the age of kings (1–5) | Arc II: seven years ago (6–10) |
| --- | --- | --- |
| `style_extra` in each issue | ancient kingdom, timeless mythic age, white sandstone and gold | quiet farming kingdom, lived-in and worn |
| `negative_extra` in each issue | glass lantern (before issue 4), buttons, boots, thatch, iron street lamps, hats | gold domes, palms, sandals on villagers, armour on villagers |
| Building | white sandstone, gold domes, columns, mosaic, coral (Nerith) | timber frames, thatch, fieldstone, slate, iron |
| Light | fire bowls, braziers, torches | iron street lamps and roadside lamps with glass, hearths, candles |
| Clothing | long robes, sashes, sandals, gold jewellery | wool and linen, aprons, coats with buttons, boots, scarves |

**Before and after (Arc II).** Until issue 7, page 6, the twelve roadside lamps are lit with two or three lanternmoths on each, the Ember Lantern glows and Rowena's cottage stands. After it: lamps dark, no moths, the cottage a burnt shell.

## Cast

Heights are relative to grown Arin (`ARIN@19` = 1.0). The full description of each is in `project.yaml` under `characters`.

### Arc I

The brothers read as brothers at a glance: the same bronze skin, nose and jaw; Ozymar broad, bearded and warm-lit, Orun slender, beardless and cool-lit. Their crowns are two halves of one design.

**`OZYMAR@young`** → sheet `ozymar_young` · character · issues 1, 2, 3, 4
- Height 1.08
- **Reads as:** half a sun-ray crown, a beard, bronze and gold.
- **Never** (in `cast_avoid`): a full crown, silver, blue light
- **Colours:** robes `#3a2a10` · gold `#e8c84a` · light `#ffb040` · skin `#a8724a`

**`OZYMAR@old`** → sheet `ozymar_old` · character · issues 5
- Drawn from `ozymar_young` ("the same man thirty years older")

**`ORUN@young`** → sheet `orun_young` · character · issues 1, 2
- Drawn from `ozymar_young` ("his younger brother: slimmer, no beard, long hair"); height 1.02
- **Reads as:** half a crescent crown, long black hair, starry slate-blue robes.
- **Never** (in `cast_avoid`): beard, gold, warm light on him
- **Colours:** robes `#3a3a5a` · silver `#c8c8e8` · light `#8ad8ff` · skin `#a8724a`
- **Effect, when used:** "the darkness at his feet curls up like a sleeping dog" (put it in the panel's `art`)

**`ORUN@turning`** → sheet `orun_turning` · character · issues 1, 2, 3
- Drawn from `orun_young`

**`ORUN@hollow`** → sheet `orun_hollow` · character · issues 2, 3, 4
- Drawn from `orun_turning`; height 1.25
- **Reads as:** the oversized gold crown, wing-like black robe, violet orbs.
- **Never** (in `cast_avoid`): warm light on his face, silver, a smile
- **Colours:** void `#120a20` · crown `#e8c84a` · orbs `#8a3aff`

**`NEREUS`** → sheet `nereus` · character · issues 2
- Height 1.05
- **Colours:** robes `#1a5a6a` · shadow `#0a2a34` · glow `#5af0d0`

**`YSOLDE`** → sheet `ysolde` · character · issues 2
- Height 0.9
- **Colours:** skin `#d8eef2` · hair `#f0f8ff` · robe `#1a5a6a` · trim `#5af0d0`
- **Note:** this is how she looks as a ghost in the game, so the living Ysolde keeps the same face and colouring.

**`IONE@first`** → sheet `ione_first` · character · issues 1, 2, 3, 4, 5
- Height 0.92
- **Colours:** skin `#e8c8a8` · hair `#d8d8e0` · robe `#5a3a3a` · trim `#ff8a4a`
- **Note:** made to look like Warden Ione in the game, so readers see the family line.

**`SULTANA@first`** → sheet `sultana_first` · character · issues 5
- **Colours:** skin `#a8724a` · hair `#1f1b2e` · robes `#3a8a8a` · gold `#e8c24a`
- **Note:** made to look like Sultana Imara in the game.

**`KINGS@first`** → sheet `kings_first` · character · issues 3
- **About:** Four figures who stand with Ozymar at the observatory. Each wears the colour of the Lantern their land will keep, and they stay secondary: seen from behind or in half shadow, never in close-up.

**`OZYMAR@boy`** → sheet `ozymar_boy` · character · issues 1
- Drawn from `ozymar_young` ("the same person as a boy of ten, no beard, no crown"); height 0.6
- **Reads as:** a sturdy boy, short black hair, cream tunic.
- **Never** (in `cast_avoid`): crown, beard, sword

**`ORUN@boy`** → sheet `orun_boy` · character · issues 1
- Drawn from `orun_young` ("the same person as a boy of eight, no crown"); height 0.52
- **Reads as:** a slight boy, shoulder-length black hair, slate-blue tunic.
- **Never** (in `cast_avoid`): crown, gold

### Arc II and the heroes

**`ARIN@12`** → sheet `arin_12` · character · issues 6, 7
- Height 0.75
- **Reads as:** spiky hair, a blue tunic too big for him, the satchel.
- **Never** (in `cast_avoid`): cape, sword, armour, gold trim on the tunic, adult proportions
- **Colours:** skin `#f1c9a0` · hair `#7a3e1d` · tunic `#2e5fb8` · buckle `#e8c24a`

**`ARIN@19`** → sheet `arin_19` · character · issues 10
- Drawn from `arin_12` ("the same boy seven years older"); height 1.0
- **Reads as:** red cape over royal blue, spiky hair, sword in the right hand.
- **Never** (in `cast_avoid`): helmet, beard, shield, a second weapon
- **Colours:** skin `#f1c9a0` · hair `#7a3e1d` · tunic `#2e5fb8` · trim `#e8c24a` · cape `#b8322e`

**`LYRA@11`** → sheet `lyra_11` · character · issues 6, 7
- Height 0.7
- **Reads as:** copper braid, purple robe too big for her, scorched cuffs.
- **Never** (in `cast_avoid`): witch hat, staff, dark-red hair (that's Selene's colour)
- **Colours:** skin `#f6d6b8` · hair `#c9472f` · robe `#7b3fa8` · piping `#f0d36a`
- **Effect, when used:** "a curl of smoke rising from her RIGHT fingertips" (put it in the panel's `art`)

**`LYRA@18`** → sheet `lyra_18` · character · issues 10
- Drawn from `lyra_11`; height 0.92
- **Reads as:** the pointed hat, copper hair, purple.
- **Never** (in `cast_avoid`): black hat, broom, a crystal on the staff (that is her mother's staff, which she gets later in the game)
- **Colours:** skin `#f6d6b8` · hair `#c9472f` · robe `#7b3fa8` · trim `#f0d36a`

**`SELENE@15`** → sheet `selene_15` · character · issues 6, 7, 9
- Drawn from `lyra_11` ("her older sister: taller, thinner, darker hair, the same nose"); height 0.88
- **Reads as:** long dark-red hair, plum dress, silver crescent, her head tipped up to the sky.
- **Never** (in `cast_avoid`): hood, black clothing, staff, copper hair
- **Colours:** skin `#f6d6b8` · hair `#a03a2a` · dress `#3a2a5a` · trim `#c04aa8` · pin `#c8c8d8`

**`VESPER`** → sheet `vesper` · character · issues 9, 10
- Drawn from `selene_15` ("the same girl seven years older"); height 0.95
- **Reads as:** the hood, the crescent staff, the pink glow in her eyes.
- **Never** (in `cast_avoid`): any warm colour on her, a smile with teeth, the silver hairpin
- **Colours:** robe `#1a1030` · trim `#c04aa8` · glow `#ffd0f0` · hair `#a03a2a`

**`KESTREL@14`** → sheet `kestrel_14` · character · issues 8
- Height 0.82
- **Reads as:** high ponytail, green hood, bare feet.
- **Never** (in `cast_avoid`): dagger (later), shoes, armour
- **Colours:** skin `#c98e62` · hair `#1f1b2e` · jacket `#2f6b4a` · picks `#c7c7c7`
- **Note:** Kestrel is a boy (decided Dec 10). The game never said, so the canon sentence now states it.

**`OSWIN@younger`** → sheet `oswin_younger` · character · issues 8
- Height 1.02
- **Reads as:** bald head and grey beard, white robe, the bell.
- **Never** (in `cast_avoid`): mace, armour, hood, hair on the head
- **Colours:** skin `#e2b48c` · beard `#d8d8d8` · robe `#e9ecf2` · trim `#3a8fd0`

**`DAVIN`** → sheet `davin` · character · issues 6, 7
- Drawn from `arin_19` ("his father, thirty years older, same hair and nose"); height 1.04
- **Reads as:** the long coat, the hooked pole, Arin's hair gone grey.
- **Never** (in `cast_avoid`): cape, sword, hat
- **Colours:** skin `#f1c9a0` · hair `#7a3e1d` · with grey `#a0a0a0` · coat `#24406e` · brass `#c0a040`

**`ROWENA`** → sheet `rowena` · character · issues 6, 7
- Drawn from `lyra_18` ("her mother, twenty years older"); height 0.96
- **Reads as:** flame-embroidered purple robe, the crystal staff, the red book.
- **Never** (in `cast_avoid`): witch hat, black clothing
- **Colours:** skin `#f6d6b8` · hair `#c9472f` · robe `#5a2a7a` · flames `#ff9a3a` · book `#a02a2a`

**`MIRA`** → sheet `mira` · character · issues 6, 7, 10
- Drawn from `arin_19` ("his mother"); height 0.9
- **Reads as:** rust dress, white apron, Arin's hair colour.
- **Never** (in `cast_avoid`): robe, staff, jewellery
- **Colours:** skin `#f1c9a0` · hair `#7a3e1d` · dress `#a0503a` · apron `#ffffff`
- **Continuity:** in issue 10, add "a few grey strands in her hair".

**`MAREN`** → sheet `maren` · character · issues 6, 7, 8, 10
- Height 0.8
- **Reads as:** white bun, purple robe, the stick.
- **Colours:** skin `#e8c0a0` · hair `#e8e0d0` · robe `#6a4a8a` · trim `#e8c24a`

**`VANE`** → sheet `vane` · character · issues 8
- Height 1.0
- **Reads as:** the armoured coat, the goatee, the gloves.
- **Never** (in `cast_avoid`): helmet, cape
- **Colours:** coat `#3a2a1a` · shadow `#1a1008` · buckles `#e8c84a`

**`IVY`** → sheet `ivy` · character · issues 6
- **Colours:** hair `#d8d8d0` · robe `#6a5a8a` · collar `#ffe9a8`

**`MITTENS`** → sheet `mittens` · creature · issues 10
- **Continuity:** the grown cat in issue 10. She bites.

**`MITTENS@KITTEN`** → sheet `mittens_kitten` · creature · issues 6
- **Looks:** a half-grown orange tabby kitten with a white chin, green eyes, oversized paws and a crooked tail tip.
- **Continuity:** Mittens seven years before the game; she becomes `MITTENS` in issue 10.

**`PIP`** → sheet `pip` · character · issues 10
- **Looks:** a small boy of about nine, light tan skin, a gap-toothed grin, spiky sandy-brown hair, a mustard-yellow tunic with patched elbows, brown shorts, scuffed sandals.
- **Never** (in `cast_avoid`): sword, armour, cape, hat
- **Continuity:** the boy who runs to Arin at the end of issue 10 (the game's opening line).

**`HOLLOW@shadow`** → sheet `hollow_shadow` · creature · issues 7, 9, 10
- **About:** In Arc II he is chained beneath the world, so he never appears in the flesh. He shows up as a shape in the dark:

## Creatures and the Night

**The Night** (cast `NIGHT`, no sheet): void-black darkness like ink in water, with a thin violet rim of light along its edges. It moves like ink in water, has no eyes unless the Hollow King looks through it (two violet pinpricks), and warm light pushes it back with a clean, hard edge.

**`SHADOW-HAND`** → sheet `shadow_hand` · creature · issues 7, 9

**`ASTRAL-WYRM`** → sheet `astral_wyrm` · creature · issues 3
- **Reads as:** a starry body, ice-blue glow, enormous scale. Always shown with something for scale: a king, the dome.
- **Never** (in `cast_avoid`): fire, red or orange, scales drawn like a reptile's
- **Colours:** body `#1a2a5a` · shadow `#0a1028` · glow `#9ad8ff`

**`HOLLOW-KNIGHT`** → sheet `hollow_knight` · creature · issues 2, 4
- **Colours:** armour `#3a3048` · shadow `#1a1424` · glow `#c070ff`
- **Rule:** in crowds they are identical, like chess pieces. Faceless is the point.

**`LAMP-EATER`** → sheet `lamp_eater` · creature · issues 7
- **Colours:** body `#4a4a6a` · mouth `#0a0a14`
- **Rule:** shown only in glimpses in issue 7 (a shape at the edge of a lamp's light, then the lamps going dark one by one). Players meet it properly in the game.

**`WISP`** → sheet `wisp` · creature · issues 7, 10
- **Colours:** `#9ad8ff` · `#3a6aa0`

**`GLOOMCAP`** → sheet `gloomcap` · creature · issues 10
- **Colours:** cap `#5a2f7a` · spots `#e4d6f2` · spores `#b6f25a`
- **Note:** Vesper's spores in issue 10 are this same lime green, and the last panel before the game shows the first Gloomcap pushing up beside the dark Lantern. That is the game's first boss.

**`LANTERNMOTH`** → sheet `lanternmoth` · creature · issues 6, 7, 10
- **Rule:** before issue 7, every lit lamp has two or three moths on it. After the night the lamps go dark, there are none in any panel until the game.
- **Sizes:** palm-sized ones sleep on every lit roadside lamp; the old ones are the size of a pony.

**`ROAD-MONSTERS`** → sheet `road_monsters` · creature · issues 10

## Props

Props are cast too: put the prop's cast name in a panel's `cast` and its words and sheet come with it.

**The Lanterns** (cast `LANTERN`, sheet `lantern`) share one design; a panel names which one in `art` with its flame colour and state.

| Lantern | Flame | Plinth carving | Where |
| --- | --- | --- | --- |
| Ember | warm orange `#ff9a3a` | oak leaves and acorns | Whisperwood |
| Tide | sea-green `#5af0d0` | waves and shells | Sunken Shrine |
| Stone | deep red-orange `#ff6a2a` | picks and cut stone blocks | Emberdeep |
| Dawn | pale gold `#ffe08a` | rising sun rays | top of the Hollow Spire |

Other flames: sun (Ozymar's) `#ffc04a`, the Fifth Flame `#a8d8ff`, the Night's own light `#b8a8ff`.

**`CROWN-HALVES`** → sheet `crown_halves` · prop · issues 1, 2

**`HOLLOW-CROWN`** → sheet `hollow_crown` · prop · issues 2, 3, 4

**`LAMPLIGHTER-FLAME`** → sheet `lamplighter_flame` · prop · issues 2, 10

**`DAVINS-POLE`** → sheet `davins_pole` · prop · issues 6, 7

**`LEDGER`** → sheet `ledger` · prop · issues 6, 7, 10

**`ROADSIDE-LAMP`** → sheet `roadside_lamp` · prop · issues 6, 7, 10

**`GRIMOIRE`** → sheet `grimoire` · prop · issues 6, 7

**`HEARTHSTAFF`** → sheet `hearthstaff` · prop · issues 6, 7

**`CRESCENT-ROD`** → sheet `crescent_rod` · prop · issues 9, 10

**`SUN-SEAL`** → sheet `sun_seal` · prop · issues 5

**`AURORA`** → sheet `aurora` · prop · issues 5

**`LASTLIGHT-LAMP`** → sheet `lastlight_lamp` · prop · issues 4, 5

**`KESTRELS-LOCKPICKS`** → sheet `kestrels_lockpicks` · prop · issues —

**`OSWINS-BELL`** → sheet `oswins_bell` · prop · issues —

**`IVYS-MOTH-WHISTLE`** → sheet `ivys_moth_whistle` · prop · issues —

**`VANES-MARKER`** → sheet `vanes_marker` · prop · issues —

## Places

A panel uses `place: <key>`; its sheet is `place_<key>`. Every recurring place keeps its layout lock, so the well never moves.

| Key | Sheet | Issues | Plates | Layout lock |
| --- | --- | --- | --- | --- |
| `white_city` | `place_white_city` | 1, 2 | noon, dusk, night, Long Night | the river at the bottom of the hill; the round coronation hall at the top; Orun's black tower on the eastern edge, alone. |
| `coronation_hall` | `place_coronation_hall` | 1 | — |  |
| `black_tower` | `place_black_tower` | 1, 2 | — |  |
| `hilltop` | `place_hilltop` | 1 | — |  |
| `nerith` | `place_nerith` | 2 | Long Night, going under | the temple at the cliff's edge, the palace behind it, the sea below and to the west. |
| `observatory` | `place_observatory` | 3 | night |  |
| `crater` | `place_crater` | 4 | — |  |
| `lastlight` | `place_lastlight` | 4, 5 | — |  |
| `desert_capital` | `place_desert_capital` | 5 | — |  |
| `tomb` | `place_tomb` | 5 | — |  |
| `aerie` | `place_aerie` | 5 | — |  |
| `brightwater` | `place_brightwater` | 6, 7, 10 | day, dusk, night (lamps lit), night (lamps dark), dawn | the well in the centre; Elder Maren's hall (the Hall of Lamplighters) on the north side, with a gate beside it; the inn to the east; Mira's house with the red door to the south; the road west toward Whisperwood; Rowena's cottage on the western edge. |
| `lamplighters_hall` | `place_lamplighters_hall` | 6, 10 | — |  |
| `miras_house` | `place_miras_house` | 6, 7, 10 | — |  |
| `rowenas_cottage` | `place_rowenas_cottage` | 6, 7 | dusk, burning, burnt |  |
| `road_lamps` | `place_road_lamps` | 6, 7, 10 | — |  |
| `whisperwood` | `place_whisperwood` | 6, 7, 10 | — | lit (steady orange); dimming (issue 7); lit again, then smothered in lime-green spores and dark (issue 10). |
| `ember_clearing` | `place_ember_clearing` | 6, 7, 10 | — |  |
| `ember_caves` | `place_ember_caves` | 7 | — |  |
| `ironhold` | `place_ironhold` | 8 | night with every lamp failing |  |
| `undercity` | `place_undercity` | 8 | — |  |
| `port_halden` | `place_port_halden` | 8 | fog at night |  |
| `void` | `place_void` | 9 | — |  |
| `spire_top` | `place_spire_top` | 9 | — |  |
| `ember_site` | `place_ember_site` | 4 | — |  |
| `tide_site` | `place_tide_site` | 4 | — |  |
| `stone_site` | `place_stone_site` | 4 | — |  |
| `dawn_site` | `place_dawn_site` | 4 | — |  |

## Making the reference sheets

Sheets are painted from their `_cast/cast.json` descriptions (MOSS-Image, as turnarounds; places as wide views). A later look or a relative is drawn **from** an approved sheet, so the face carries over; that can only run once its source sheet is chosen. So the jobs in `_cast/jobs/` run in this order, and you choose each sheet (studio: Bible → sheet → **Use this**) before the next stage:

| Job | Sheets | Needs |
| --- | --- | --- |
| `A-arc1-people` | `ozymar_young`, `nereus`, `ysolde`, `ione_first`, `sultana_first` | nothing |
| `B-arc1-drawn-from-1` | `ozymar_old`, `orun_young`, `ozymar_boy` | the sheets from the stage before chosen |
| `C-arc1-drawn-from-2` | `orun_turning`, `orun_boy` | the sheets from the stage before chosen |
| `D-arc1-drawn-from-3` | `orun_hollow` | the sheets from the stage before chosen |
| `E-arc1-world` | `astral_wyrm`, `hollow_knight`, `crown_halves`, `hollow_crown`, `lamplighter_flame`, `sun_seal`, `aurora`, `lastlight_lamp`, `lantern`, `place_white_city`, `place_coronation_hall`, `place_black_tower`, `place_hilltop`, `place_nerith`, `place_observatory`, `place_crater`, `place_lastlight`, `place_desert_capital`, `place_tomb`, `place_aerie`, `place_ember_site`, `place_tide_site`, `place_stone_site`, `place_dawn_site` | nothing |
| `F-arc2-people` | `arin_12`, `lyra_11`, `kestrel_14`, `oswin_younger`, `maren`, `vane`, `ivy`, `mittens`, `hollow_shadow` | nothing |
| `G-arc2-drawn-from-1` | `arin_19`, `lyra_18`, `selene_15` | the sheets from the stage before chosen |
| `H-arc2-drawn-from-2` | `vesper`, `davin`, `rowena`, `mira` | the sheets from the stage before chosen |
| `I-arc2-world` | `shadow_hand`, `lamp_eater`, `wisp`, `gloomcap`, `lanternmoth`, `davins_pole`, `ledger`, `roadside_lamp`, `grimoire`, `hearthstaff`, `crescent_rod`, `kestrels_lockpicks`, `oswins_bell`, `ivys_moth_whistle`, `vanes_marker`, `place_brightwater`, `place_lamplighters_hall`, `place_miras_house`, `place_rowenas_cottage`, `place_road_lamps`, `place_whisperwood`, `place_ember_clearing`, `place_ember_caves`, `place_ironhold`, `place_undercity`, `place_port_halden`, `place_void`, `place_spire_top` | nothing |

Queue one with `{"cmd": "pipeline", "config": "comics/first-flame/_cast/jobs/<job>.sheets.json"}` in the queue folder, or paint sheets one by one in the studio. Then make face cards: `python faces.py cards comics/first-flame/_cast/sheets comics/first-flame/_cast/cards` (again after any character sheet changes).

**Approve a sheet only when:** every clause of its description is visible; props are in the stated hand and on the stated side; colours match the swatches above; a drawn-from sheet still has its source's face; the height fits the line-up; there is no text anywhere.

## Continuity ledger

What changes inside the story. Put the state that applies in each panel's `notes` (or `mood` for light).

- Issue 1: Orun's crescent crown grows a little larger across pages 7–8; his eyes go black for one panel only (p08_3).
- Issue 2: `ORUN@turning` (pages 1–2) → `ORUN@hollow` from page 3. Ozymar's sun half-crown cracks on page 3.
- Issue 3: one star of the Lamplighter constellation goes dark; the observatory door's carving loses one star from then on.
- Issue 4: the four Lanterns are lit in order: Ember, Tide, Stone, Dawn. Glass lanterns exist from here on.
- Issue 6: roadside lamps lit, with moths; Lyra's eyebrows singed from page 4; Mittens is a half-grown kitten (`MITTENS@KITTEN`, page 7).
- Issue 7: lamps go dark in order on page 5; no lanternmoths after; Rowena's cottage burnt. Her grimoire is already with Mira (given in issue 6).
- Issue 9: Selene at 15 in the void (pages 1–3), then `VESPER` from page 4.
- Issue 10: Ember Lantern lit until page 4, smothered in lime-green spores and dark from page 5; Mittens grown; Mira has a few grey strands.

## Lettering

Comic Neue Bold for speech, Bangers for sound effects. Arc I captions are the narrator, Ione's ancestor; Arc II captions are Elder Maren. Balloons name the speaker (`ORUN:`, `OZYMAR:`); thought balloons (`~`) for the crown's whisper and Orun's song. Keep a panel mostly art: `out/report.txt` warns above 60%.
