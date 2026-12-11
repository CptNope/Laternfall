# Lanternfall: The First Flame — Comic Series Plan

Started Dec 9, 2026 · Jeremy Anderson · exported from the planning doc on Dec 11, 2026

This file is the comic's plan and design bible. What gets painted comes from the Comic Studio project in [`first-flame/`](first-flame/): its `project.yaml` holds the canon sentences below, word for word.

## Overview

*Lanternfall: The First Flame* is a ten-issue prequel comic in two arcs. Its last page is the game's first scene. Arc I (issues 1–5) tells how the brothers Ozymar and Orun shared one crown, how the night hollowed Orun out, and how Ozymar built the Lanterns as a cage for him. Arc II (issues 6–10) is the night seven years ago that broke all five heroes, and the years between it and the game.

Every issue is made on your own computer with ComfyUI and the `comic.py` tool you already use for Wallrot, from one issue file, without Claude in the loop. Two upgrades make it fit what you asked for:

- **No drift:** the whole series is painted from one canon file, `project.yaml`: every look, place and the style, word for word, in every issue. Each recurring character look, creature, prop and place has a reference sheet you choose, and later looks are drawn *from* earlier sheets so faces carry over. Comic Studio paints three takes of every panel and picks the one whose faces best match the sheets, and `comic.py check` flags anything that would drift before a single panel is painted.
- **Editable cells:** every panel keeps every take. In the Comic Studio editor you pick takes, reframe the art, drag balloons, re-aim tails, change words and repaint one panel or a whole page; your edits live in `edits.json` and survive every rebuild. Layered export (PSD or ORA for Krita or PhotoCraft) is on Comic Studio's roadmap.

|  |  |
| --- | --- |
| Format | Cover, 8 story pages and a back-cover ad per issue; about 30 panels |
| Size | US comic page, 2063 × 3131 px at 300 dpi with bleed (the Wallrot standard) |
| Outputs | Print PDF, reader PDF, CBZ, a web reader, one-panel social slides |
| Release | A companion itch.io page (free, donations), a devlog per issue, an in-game reader shelf |
| Pace | A pilot issue first, then one issue every week or two; each issue paints overnight (about 2 hours) |

The ten issues each set up something you meet in the game: an item, a boss, a place, a song or a line of dialogue. A reader who plays will recognise them, and a player who reads learns what the game only hints at.

## Story bible

The series covers two eras the game only remembers: the first kings, a thousand years ago, and one night seven years ago. Everything the game already says is canon and is shown, never contradicted. What the game leaves open is filled with a small set of **new canon** (marked below) that you approve once, before any panel is painted.

### Timeline

| When | What happens | Issues |
| --- | --- | --- |
| A thousand years ago | Ozymar and Orun share one crown: Ozymar holds the day, Orun the night. Orun sings to the night so children can sleep. | 1 |
|  | The crown, too heavy for one man, hollows Orun out until only hunger wears it. The Long Night falls. King Nereus asks the sea to remember Nerith, and it sinks. | 2 |
|  | The first kings keep a fifth flame among the stars, at the observatory on the western island, and lose it. | 3 |
|  | Ozymar lights the four Lanterns, Ember, Tide, Stone and Dawn, as a cage of light for his brother. He seals Orun's household, the Ashen Order, under the sea in a bubble of his own light to watch the crater. | 4 |
|  | Ozymar hides the *Aurora* under the sand, gives the Sun Seal to Mirage, and is bound by the gods in his own tomb for the flame he could not keep. | 5 |
| Seven years before the game | Arin's father walks the lamplighter's rounds; Lyra and Selene's mother teaches flame-calling. | 6 |
|  | One night the Ember Lantern gutters. Arin's father and the girls' mother die, the house burns, Selene vanishes, the twelve roadside lamps go dark and the lanternmoths fly away. | 7 |
|  | The same night elsewhere: Kestrel walks out of Vane's Guild; Oswin's dreams of dark lanterns begin. | 8 |
| The seven years between | The Hollow King, kind at first, teaches Selene the dark. She becomes Vesper. | 9 |
| The night the game begins | Vesper smothers the Ember Lantern in spores. For the first time in a thousand years it goes out. | 10 |

### Canon from the game (shown, never changed)

- Ozymar and Orun were brothers and **two halves of one crown**. Ozymar lit the first Lantern; the Lanterns were a **cage of light** built for his own brother.
- Orun **sang to the night so it would let children sleep**; the dark curled at his feet like a dog. He taught his household a song for nights that would not end, for **three voices: dawn, flame and dusk**.
- Orun's last words as a man: *"Brother, it's whispering. It wants all of it now. The day, too."*
- The first kings lit **five** flames; the fifth burned among the stars and they could not keep it. They left the Astral Wyrm to guard its ashes, and the Night has whispered to the Wyrm ever since. For that failure, the gods bound Ozymar in his tomb.
- The **Ashen Order** is Orun's household, sealed under the sea in Ozymar's light; their fire at Lastlight never went out.
- King **Nereus** feared the world would forget Nerith and asked the sea to remember it. **Mother Ysolde** was its first priestess.
- The **Endless Wick** has burned at the bottom of Brightwater's well since before the first king.
- Seven years ago: Selene disappeared **the night her mother died**; the Hollow King found her in the dark and was kind, and promised to bring her mother back. The family house burned. The mother had left her grimoire with Mira, Arin's mother, and made her promise to wait until the Lanterns were lit again.
- Arin's father tended the Ember Lantern for **thirty years** and lit the twelve roadside lamps every evening. They went dark **the night he died**, and the Lamp-Eater has eaten them for seven years. The lanternmoths flew into Whisperwood the same year.
- Vane raised Kestrel from age seven: *"seven years of room, board and education."* Abbot Tessaly, Oswin's teacher, stayed in the grotto when the sea rose fifty years ago.

### New canon to approve

- [ ] Arin's father and the girls' mother died **the same night**, at the Ember Lantern, holding it against the Night's first reach. This ties the game's three separate "seven years" facts into one event.
- [ ] Names: Arin's father **Davin**, the girls' mother **Rowena** (placeholders).
- [ ] Kestrel walks out of the Guild that same night, at fourteen, when Ironhold's street lamps fail.
- [ ] How the fifth flame was lost: the Night's whisper got into it and it guttered out, and the kings called the Astral Wyrm down from the stars to guard its ashes (open: keep it a mystery instead).
- [ ] Ages seven years ago: Arin 12, Lyra 11, Selene 15.

### Tone and rules

- A warm storybook adventure with real grief in it: every issue has one laugh and one loss. The same tone as the game.
- No gore: the Night takes people, it doesn't tear them. Deaths happen off-panel or in silhouette.
- Every issue ends on a light: one being lit, or one going out.
- No real places, brands or other games; no artist, publisher or other comic named in any prompt.
- Arc I is narrated by Ione's ancestor, the Ashen Order's first record-keeper. Arc II is narrated by Elder Maren. Both voices are past tense, plain and kind.

## Cast

Each character at each age is its own entry with its own reference sheet, written as `NAME@era`. A later sheet is always painted *from* the earlier one (Selene at 15 → Vesper), so it's the same face aged and changed, not a new person. Colours come straight from the game's hero data, so the comic and the sprites agree.

### Arc II and the game's heroes

| Key | Issues | Look lock (short) | Game tie |
| --- | --- | --- | --- |
| `ARIN@12` | 6, 7 | Boy of twelve, spiky chestnut-brown hair, freckles, a blue tunic too big for him, his father's gold-buckled satchel, no cape yet | — |
| `ARIN@19` | 10 | Young man, spiky chestnut-brown hair, blue tunic with gold trim, red cape, short sword in his RIGHT hand; the lamplighter's flame in his LEFT palm | Arin as you play him |
| `LYRA@11` | 6, 7 | Girl of eleven, long copper-red hair in a loose braid, a too-big purple apprentice robe, singed sleeves | — |
| `LYRA@18` | 10 | Long copper-red hair, purple robe with gold trim, pointed purple witch hat, plain wooden staff | Lyra |
| `SELENE@15` | 6, 7, 9 | Girl of fifteen, long dark-red hair, plum dress, a silver crescent hairpin, always looking at the sky | — |
| `VESPER` | 9, 10 | Selene at 22 in a black hood lined with magenta, the crescent hairpin now black, the Crescent Rod | Vesper (boss); the Crescent Rod |
| `KESTREL@14` | 8 | Wiry teenage boy, black hair in a high ponytail, forest-green hooded jacket, lockpicks on a cord, barefoot | — |
| `OSWIN@younger` | 8 | Bald priest in his forties, short grey beard, white robe with sea-blue trim, a bell at his belt | Oswin |
| `DAVIN` | 6, 7 | Arin's father, about 50, chestnut hair grey at the temples, long lamplighter's coat, hooked lighting pole, ledger | Father's Ledger |
| `ROWENA` | 6, 7 | Lyra and Selene's mother, about 40, copper-red hair, robe embroidered with flames, red-bound grimoire, her staff | Mother's Grimoire, the Hearthstaff, her voice in the Ember Caves |
| `MIRA` | 6, 7, 10 | Arin's mother, late thirties, long chestnut-brown hair like Arin's, rust-red dress, white apron | Mira, who keeps the grimoire and starts the Echo of Vesper quest |
| `MAREN` | 6, 7, 8, 10 | Brightwater's elder: white hair in a bun, purple robe with gold trim, walking stick | Elder Maren; Arc II's narrator |
| `VANE` | 8 | Guildmaster: dark brown armoured coat with gold buckles, grey goatee, a short blade | Guildmaster Vane |
| `IVY` | 6 | Old lanternmoth keeper: grey-white bun, lavender robe | Old Ivy and the Moth Whistle |
| `MITTENS` | 6, 7, 10 | Small orange cat who bites | Mittens |

### Arc I, a thousand years ago

| Key | Issues | Look lock (short) | Game tie |
| --- | --- | --- | --- |
| `OZYMAR@young` | 1–4 | Tall king of thirty, warm bronze skin, short black beard, dark bronze and gold robes, amber light, the sun half of the crown | Ozymar, the First King |
| `OZYMAR@old` | 5 | The same face at sixty, grey beard, the sun half-crown dulled, a lantern in hand | The Tomb of the First King |
| `ORUN@young` | 1, 2 | His younger brother, bronze skin, long black hair, slate-blue and silver robes, cool ice-blue light, the crescent half of the crown | Orun, the Night-Bearer; Orun's lullaby |
| `ORUN@hollow` | 2–4 | The same face gone grey and gaunt, eyes black, void-black robes like folded wings, the crown grown huge and gold, violet orbs circling | The Hollow King |
| `NEREUS` | 2 | Old sea-king, white hair to the waist, coral crown, deep teal robes, sea-green glow | Nereus, the Drowned King |
| `YSOLDE` | 2 | Young priestess, pale skin with a sea-blue tint, long silver-white hair, deep teal robes with tide-green trim | Mother Ysolde |
| `IONE@first` | 1–5 | Ione's ancestor and Arc I's narrator: keeper of Orun's household, ash-grey hair in a bun, maroon robe with ember-orange trim, a small fire bowl on a staff | Warden Ione; Lastlight |
| `SULTANA@first` | 5 | First of the Sultanas' line, warm brown skin, black hair, teal desert robes with gold, the Sun Seal on a cord | Sultana Imara |

**Background people and creatures** (townsfolk, guards, Hollow Knights, Hollow wisps, lanternmoths, Mittens as a kitten) use the game's existing designs and are described clearly as someone else in every panel, so they never drift toward a lead.

## Design bible

This is the text the pipeline copies from. Every canon sentence below is in the series' `project.yaml` (in the Laternfall repo at `comics/first-flame/`), and every issue is painted from that file word for word; an issue never retypes them. If an entry changes, change it there and here together. `comic.py check` lists any issue that replaces a description.

Colours come from the game's own data (hero looks, NPC looks and monster palettes), so the comic matches the sprites. Anything the game doesn't show (eye colours, builds, clothing details, the Arc I cities) is new design, and you approve it when you approve the reference sheet.

### How an entry is built

Each entry has:

- **Canon:** one sentence of 40 to 90 words, in plain natural language (FLUX-family models follow full sentences better than tag lists). Always in this order:
  1. count and who: `exactly one`, age, build, height
  2. face: skin, eyes, marks
  3. hair: colour, length, style, which side it falls
  4. clothes from head to foot, with colours in plain words
  5. props, with the hand or side in capitals from the character's own point of view (`her LEFT hip`)
- **Swatches:** the hex colours to judge sheets and takes against by eye. Prompts use plain words ("royal blue"). An automatic colour check is a possible Comic Studio addition.
- **Reads as:** the two or three things that must show even at thumbnail size. If a panel loses these, it fails.
- **Never:** that character's own negative words, added to the panel's negative prompt whenever they're in the panel.
- **Sheet:** how the reference sheet is made, and from which earlier sheet.
- **Height:** relative to grown Arin (`ARIN@19` = 1.0), so line-ups and two-shots keep the same scale.

Names never go in prompts: the model doesn't know who Arin is, so the sentence has to carry the identity. Mood never goes in a canon sentence either; it comes from the panel.

### Reference sheets

Comic Studio paints each sheet from its description in `_cast/cast.json` (the canon sentence without "exactly one"), with MOSS-Image:

- **Characters, creatures, props:** one 1536 × 1024 turnaround on plain light grey with even light and no text: full body front, three-quarter, side and back, plus three head close-ups (front, three-quarter, side). Props are shown from four angles plus a close-up of their key detail.
- **Places:** one wide establishing view, eye level, no people.
- **Later looks and relatives** are drawn *from* an approved sheet with Qwen-Image-Edit, using their own description, so the face carries over: `ARIN@12` → `ARIN@19` → Davin and Mira; `LYRA@11` → `SELENE@15` → `VESPER`; `OZYMAR@young` → `ORUN@young` → `ORUN@turning` → `ORUN@hollow`. In the studio: Redraw, then **Start from** another sheet; or `sheets.py edit --from-sheet`.

Each sheet gets three takes (places two). You choose one with **Use this**; older versions are kept. The sheet jobs run in stages, because a drawn-from sheet can only start once its source is chosen. After choosing character sheets, rebuild the face cards (`faces.py cards`); only character sheets get one.

For a mark on one side (a scar, a hairpin), mirror the sheet if it comes out on the wrong side: the model can't reliably choose a side when asked.

### How a panel prompt is put together

Comic Studio builds every panel prompt in this order:

1. the framing from the panel's shape (tall, square, wide, banner), then the panel's `art`, which starts with its own shot (wide, medium, close-up)
2. each cast member's canon sentence (people, creatures and props alike)
3. `Setting:` and the place's canon sentence
4. `Mood and light:` and the panel's mood (the issue's light, a flashback's words)
5. the panel's `notes` (continuity)
6. a request for a calm band at the top, when the panel has lettering
7. the series style, then the issue's era words (`style_extra`)

The negative is the series negative, the issue's era negatives (`negative_extra`), each cast member's never list (`cast_avoid`, minus any word the panel itself needs) and the panel's own `avoid`.

A real one, issue 1, page 4, panel 2, as `comic.py check` prints it:

```text
square panel, medium shot: the younger brother walks singing down a narrow street, and the darkness follows at his heels, curling around his bare feet like a big sleeping dog. exactly one slender man of twenty-six, warm bronze skin, the same face as his older brother but softer and beardless, grey eyes, long straight black hair past his shoulders, long slate-blue robes embroidered with small silver stars, a silver sash, bare feet, and on his head the crescent half of a crown: a silver band with a crescent moon rising on one side only. void-black darkness like ink in water, with a thin violet rim of light along its edges. Setting: a city of white sandstone terraces climbing a hill above a slow river, flat-roofed houses, wide stairways, palm and cypress trees, tall slender towers with gold tops, and long banners showing a gold sun and a silver crescent side by side. Mood and light: deep blue night, a faint ice-blue glow around him. Leave a calm, uncluttered area along the top of the panel for lettering. comic book panel art, a warm storybook fantasy adventure comic, clean confident black ink outlines with varied line weight, flat cel colours with soft painted shading, glowing warm lantern light against deep blue night, 1990s fantasy comic look, detailed backgrounds, no text, no letters, no speech balloons, no captions, no sound effects, no panel borders, ancient kingdom, timeless mythic age, white sandstone and gold
```

Its negative ends with the era words and Orun's never list, minus "gold" (the city has gold in it): `… glass lanterns, iron street lamps, thatched roofs, buttons, boots, hats, beard`.

### Characters: Arc II and the heroes

**`ARIN@12`** · issues 6, 7

```text
exactly one boy of twelve, slight and small for his age, fair peach skin with freckles across his nose, bright brown eyes, spiky chestnut-brown hair sticking up in every direction, a royal-blue tunic one size too big with the sleeves rolled to the elbow, a brown belt, brown trousers, scuffed brown boots, and a worn leather satchel with a gold buckle worn across his body so it hangs on his LEFT hip
```

- **Swatches:** skin #f1c9a0 · hair #7a3e1d · tunic #2e5fb8 · buckle #e8c24a
- **Reads as:** spiky hair, a blue tunic too big for him, the satchel.
- **Never:** cape, sword, armour, gold trim on the tunic, adult proportions.
- **Sheet:** from scratch; extra pose: walking with the ledger held in both arms.
- **Height:** 0.75 (chest-high to his father).

**`ARIN@19`** · issue 10

```text
exactly one young man of nineteen, lean and athletic, fair peach skin, determined brown eyes, spiky chestnut-brown hair, a royal-blue tunic with gold trim at the collar and hem, a red cape fastened at the throat with a round gold clasp, a brown belt, brown trousers and boots, a worn leather satchel with a gold buckle on his LEFT hip, and a short steel sword in his RIGHT hand
```

- **Swatches:** skin #f1c9a0 · hair #7a3e1d · tunic #2e5fb8 · trim #e8c24a · cape #b8322e
- **Reads as:** red cape over royal blue, spiky hair, sword in the right hand.
- **Never:** helmet, beard, shield, a second weapon.
- **Signature effect** (added in the panel when used): "a small warm flame floating above his open LEFT palm".
- **Sheet:** made from `ARIN@12` ("the same boy seven years older"), then compared with the game sprite.
- **Height:** 1.0, the series' reference height.

**`LYRA@11`** · issues 6, 7

```text
exactly one girl of eleven, small and wiry, pale peach skin with a few freckles, green eyes, long copper-red hair in a loose braid over her RIGHT shoulder, eyebrows slightly singed, a purple apprentice robe far too big for her with the cuffs scorched black and thin gold piping, a brown rope belt, brown boots, no hat
```

- **Swatches:** skin #f6d6b8 · hair #c9472f · robe #7b3fa8 · piping #f0d36a
- **Reads as:** copper braid, purple robe too big for her, scorched cuffs.
- **Never:** witch hat, staff, dark-red hair (that's Selene's colour).
- **Signature effect:** "a curl of smoke rising from her RIGHT fingertips".
- **Sheet:** from scratch.
- **Height:** 0.7.

**`LYRA@18`** · issue 10

```text
exactly one young woman of eighteen, slim, pale peach skin, green eyes, long copper-red hair loose past her shoulders, a tall pointed purple witch hat with a gold band and a bent tip, a purple robe with gold trim and a gold sash, brown boots, and a plain wooden staff in her RIGHT hand
```

- **Swatches:** skin #f6d6b8 · hair #c9472f · robe #7b3fa8 · trim #f0d36a
- **Reads as:** the pointed hat, copper hair, purple.
- **Never:** black hat, broom, a crystal on the staff (that is her mother's staff, which she gets later in the game).
- **Sheet:** made from `LYRA@11`.
- **Height:** 0.92.

**`SELENE@15`** · issues 6, 7, 9

```text
exactly one girl of fifteen, tall and very thin, pale peach skin, grey-violet eyes, long straight dark-red hair to her waist with a silver crescent hairpin on her LEFT side, a plum-purple dress with a high collar and magenta trim at the cuffs and hem, soft dark slippers
```

- **Swatches:** skin #f6d6b8 · hair #a03a2a · dress #3a2a5a · trim #c04aa8 · pin #c8c8d8
- **Reads as:** long dark-red hair, plum dress, silver crescent, her head tipped up to the sky.
- **Never:** hood, black clothing, staff, copper hair.
- **Sheet:** made from `LYRA@11` ("her older sister: taller, thinner, darker hair, the same nose"), so the sisters look related.
- **Height:** 0.88.

**`VESPER`** · issues 9, 10

```text
exactly one young woman of twenty-two with the same face as the girl in the reference, pale skin, pale pink glowing eyes, long straight dark-red hair falling from under a deep black hood lined with magenta, a black crescent hairpin on her LEFT side, a long black robe with magenta trim and a high collar, and a black staff topped with a pale pink crescent in her RIGHT hand
```

- **Swatches:** robe #1a1030 · trim #c04aa8 · glow #ffd0f0 · hair #a03a2a
- **Reads as:** the hood, the crescent staff, the pink glow in her eyes.
- **Never:** any warm colour on her, a smile with teeth, the silver hairpin.
- **Sheet:** made from `SELENE@15` ("the same girl seven years older"), then compared with the game's Vesper sprite.
- **Height:** 0.95.

**`KESTREL@14`** · issue 8

```text
exactly one wiry teenage boy of fourteen, tan-brown skin, sharp dark eyes, black hair pulled into a high ponytail, a smudge of soot on his LEFT cheek, a forest-green hooded jacket with the hood down and patched elbows, grey patched trousers rolled at the ankle, bare feet, and a ring of lockpicks on a cord around his neck
```

- **Swatches:** skin #c98e62 · hair #1f1b2e · jacket #2f6b4a · picks #c7c7c7
- **Reads as:** high ponytail, green hood, bare feet.
- **Never:** dagger (later), shoes, armour.
- **Open:** Kestrel is a boy (decided Dec 10). The game never said, so the canon sentence now states it.
- **Sheet:** from scratch.
- **Height:** 0.82.

**`OSWIN@younger`** · issue 8

```text
exactly one broad-shouldered man in his early forties, light tan skin, kind blue-grey eyes, completely bald, a short neat grey beard, a long white priest's robe with sea-blue trim and a sea-blue sash, a small brass bell hanging on his LEFT hip, simple sandals
```

- **Swatches:** skin #e2b48c · beard #d8d8d8 · robe #e9ecf2 · trim #3a8fd0
- **Reads as:** bald head and grey beard, white robe, the bell.
- **Never:** mace, armour, hood, hair on the head.
- **Sheet:** from scratch, then aged forward to check it matches the game's Oswin.
- **Height:** 1.02.

**`DAVIN`** · issues 6, 7

```text
exactly one man of about fifty, tall and lean, weathered fair skin with laugh lines, brown eyes, spiky chestnut-brown hair going grey at the temples, a short stubbly beard, a long dark-blue lamplighter's coat with brass buttons, a brown wool scarf, brown boots, a long wooden lighting pole with a brass hook in his RIGHT hand, and a thick leather ledger with brass corners under his LEFT arm
```

- **Swatches:** skin #f1c9a0 · hair #7a3e1d with grey #a0a0a0 · coat #24406e · brass #c0a040
- **Reads as:** the long coat, the hooked pole, Arin's hair gone grey.
- **Never:** cape, sword, hat.
- **Sheet:** made from `ARIN@19` ("his father, thirty years older, same hair and nose"), so father and son match.
- **Height:** 1.04.

**`ROWENA`** · issues 6, 7

```text
exactly one woman of about forty, tall, pale peach skin, green eyes, long copper-red hair in a loose knot, a deep purple robe embroidered with small orange flames along the hem, a gold sash, a wooden staff topped with a curled ember-orange crystal in her RIGHT hand, and a red leather book hanging from her belt on her LEFT hip
```

- **Swatches:** skin #f6d6b8 · hair #c9472f · robe #5a2a7a · flames #ff9a3a · book #a02a2a
- **Reads as:** flame-embroidered purple robe, the crystal staff, the red book.
- **Never:** witch hat, black clothing.
- **Sheet:** made from `LYRA@18` ("her mother, twenty years older").
- **Height:** 0.96.

**`MIRA`** · issues 6, 7, 10

```text
exactly one woman in her late thirties, average height, fair peach skin, warm brown eyes, long chestnut-brown hair tied back loosely, a rust-red long-sleeved dress with a white apron dusted with flour, simple brown shoes
```

- **Swatches:** skin #f1c9a0 · hair #7a3e1d · dress #a0503a · apron #ffffff
- **Reads as:** rust dress, white apron, Arin's hair colour.
- **Never:** robe, staff, jewellery.
- **Continuity:** in issue 10, add "a few grey strands in her hair".
- **Sheet:** made from `ARIN@19` ("his mother").
- **Height:** 0.9.

**`MAREN`** · issues 6, 7, 8, 10

```text
exactly one old woman in her seventies, small and slightly stooped, pale weathered skin, sharp grey eyes, white hair in a tidy bun, a purple robe with gold trim, a knitted grey shawl, and a gnarled walking stick in her RIGHT hand
```

- **Swatches:** skin #e8c0a0 · hair #e8e0d0 · robe #6a4a8a · trim #e8c24a
- **Reads as:** white bun, purple robe, the stick.
- **Height:** 0.8.

**`VANE`** · issue 8

```text
exactly one man of about fifty, broad and heavy-set, pale olive skin, narrow dark eyes, slicked-back grey hair and a sharp grey goatee, a dark brown armoured long coat with gold buckles and a high collar, black gloves, a short curved blade on his LEFT hip, and a small round buckler slung on his back
```

- **Swatches:** coat #3a2a1a · shadow #1a1008 · buckles #e8c84a
- **Reads as:** the armoured coat, the goatee, the gloves.
- **Never:** helmet, cape.
- **Height:** 1.0.

**`IVY`** · issue 6

```text
exactly one old woman, small, pale skin, grey-white hair in a bun, a lavender robe with a cream collar, a wooden whistle on a cord around her neck, holding up a lantern with pale moths circling it
```

- **Swatches:** hair #d8d8d0 · robe #6a5a8a · collar #ffe9a8

**`MITTENS`** · issues 6, 7, 10

```text
exactly one small orange tabby cat with a white chin, green eyes, a crooked tail tip and an expression of mild contempt
```

- **Continuity:** a half-grown kitten in issues 6 and 7, a grown cat in issue 10. She bites.

### Characters: Arc I

The two brothers must read as brothers at a glance: the same bronze skin, nose and jaw, but Ozymar is broad, bearded and warm-lit, and Orun is slender, beardless and cool-lit. Their crowns are two halves of one design: a gold band with sun rays rising on one side, and a silver band with a crescent rising on the other. Set side by side, they make one crown.

**`OZYMAR@young`** · issues 1–4

```text
exactly one tall man of thirty, broad-shouldered and regal, warm bronze skin, dark amber eyes, short black hair and a short black beard, long dark bronze robes embroidered with gold sun rays, a gold sash, sandals, a broad gold-hilted sword on his LEFT hip, and on his head the sun half of a crown: a gold band with straight sun rays rising on one side only
```

- **Swatches:** robes #3a2a10 · gold #e8c84a · light #ffb040 · skin #a8724a
- **Reads as:** half a sun-ray crown, a beard, bronze and gold.
- **Never:** a full crown, silver, blue light.
- **Sheet:** from scratch, compared with the game's Ozymar battle sprite.
- **Height:** 1.08.

**`OZYMAR@old`** · issue 5

```text
exactly one old king of about sixty, still broad but heavier, warm bronze skin, deep lines around dark amber eyes, a long grey beard to his chest, short grey hair, faded dark bronze robes with frayed gold embroidery, the gold sun half-crown dulled and dented, and a plain iron lantern held in his RIGHT hand
```

- **Sheet:** made from `OZYMAR@young` ("the same man thirty years older").

**`ORUN@young`** · issues 1, 2

```text
exactly one slender man of twenty-six, warm bronze skin, the same face as his older brother but softer and beardless, grey eyes, long straight black hair past his shoulders, long slate-blue robes embroidered with small silver stars, a silver sash, bare feet, and on his head the crescent half of a crown: a silver band with a crescent moon rising on one side only
```

- **Swatches:** robes #3a3a5a · silver #c8c8e8 · light #8ad8ff · skin #a8724a
- **Reads as:** half a crescent crown, long black hair, starry slate-blue robes.
- **Signature effect:** "the darkness at his feet curls up like a sleeping dog" (issue 1 only).
- **Never:** beard, gold, warm light on him.
- **Sheet:** made from `OZYMAR@young` ("his younger brother: slimmer, no beard, long hair").
- **Height:** 1.02.

**`ORUN@turning`** · issue 2, pages 1–3

```text
exactly one slender man with the same face as the reference, his bronze skin turning ash-grey at the edges, dark shadows under eyes that are going black, long black hair, slate-blue robes darkening to black at the hem, and the silver crescent crown grown larger and turning gold, too big for his head
```

- **Sheet:** made from `ORUN@young`; its face sheet shows the eyes going from grey to black.

**`ORUN@hollow`**, the Hollow King · issues 2–4

```text
exactly one tall gaunt figure with the same face as the reference gone ash-grey and hollow-cheeked, eyes completely black with violet pinpricks, long black hair drifting as if underwater, a void-black robe whose edges spread like folded wings, a huge jagged gold crown far too big for his head, three violet orbs circling him, and a long black sword in his RIGHT hand
```

- **Swatches:** void #120a20 · crown #e8c84a · orbs #8a3aff
- **Reads as:** the oversized gold crown, wing-like black robe, violet orbs.
- **Never:** warm light on his face, silver, a smile.
- **Sheet:** made from `ORUN@turning`, compared with the game's Hollow King sprite.
- **Height:** 1.25, taller than he was as a man.

**`HOLLOW@shadow`**, the Hollow King in Arc II · issues 7, 9, 10

In Arc II he is chained beneath the world, so he never appears in the flesh. He shows up as a shape in the dark:

```text
a vast silhouette of void-black smoke in the rough shape of a crowned king, no detail inside it, only the outline of a jagged gold crown and two violet pinpricks for eyes, with a thin violet rim of light along its edges
```

**`NEREUS`** · issue 2

```text
exactly one old king, tall and thin, pale skin with a faint sea-green tint, long white hair and beard to his waist, a crown of branching red coral, deep teal robes trimmed with pearls, a driftwood staff in his RIGHT hand
```

- **Swatches:** robes #1a5a6a · shadow #0a2a34 · glow #5af0d0
- **Height:** 1.05.

**`YSOLDE`** · issue 2

```text
exactly one young priestess of about twenty-five, slender, pale skin with a faint sea-blue tint, calm pale-green eyes, long straight silver-white hair, a deep teal robe with tide-green trim, and a circlet of small white shells
```

- **Swatches:** skin #d8eef2 · hair #f0f8ff · robe #1a5a6a · trim #5af0d0
- **Note:** this is how she looks as a ghost in the game, so the living Ysolde keeps the same face and colouring.
- **Height:** 0.9.

**`IONE@first`**, Ione's ancestor and Arc I's narrator · issues 1–5

```text
exactly one woman of about thirty, sturdy, light peach skin, calm brown eyes, ash-grey hair in a tight bun, a maroon robe with ember-orange trim, a short iron mace on her LEFT hip, and a tall staff in her RIGHT hand with a small brass fire bowl hanging from its hook, an open flame in it
```

- **Swatches:** skin #e8c8a8 · hair #d8d8e0 · robe #5a3a3a · trim #ff8a4a
- **Note:** made to look like Warden Ione in the game, so readers see the family line.
- **Height:** 0.92.

**`SULTANA@first`** · issue 5

```text
exactly one woman of about thirty-five, tall and composed, warm brown skin, dark eyes lined with kohl, long black hair under a sheer teal veil edged in gold, teal desert robes with gold embroidery, gold bangles on both wrists, and a round gold seal shaped like a blazing sun on a cord around her neck
```

- **Swatches:** skin #a8724a · hair #1f1b2e · robes #3a8a8a · gold #e8c24a
- **Note:** made to look like Sultana Imara in the game.

**`KINGS@first`**, the other first rulers · issue 3

Four figures who stand with Ozymar at the observatory. Each wears the colour of the Lantern their land will keep, and they stay secondary: seen from behind or in half shadow, never in close-up.

```text
four crowned rulers in long robes, one in ember orange, one in tide teal, one in stone grey, one in pale dawn gold, their faces half in shadow
```

### The Night and its creatures

**How the Night is drawn.** This rule matters more than any single creature, because the Night is in almost every issue.

- The Night is flat void black (#120a20) with a thin violet rim of light (#8a3aff) along its edges. It is never a soft gradient into darkness, so it can't be mistaken for ordinary shadow.
- It moves like ink poured into water, or smoke with weight.
- It has no eyes unless the Hollow King looks through it: then two violet pinpricks.
- Warm light pushes it back with a clean, hard edge, so a lantern's circle of light reads as a wall.
- Ordinary night is deep blue, never black. Black on a page means the Night.

Prompt words: `void-black darkness like ink in water, with a thin violet rim of light along its edges`.

**`SHADOW-HAND`** · issues 7, 9

```text
a long slender hand made of void-black smoke with a thin violet rim, its fingers far too long, palm open and turned upward, holding a small warm glow
```

**`ASTRAL-WYRM`** · issue 3

```text
a vast winged dragon made of the night sky, a long serpentine deep-navy body speckled with tiny stars, four clawed legs, two wide translucent wings like nebula clouds, a long trailing tail, and pale ice-blue glowing eyes and edges
```

- **Swatches:** body #1a2a5a · shadow #0a1028 · glow #9ad8ff
- **Reads as:** a starry body, ice-blue glow, enormous scale. Always shown with something for scale: a king, the dome.
- **Never:** fire, red or orange, scales drawn like a reptile's.

**`HOLLOW-KNIGHT`** · issues 2, 4 (the Hollow King's soldiers)

```text
a tall knight in dull purple-black plate armour, a closed helm with a narrow eye slit glowing violet, a black kite shield and a straight black sword, no face or skin visible anywhere
```

- **Swatches:** armour #3a3048 · shadow #1a1424 · glow #c070ff
- **Rule:** in crowds they are identical, like chess pieces. Faceless is the point.

**`LAMP-EATER`** · issue 7

```text
a tall ragged shape of grey-black smoke with long thin arms and a wide round mouth like a hole, with no eyes; every flame near it leans toward its mouth and goes out
```

- **Swatches:** body #4a4a6a · mouth #0a0a14
- **Rule:** shown only in glimpses in issue 7 (a shape at the edge of a lamp's light, then the lamps going dark one by one). Players meet it properly in the game.

**`WISP`**, the will-o-wisps that come out after the Ember goes dark · issues 7, 10

```text
a small floating flame of pale blue light with a darker blue core and a short wavering tail
```

- **Swatches:** #9ad8ff · #3a6aa0

**`GLOOMCAP`** · issue 10

```text
a squat mushroom creature as tall as a man, a broad purple cap spotted with pale lilac, a grumpy face under the cap, stubby legs, and glowing lime-green spores drifting from its gills
```

- **Swatches:** cap #5a2f7a · spots #e4d6f2 · spores #b6f25a
- **Note:** Vesper's spores in issue 10 are this same lime green, and the last panel before the game shows the first Gloomcap pushing up beside the dark Lantern. That is the game's first boss.

**`LANTERNMOTH`** · issues 6, 7, 10

```text
a big pale cream moth with soft feathery antennae, broad wings patterned like old lamp glass, and a faint warm glow in its body
```

- **Sizes:** palm-sized ones sleep on every lit roadside lamp; the old ones are the size of a pony.
- **Rule:** before issue 7, every lit lamp has two or three moths on it. After the night the lamps go dark, there are none in any panel until the game.

**`ROAD-MONSTERS`** · issue 10 (what crawls out of the wood)

The game's early monsters, so readers recognise them: `small round slimes, bats with ragged wings, and short green goblins with crude spears`.

### Places

Every place that appears in more than one panel gets:

- a canon sentence;
- an establishing plate for each time of day it's seen at;
- a **layout lock**: a simple top-down sketch (boxes and labels are enough) of where things stand, so the well never moves and the hall stays north of the square.

MOSS paints from words, so the place's canon sentence is what brings the same background back every time; the place sheet is the picture you judge panels against (and what the qwen engine would attach).

#### Arc I

**`WHITE-CITY`**, the brothers' capital · issues 1, 2 · plates: noon, dusk, night, Long Night

```text
a city of white sandstone terraces climbing a hill above a slow river, flat-roofed houses, wide stairways, palm and cypress trees, tall slender towers with gold tops, and long banners showing a gold sun and a silver crescent side by side
```

- **Layout lock:** the river at the bottom of the hill; the round coronation hall at the top; Orun's black tower on the eastern edge, alone.
- **Era rule:** there are no glass lanterns anywhere in Arc I before issue 4. Light comes from open fire bowls and braziers. The Lanterns are the first.

**`CORONATION-HALL`** · issue 1

```text
a round hall of white stone with a dome open to the sky, tall columns, gold mosaic floor, and two thrones side by side on a low dais, one of gold, one of silver
```

**`BLACK-TOWER`**, Orun's tower · issues 1, 2

```text
a tall slender tower of black stone at the edge of a white city, one high window lit with a cold blue light, and at its top a round bare room with a single high-backed throne
```

- From the game's memory scene: "a king alone in a black tower, under a crown far too big for him". That is issue 1's last panel and issue 2's turning point.

**`HILLTOP`** · issue 1

```text
a grassy hilltop above a white city at night, one old twisted tree and a flat stone, under a sky thick with stars
```

- From the game's memory scene: "two boys on a hilltop, under a sky full of stars". Use it as issue 1's opening flashback, with the brothers as boys (two extra sheets: `OZYMAR@boy`, `ORUN@boy`, made from the young sheets).

**`NERITH`** · issue 2 · plates: Long Night, going under

```text
a temple city of pale coral-pink stone on a sea cliff, round domes, carved shell arches, great doors of black coral carved with faces, and coral lamps glowing sea-green along every stair
```

- **Layout lock:** the temple at the cliff's edge, the palace behind it, the sea below and to the west.

**`OBSERVATORY`**, Starfall · issue 3 · plate: night

```text
a pale stone observatory on a small rocky island in a cold sea, a great dome carved with constellations, and inside it a huge lens of brass and crystal on a ring above a round stone brazier in the centre of the floor
```

- **Continuity:** the dome's door is carved with constellations. After issue 3 one star is missing from the carving, "as if someone pried it out", which is how players find it in the game.

**The four Lantern sites** · issue 4 (each also appears later)

- **`EMBER-SITE`**: `a clearing in a young forest of thin oaks, ferns and moss, a stone plinth in the middle`. In Arc II the forest is old and dense (see Whisperwood).
- **`TIDE-SITE`**: `a shrine of sea-worn stone on a rocky shore, steps leading down into the water, sealed by a standing curtain of seawater that shimmers like glass`.
- **`STONE-SITE`**: `rough-hewn shafts deep inside a mountain, tunnels lit by ember-red light, cart rails`. Later sealed behind great iron gates, and called Emberdeep.
- **`DAWN-SITE`**, the Hollow Spire: `a tall spire of black glassy stone on a bleak grey island, a door of black glass with a keyhole shaped like a rising sun, and at its very top an open platform where a lantern burns pale gold`.

**`CRATER`**, later the Crownfall Abyss · issue 4

```text
a deep round crater on a bare ash-grey island, thick grey mist pouring over its rim
```

**`LASTLIGHT`** · issues 4, 5

```text
a ring of low stone huts around a great stone brazier whose fire never goes out, inside a dome of golden light on the sea floor, with fish and kelp drifting just outside the light
```

**`DESERT-CAPITAL`**, where Mirage will stand · issue 5

```text
a palace of sand-coloured stone with gold domes beside an oasis of palm groves, in a red desert
```

**`TOMB`** · issue 5

```text
a great stone door half buried in sand at the foot of a red mesa, with a round hollow in its centre shaped like a blazing sun
```

**`AERIE`** · issue 5

```text
villages of wood and rope built on top of tall red mesas, long wind-banners, rope bridges between the mesas
```

#### Arc II

**`BRIGHTWATER`**, the square · issues 6, 7, 10 · plates: day, dusk, night (lamps lit), night (lamps dark), dawn

```text
a small farming village green with cobbled edges, timber-framed houses with thatched roofs, a round stone well in the centre, an inn with a hanging sign, a long stone hall with a slate roof and a tall arched window facing the green, and iron street lamps on wooden posts
```

- **Layout lock:** the well in the centre; Elder Maren's hall (the Hall of Lamplighters) on the north side, with a gate beside it; the inn to the east; Mira's house with the red door to the south; the road west toward Whisperwood; Rowena's cottage on the western edge.
- **Never:** stone towers, gold, palms, any building taller than two storeys.

**`LAMPLIGHTERS-HALL`**, inside · issues 6, 10

```text
a long wooden hall with a high beamed ceiling, shelves of old leather ledgers from floor to ceiling, a long table, a big stone fireplace, and the tall arched window looking out on the village green
```

- The Elder's records go back three hundred years, so the shelves are full.

**`MIRAS-HOUSE`**, inside and out · issues 6, 7, 10

```text
a timber-framed house with a red door and a flower box, inside a warm kitchen with a big hearth, a scrubbed wooden table, copper pots and bread on the side
```

**`ROWENAS-COTTAGE`** · issues 6, 7 · plates: dusk, burning, burnt

```text
a small stone cottage on the edge of a village, a crooked chimney, purple shutters, bundles of herbs hanging by the door, a black scorch mark on one wall, and a low flat roof a girl could sit on
```

**`ROAD-LAMPS`**, the four roads · issues 6, 7, 10

```text
a dirt road between green fields and low stone walls, with a small iron roadside lamp on a wooden post: four glass panes and a little peaked roof
```

- **Continuity:** there are twelve lamps across the four roads. Panels say which one in `notes` ("the first lamp on the west road"), so issue 6 can show Davin lighting the first and issue 7 can show them going dark in order.

**`WHISPERWOOD`** and **`EMBER-CLEARING`** · issues 6, 7, 10

```text
an old dense forest of twisted oaks and ferns, moss on everything, paths made of roots, and in a round clearing at its heart a tall iron lantern on a mossy stone plinth
```

- **States:** lit (steady orange); dimming (issue 7); lit again, then smothered in lime-green spores and dark (issue 10).

**`EMBER-CAVES`** · issue 7 (Rowena seals it; the game opens it)

```text
a cave mouth in rocky hills, glowing orange from inside, with a curtain of fire across the entrance and carved marks above it
```

- Any words carved above the door ("Only my daughters' flame may pass") are lettered as a layer, never painted.

**`IRONHOLD`** · issue 8 · plate: night with every lamp failing

```text
a mining town of grey stone and black iron built into a mountainside, smoking chimneys, forge-red light in the windows, a jail with a heavy iron door, and great iron gates sealing a tunnel into the mountain
```

**`UNDERCITY`** · issue 8

```text
tunnels and old cellars beneath a mining town turned into a hidden town, rope bridges, stacked crates, candle stubs in bottles, and a guild hall with a long table covered in stolen purses
```

**`PORT-HALDEN`** · issue 8 · plate: fog at night

```text
a harbour town of whitewashed houses with blue roofs, wooden piers and fishing boats, gulls, and a small chapel of grey stone with a bell tower facing the sea
```

**`VOID`**, where Selene wakes · issue 9

```text
a black nowhere with no floor and no stars, the only light coming faintly from the girl standing in it, and far away two violet pinpricks
```

**`SPIRE-TOP`** · issue 9

```text
the open top of a black glass spire under a starless sky, a pale gold lantern burning at the centre, the grey sea far below
```

### Props and the Lanterns

Props drift almost as badly as faces: a staff that changes its top, a book that changes colour. Each important prop gets its own small reference sheet (front, side, in a hand) and its canon sentence is added to any panel it appears in.

**The Lanterns** · the series' signature object

All four share one design and differ only in the carving on their plinth and the colour of their flame:

```text
a tall four-sided iron lantern taller than a man, with a pointed iron cap and a ring at the top, thick panes of old glass, standing on a carved stone plinth
```

| Lantern | Flame colour | Plinth carving | Where |
| --- | --- | --- | --- |
| Ember | warm orange #ff9a3a | oak leaves and acorns | Whisperwood |
| Tide | sea-green #5af0d0 | waves and shells | Sunken Shrine |
| Stone | deep red-orange #ff6a2a | picks and cut stone blocks | Emberdeep |
| Dawn | pale gold #ffe08a | rising sun rays | top of the Hollow Spire |

Other flames, for consistency: Ozymar's sun flame amber gold #ffc04a; the Fifth Flame pale ice blue #a8d8ff; the Night's own light pale violet #b8a8ff. **A Lantern's state is always stated in the prompt:** lit, dimming, or dark. A dark Lantern has cold grey glass and no glow at all.

**`CROWN-HALVES`**, the Crown of Dusk & Dawn · issues 1, 2

```text
the sun half: a gold band with straight sun rays rising on one side only; the crescent half: a silver band with a crescent moon rising on one side only; when set side by side they form one round crown, half gold and half silver
```

**`HOLLOW-CROWN`** · issues 2–4

```text
a huge jagged crown of gold far too big for any head, cracked through, its spikes uneven, with a faint pink-violet glow in the cracks
```

- Swatches: gold #e8c84a · glow #ff5ac8

**`LAMPLIGHTER-FLAME`** · issues 2, 10

```text
a small warm flame the size of a candle flame floating just above an open palm, gold at the core and orange at the edge, casting light on the face above it but not burning the skin
```

**`DAVINS-POLE`** · issues 6, 7

```text
a long wooden lighting pole as tall as a man, with a brass hook and a small brass snuffer cone at the top
```

**`LEDGER`**, Father's Ledger · issues 6, 7, 10

```text
a thick brown leather book with brass corners and a leather strap, its pages filled with tiny unreadable scribble marks
```

**`ROADSIDE-LAMP`** · issues 6, 7, 10

```text
a small iron lamp on a wooden post, four glass panes and a little peaked iron roof, a warm flame inside
```

**`GRIMOIRE`**, Mother's Grimoire · issues 6, 7

```text
a red leather book with a gold flame emblem on the cover and a brass clasp
```

**`HEARTHSTAFF`**, Rowena's staff · issues 6, 7

```text
a wooden staff topped with a curled ember-orange crystal held in carved wooden fingers
```

**`CRESCENT-ROD`** · issues 9, 10

```text
a black staff topped with a pale pink crescent that glows faintly
```

**`SUN-SEAL`** · issue 5

```text
a round gold disc shaped like a blazing sun, big enough to fill two hands
```

**`AURORA`**, Ozymar's skyship · issue 5

```text
a wooden skyship with a gold-painted hull, three white sails spread like wings, and a sun-shaped figurehead at the bow
```

**`LASTLIGHT-LAMP`**, the Order's lantern · issues 4, 5

```text
a small brass lantern hanging from the hook of a tall staff, with a flame that burns ember orange
```

**Smaller props**, cast entries of their own in `project.yaml`: Kestrel's lockpicks (a ring of thin steel picks on a cord), Oswin's bell (a small brass hand bell), Ivy's moth whistle (a carved wooden whistle), Vane's marker (a brass token stamped with a key). Selene's silver crescent hairpin is part of her own description.

### Eras

The two arcs must look like different ages of the same world. Each era has its own words, added to every prompt in that arc, and its own negatives.

|  | Arc I: the age of kings | Arc II: seven years ago |
| --- | --- | --- |
| Building | white sandstone, gold domes, columns, mosaic, coral (Nerith) | timber frames, thatch, fieldstone, slate, iron |
| Light | open fire bowls, braziers, torches; no glass lanterns until issue 4 | iron street lamps and roadside lamps with glass, hearths, candles |
| Clothing | long robes, sashes, sandals, bare arms, gold jewellery | wool and linen, aprons, coats with buttons, boots, scarves |
| Colour | white, gold, bronze, sea teal; night skies full of stars | warm browns and greens, amber lamplight, deep blue nights |
| Era words | `ancient kingdom, timeless mythic age` | `quiet farming kingdom, lived-in and worn` |
| Era negatives | glass lantern (before issue 4), buttons, boots, thatch, iron street lamps, hats | gold domes, palms, sandals on villagers, armour on villagers |

**Before and after.** Arc II has a hard line in the middle of issue 7. Before it, the roadside lamps are lit and have moths on them, the Ember Lantern glows, the fields are green and Rowena's cottage stands. After it, the lamps are dark with no moths, the cottage is a burnt shell, and dusk feels colder. Every Arc II panel with a lamp in it says which side of the line it's on in `notes` ("roadside lamps lit, moths on them" or "roadside lamps dark, no moths"), so a "before" panel can't slip into an "after" page.

### Background people

Background figures are described by role and clothing in the extras line, painted smaller and less detailed than the leads, and never share a lead's signature look.

- **No background figure** may have a red cape, a pointed purple hat, long copper or dark-red hair, a black hood, a bald head with a grey beard, or a green hooded jacket with a high ponytail. These go in the extras' negatives automatically whenever a lead is in the panel.
- **White city (Arc I):** courtiers in white and gold, servants in undyed linen, guards in bronze scale with tall spears.
- **Orun's household:** robes of ash grey and maroon, many carrying small fire bowls on staffs.
- **Nerith:** people in teal and pearl, shell jewellery.
- **Brightwater:** farmers in browns and greens, aprons, straw hats; children with wooden toys; a guard in a steel helm and a blue-grey tabard.
- **Ironhold:** miners with soot on their faces, stocky dwarves with braided red beards, guards in steel helms.
- **Undercity:** thin children in patched clothes, thieves in dark hoods with green trim.
- **Port Halden:** sailors in blue shirts and white caps, fishwives, gulls.

### Light and colour on the page

- **One key light per panel,** named in the prompt: a lantern, a hearth, the moon, the sun, the Lamplighter's flame. Lantern light is warm and falls off in a circle.
- **Night is deep blue, not black.** Black is kept for the Night itself.
- **Each issue's light** (from the issue table) is the default mood line for every panel in it. A panel can only break it on purpose, for a flashback or a reveal.
- **Flashbacks** are painted in faded, slightly yellowed colour with softer ink, so readers know at once they're in the past. The words `faded memory, softer lines, muted colour` are added to the prompt.
- **Warm against cold** carries the story: warm light is safety, family and the Lanterns; cold light is loss; violet is the Night. Never give the Night a warm colour, and never put violet light on a hero unless the Night is touching them.

### Faces and acting

- **Expressions come from the face sheet,** named plainly in \`art\` with the same words each time (afraid, laughing, furious); the sheet's head close-ups show how the face should look.
- **Big feelings go in the body first:** shoulders, hands, how far apart people stand. Close-ups are saved for the few moments that need them (Selene taking the hand, Arin with the ledger at dawn, Orun's eyes turning).
- **Children act like children:** Arin at 12 runs ahead, Lyra at 11 can't sit still, Selene at 15 is always half somewhere else.
- **Hands stay simple:** small in wide shots, holding a named prop in close shots, and out of frame when a hand doesn't matter. Every visible hand has a job.

### Before you approve a sheet

- [ ] Every clause of the canon sentence is visible on the sheet.
- [ ] Props are in the stated hand and on the stated side, from the character's point of view.
- [ ] The colours match the swatches by eye.
- [ ] The face matches the sheet it was made from (for later ages and family members).
- [ ] The height matches the line-up.
- [ ] No text, logos or stray symbols anywhere on the sheet.

## The ten issues

Each issue is a cover, 8 story pages of about 4 panels, and a back-cover ad. Each has one dominant light, so the ten covers read as a set, and each ends on a game hook.

| # | Title | Light | Game hook it sets up |
| --- | --- | --- | --- |
| 1 | Two Halves of One Crown | Gold day, indigo night, split down the page | Crown of Dusk & Dawn; Orun's lullaby |
| 2 | The Long Night | Starless black, one coral glow | Nerith, Nereus, Mother Ysolde |
| 3 | The Fifth Flame | Cold starlight, violet | Starfall Observatory, the fifth star, the Astral Wyrm |
| 4 | A Cage of Light | Four lantern colours: ember, tide, stone, dawn | The four Lanterns; Lastlight under the sea |
| 5 | Bound Beneath the Sand | Desert sunset to tomb dark | Tomb of the First King, the *Aurora*, the Sun Seal |
| 6 | The Lamplighter's Rounds | Warm amber dusk, lamps coming on | Father's Ledger, the 12 roadside lamps, lanternmoths |
| 7 | The Night Mother Died | Fire orange against Hollow-black | Mother's Grimoire, the Lamp-Eater, Vesper's origin |
| 8 | Small Lights | Ironhold forge red; Port Halden fog grey | Vane, the Undercity, Tessaly's bell |
| 9 | Herald | Black and magenta, no warm colour at all | Vesper, the Hollow Spire, Vesper's Echo |
| 10 | The Ember Goes Out | Green spore glow over Whisperwood | The game's first scene |

### Arc I · The Crown of Dusk and Dawn

**#1 Two Halves of One Crown.** Two brothers are crowned together and split the world between them.

1. Narration from Ione's ancestor: before the Lanterns there was one crown. A city of white stone at noon.
2. The coronation: Ozymar takes the sun half, Orun the crescent half. The crowd cheers for Ozymar.
3. Night: Orun walks the city singing; the dark curls at his feet like a dog; children fall asleep.
4. Orun's household (the future Ashen Order) learns the song for three voices: dawn, flame, dusk.
5. The brothers argue, laughing, about who got the bigger half. Ozymar: *"You take the night, Orun. You're better at it."*
6. Years pass in four panels: Ozymar's day grows grand; Orun's nights grow longer.
7. Alone in a black tower, the crescent half-crown is a little bigger than it was.
8. Last panel: the crown whispers. Orun's eyes, for one frame, go black.

**#2 The Long Night.** The crown takes Orun, and the world goes dark.

1. Orun stops singing. Nights stretch to two days, then three.
2. Orun: *"Brother, it's whispering. It wants all of it now. The day, too."*
3. The Hollow King rises; the sun half-crown cracks on Ozymar's head.
4. Nerith by coral light: King Nereus fears the world will forget them.
5. Mother Ysolde leads the hymn; Nereus asks the sea to remember them.
6. Splash: the sea rises and Nerith goes under, lit from inside.
7. Ozymar on a cliff in total dark, holding a single flame in his palm: the first lamplighter's flame.
8. Last panel: he closes his hand, and the light leaks between his fingers.

**#3 The Fifth Flame.** The first kings try to fix the sky and lose the fifth star.

1. The observatory on a small western island; the first kings and queens gather around a great lens under a dome carved with constellations.
2. To make the cage unbreakable, they draw a fifth flame down from the stars: small, white, ice-blue at the edges.
3. It burns too bright to hold, and inside it, faintly, something whispers.
4. The flame gutters; the lens cracks; above them one star of the Lamplighter constellation goes dark.
5. The kings call a great wyrm of starlight down from the sky and charge it to guard the ashes.
6. The Astral Wyrm coils around the cold brazier. The kings leave; Ozymar is the last to go.
7. In a pinch of the ash he carries away, Ozymar sees how to build a lantern.
8. Last panel: the first Lantern frame, empty, on an anvil.

**#4 A Cage of Light.** Ozymar lights four Lanterns, knowing who they will chain.

1. Ember: lit in Whisperwood, a forest that will grow up around it.
2. Tide: lowered into the Sunken Shrine by Nerith's last priests.
3. Stone: carried into the deep shafts that will become Emberdeep.
4. Dawn: lit at the top of a black spire on the Isle of Dusk. It is the cage's lock: the Hollow King's prison, and one day, if it goes out, his throne.
5. Splash: four lights on the map, and the Night pulled down beneath the world between them.
6. A crater on a far island, where Ozymar knows the crown will one day fall; Orun's household swears to watch it.
7. Ozymar seals them under the sea in a bubble of his own light: Lastlight's fire is lit.
8. Last panel: Ione's ancestor writes the first line of the Order's record.

**#5 Bound Beneath the Sand.** The gods bind Ozymar beneath the sand for the flame he could not keep.

1. Old Ozymar in his desert capital, where Mirage will one day stand. Four Lanterns burn; the fifth star is still dark.
2. Judgement: the gods speak in pillars of sunlight, never faces. For the flame he could not keep, he will keep watch beneath the sand.
3. He beaches his skyship, the *Aurora*, in the dunes; her crew walk to the mesas and found Aerie.
4. He gives the Sun Seal to the first of the Sultanas: the tomb opens only for lamplighters.
5. A memory of Orun alone in his black tower. Ozymar: *"Then I will build you a cage of light. And I will hate myself for it, every day, for as long as it holds."*
6. He walks into the tomb with a lantern. The stone door grinds shut; sand pours over the sun-shaped hollow.
7. A thousand years of quiet, in four small panels across the four Lanterns.
8. Last panel: a lamplighter's hand lights a street lamp in Brightwater, seven years before the game.

### Arc II · Seven Years Dark

**#6 The Lamplighter's Rounds.** An ordinary evening in Brightwater, with everything the game has lost still in it.

1. Narration from Elder Maren: seven years ago, Brightwater still had a lamplighter. Dusk over the square.
2. Davin and twelve-year-old Arin set out on the rounds; Davin's ledger, his hooked pole.
3. Roadside lamp after roadside lamp; lanternmoths gather on each one.
4. Davin: a lamplighter who only lights the big flames has forgotten what the job is for.
5. Rowena's cottage: Lyra singes her eyebrows practising; Selene on the roof, watching the stars.
6. Selene: *"The Lanterns sing at night. Can't you hear them?"* Lyra can't.
7. Rowena gives her red-bound grimoire to Mira, Arin's mother, and makes her promise to keep it until the Lanterns are lit again.
8. Last panel: far off in Whisperwood, the Ember Lantern flickers once.

**#7 The Night Mother Died.** The Night reaches for the Ember Lantern, and the heroes lose everything.

1. Midnight: the sky over Whisperwood goes hollow-black. Davin and Rowena run for the wood.
2. They hold the Ember Lantern together: his flame, her fire.
3. Back home, a spark from the hearth: the cottage burns. Mira pulls Lyra out.
4. Selene hears a kind voice from the dark, calling her by name. She follows it into Whisperwood.
5. At the Lantern: Davin and Rowena push the Night back. It costs them both (in silhouette, in light).
6. All along the four roads, the twelve lamps go dark; the lanternmoths fly off into the wood.
7. Selene at the edge of the clearing; a hand of shadow offers her mother back.
8. Last panel: Arin, twelve, at dawn, holding his father's ledger. Narration: *Selene disappeared seven years ago. The night your mother died.*

**#8 Small Lights.** The same night, two more of the heroes begin.

1. Ironhold at midnight: every street lamp fails at once.
2. The Undercity: Vane's Guild hall; fourteen-year-old Kestrel counts the stolen purses.
3. Vane orders Kestrel to take the youngest kids out in the dark to work.
4. Kestrel refuses, picks the lock of the Guild's back door with a fish bone.
5. Out into the dark city; Vane's marker left on the table, unpaid.
6. Port Halden in fog: Oswin, younger, rings the chapel bell for a ship lost at sea.
7. That night Oswin dreams of lanterns going dark one by one.
8. Last panel: Oswin writes his first letter to Elder Maren.

**#9 Herald.** Seven years in the dark, told by the girl who lived them.

1. Selene wakes in a black place with no stars. The voice is kind.
2. The Hollow King teaches her the dark's spells: Shadow Bolt, Hush.
3. Each year he promises her mother back; each year a little more of Selene goes.
4. She learns to turn the dark's spells back on it, in secret (*"I know his tricks, because I used most of them"*).
5. The Hollow Spire: she is given the black hood and the Crescent Rod.
6. *"Selene is gone. I am Vesper, herald of the Hollow King."*
7. She looks once at Brightwater from far away, and doesn't go.
8. Last panel: the Hollow King: *"Three flames remain, and the Night is patient."* He points her at Whisperwood.

**#10 The Ember Goes Out.** The night the game begins, told up to its first line.

1. Brightwater seven years later; Arin, now the young lamplighter, lights the Lantern hall's lamp.
2. Lyra, a flamecaller now, and Pip with Mittens the cat, in the square.
3. Maren reads Oswin's latest letter: lanterns going dark in his dreams.
4. Whisperwood: Vesper walks to the Ember Lantern.
5. She smothers it in spores. *"It has waited a thousand years. It can wait a little longer."*
6. Splash: for the first time in a thousand years, the Ember Lantern goes out.
7. Things crawl up out of the wood; the cows stop giving milk.
8. The game's first scene as a splash: *"Arin! Did you see the sky over Whisperwood?!"* Back cover: Play Lanternfall free.

## Art direction

The comic is a warm storybook fantasy comic, not pixel art: clean ink line, flat colour and glowing light, in the game's own palette. It shares its character references with the game's ComfyUI art replacement, so a hero looks the same on a sprite sheet and on a page.

**Style words** (in every prompt, word for word, versioned as `style v1`):

```text
comic book panel art, a warm storybook fantasy adventure comic, clean confident black ink outlines with varied line weight, flat cel colours with soft painted shading, glowing warm lantern light against deep blue night, 1990s fantasy comic look, detailed backgrounds, no text, no letters, no speech balloons, no captions, no sound effects, no panel borders
```

**Negative** (`negative v1`): text, letters, words, signature, watermark, logo, speech bubble, caption box, sound effect lettering, panel borders, multiple panels, comic page layout, photorealistic, 3D render, anime style, manga, chibi, glossy digital painting, extra fingers, deformed hands, different face, inconsistent costume, writing on clothing, signs with words, modern clothing. Each arc adds its era words with `style_extra` and `negative_extra`, and each character adds their never list.

**Palette.** Night blue, lantern gold, ember orange, tide teal, stone grey, dawn pink, and Hollow-black (a flat black with a violet edge) for the Night. Hero colours are taken from the game's data: Arin's blue and gold with a red cape, Lyra's purple and copper, Selene's plum and magenta, Oswin's white and sea-blue, Kestrel's green. The Night is never given a warm colour.

**Light per issue** is in the issue table above; it goes into every panel's `mood` line, so pages of one issue match and covers of different issues don't.

**Panel grammar.**

- 1 to 6 panels a page, usually 4, on a three-tier grid. A splash only for a reveal (Nerith going under, the Ember going out).
- One idea per panel. The last panel of a right-hand page makes the reader turn.
- Lights are always lit or out on purpose: a lantern in a panel is stated as lit or dark in its prompt.
- Leave a calm area at the top of any panel with words; balloons go there.

**Lettering.** Comic Neue Bold for speech, Bangers for sound effects (both already in your comic templates, OFL licensed). Arc I captions are parchment with a sun-and-moon corner mark; Arc II captions are cream with a small lantern. The Hollow King speaks in black jagged balloons with white type; Vesper in black balloons with a magenta edge; Orun's song in italic with notes. All lettering is drawn from data, never painted by the AI.

## ComfyUI pipeline

The comic is made with **Comic Studio** (github.com/CptNope/Comic-Studio) and your local ComfyUI, the setup that made the WALLROT comics. The Lanternfall comic is a Comic Studio project folder, `comics/first-flame/` in the Laternfall repo, which you copy into Comic Studio's `comics/` folder. Steps 1 to 3 happen once for the series; steps 4 to 8 for every issue.

```mermaid
flowchart TD
  A["1 · Series canon<br/>project.yaml: every look, place, never list and name"] --> B["2 · Reference sheets<br/>MOSS turnarounds; later looks drawn from them; you choose"]
  B --> C["3 · Face cards<br/>faces.py cards: an ID card per chosen character sheet"]
  C --> D["4 · Issue script<br/>issue.yaml: shot, cast@age, place, mood, notes, balloons"]
  D --> E["5 · Paint overnight<br/>MOSS-Image, 3 takes per panel, queued"]
  E --> F["6 · Pick by likeness<br/>faces.py plan: best faces win; weak faces get the face fix"]
  F -- "weak face: new take" --> E
  F --> G["7 · Studio fixes<br/>pick, reframe, drag balloons, reword, repaint"]
  G -- "repaint a panel" --> E
  G --> H["8 · Exports<br/>print and reader PDFs; CBZ, web reader, social slides"]
```

### Once per series

1. **Series canon.** `project.yaml` holds the look (`style`, `negative`), every description (54 cast entries: people at each age, creatures, props; 28 places), each character's never list (`cast_avoid`) and every name the model must not see (`names`). Every issue is painted from it, so nothing is copied between issues.
2. **Reference sheets.** 79 sheets, described in `_cast/cast.json` and painted with MOSS-Image as turnarounds (places as wide views), three takes each. You choose one of each in the studio's Bible. Later looks and relatives are drawn from chosen sheets with Qwen-Image-Edit, so faces carry over. Nine sheet jobs in `_cast/jobs/` run in stages A to I, and each stage waits for you to choose the sheets it draws from. At a minute or two a take, that's a few overnight runs.
3. **Face cards.** `faces.py cards` turns each chosen character sheet into a face ID card. Creatures, props and places are skipped by their kind. Rebuild the cards after changing a character sheet.

### Every issue

4. **Script.** `issue.yaml` lists pages and panels: `art` (the shot first, no names), `cast` (people at a given age, creatures, props), `place`, `mood`, `notes` for continuity, and the captions, balloons and sound effects. `style_extra` and `negative_extra` add the arc's era words. `comic.py check` prints every prompt and warns about anything that would drift.
5. **Paint overnight.** MOSS-Image, three takes per panel, queued with `Make comic.bat` or a queue job. At 1 to 2 minutes a take on your 8 GB laptop, a 33-panel issue takes about 2 to 3 hours.
6. **Pick by likeness.** `faces.py plan` scores every take against the face cards of the panel's cast (worked out from `cast`, so there's no refs list to keep), penalises a take that shows the same face twice, and picks the best. Faces below 0.30 can be redrawn with the face fix, which repaints only that area with Qwen-Image-Edit.
7. **Studio.** Build with `--quick` and open the editor. Review every page (the face picker judges likeness, not storytelling): pick takes, reframe, drag balloons and re-aim tails, change words, add direction, and paint 1 or 3 new takes of a panel or a whole page. Edits are kept in `edits.json` and survive every rebuild.
8. **Exports.** Comic Studio builds the print PDF (with bleed), the reader PDF, the cover and the back-cover ad. A CBZ is a zip of the built pages. The web reader for GitHub Pages and the game's shelf, and social slides, are small extra steps (Comic Studio's roadmap has webtoon and social cuts).

**Repainting one cell.** In the studio, use a panel's **Paint 1** or **Paint 3**, or queue `{"cmd": "pipeline", "config": "comics/first-flame/01-two-halves/issue.yaml", "only": ["p03_2"], "skip_finalize": true}`. New takes never replace old ones.

**Why panels aren't drawn from the sheets.** On WALLROT, Qwen-Image-Edit drawing whole panels from sheets gave duplicate people and copied backgrounds. So MOSS draws, Comic Studio chooses by likeness, and Qwen only redraws a weak face or makes a sheet from a sheet. Training character LoRAs from approved panels is an option later, if likeness picking isn't enough.

## No-drift system

Drift happens when anything about a character, place or style is retyped, re-rolled or remembered instead of read from one source. In Comic Studio nothing is: every prompt is built from the series canon, and `check` warns before anything is painted.

### What keeps it the same

| Lock | Where it lives | What it stops |
| --- | --- | --- |
| One canon for the series | `project.yaml`: characters, places, style, negative | Issue 7 described differently from issue 1. `check` lists any issue that replaces a description |
| One cast name per look | `ARIN@12`, `ARIN@19`, `ORUN@turning` | A description edited between issues |
| Sheets you chose | `_cast/sheets/<id>.png`, old versions kept | A sheet quietly changing; new paintings never replace a sheet until you choose them |
| Later looks drawn from earlier sheets | Start from another sheet, or `sheets.py edit --from-sheet` | Grown Arin not looking like young Arin |
| Face cards and likeness picking | `_cast/cards/`, `faces.py plan` | The wrong face winning a panel |
| Never lists | `cast_avoid` | Arin with a helmet, Vesper in warm colours |
| Names kept out | `names:` | Names painted as gibberish text |
| Era words | `style_extra` and `negative_extra` in each issue | Glass lanterns in Arc I, gold domes in Brightwater |
| A seed per panel and take | Comic Studio hashes series, issue, panel and take | A rebuild painting different panels |
| One workflow file | `moss-comic_api.json` | A ComfyUI change altering the look (keep a copy with the project) |

### The continuity ledger

The series bible the studio shows (`_cast/comic-bible.md`) has a ledger of what changes inside the story: Orun's crown growing, the lamps going dark in issue 7, Lyra's singed eyebrows, Mittens growing up. Each panel carries the state it needs in `notes` (or in `mood` for light), so the state is in its prompt.

Sides are named from the character's own point of view in capitals ("the satchel on his LEFT hip"); a mark on the wrong side is fixed by mirroring the sheet, not by asking the model.

### What `check` warns about

- An issue replacing a series description or never list.
- `refs` naming a sheet that doesn't exist, and cast with no sheet yet.
- A name from `names:` inside a prompt.

It also prints every prompt, and reading them before a run is the best check of all.

### After painting

- Every take's faces are scored against the cards; the best take is picked, the same face twice is penalised, and weak faces are listed for the face fix.
- `out/report.txt` lists panels where lettering covers too much.
- Not automatic yet: costume colours against the swatches, stray text and style. These stay a human check in the studio, and would make good Comic Studio additions.

## Repo and page spec

### Where the files live

The project lives in the Laternfall repo at `comics/first-flame/`: the canon, the sheet descriptions, the bible, the sheet jobs and the issue scripts. Copy it into Comic Studio's `comics/` folder to paint. Takes, chosen sheets, face cards and built pages stay on your laptop in Comic Studio's folder, because they run to gigabytes; approved sheets and finished pages can be committed later.

```text
comics/first-flame/
  project.yaml            the series canon: style, negative, characters, places, cast_avoid, names
  README.md               setup and the order of work
  _cast/
    cast.json             what each of the 79 reference sheets shows
    comic-bible.md        the series bible the studio shows (press B)
    jobs/                 the sheet paintings, stages A to I
    sheets/ sheet-takes/ cards/      made on your laptop
  01-two-halves/
    issue.yaml            the pilot script: cover, 8 pages, 32 panels, back-cover ad
    panels/ out/ edits.json          made on your laptop
```

### One panel of the pilot

```yaml
- art: "medium shot: the younger brother walks singing down a narrow street, and the darkness follows at his heels, curling around his bare feet like a big sleeping dog"
  cast: [ORUN@young, NIGHT]
  place: white_city
  mood: "deep blue night, a faint ice-blue glow around him"
  say: ["ORUN~@0.4: Hush now, hush. The dark is only resting."]
```

No looks, no style and no names in it: those come from `project.yaml`. Balloons name the speaker (`ORUN`), and `@0.4` aims the tail; the studio lets you drag it anywhere.

### Commands

| Command | What it does |
| --- | --- |
| `python comic.py check comics/first-flame/01-two-halves/issue.yaml` | Prints every prompt and the consistency warnings; paints nothing |
| Queue `{"cmd": "pipeline", "config": "comics/first-flame/_cast/jobs/A-arc1-people.sheets.json"}` | Paints one stage of sheets |
| `python sheets.py use comics/first-flame orun_young 2` | Makes take 2 the sheet (or **Use this** in the studio) |
| `python faces.py cards comics/first-flame/_cast/sheets comics/first-flame/_cast/cards` | Face ID cards from the chosen character sheets |
| Queue `{"cmd": "pipeline", "config": "comics/first-flame/01-two-halves/issue.yaml", "skip_finalize": true}` | Paints every panel without art, three takes each |
| `python faces.py plan comics/first-flame/01-two-halves` | Picks takes by likeness and lists weak faces |
| `python comic.py build comics/first-flame/01-two-halves/issue.yaml --quick` | Builds the pages for the studio |
| `Edit comic.bat` | Opens the studio |
| `python comic.py build comics/first-flame/01-two-halves/issue.yaml` | The final build, with print and reader PDFs |

## Game tie-ins

The comic should send readers to the game and give players a reason to read the comic, without making either one required.

### Inside the game

- **A reader shelf in the Hall of Lamplighters.** A bookcase in Brightwater opens an in-game comic reader. Pages load from GitHub Pages when opened, so the game download doesn't grow. Issues appear on the shelf as they're released.
- **Lore links in the codex.** Items that the comic shows being made or lost get a "Read the story" line: the Crown of Dusk & Dawn (#1), the Endless Wick (#2), the Sun Circlet and Sun Seal (#5), Father's Ledger (#6), Mother's Grimoire (#7), the Crescent Rod (#9).
- **Orun's Lullaby.** The three-voice song from #1 becomes a music-box track in Brightwater, and the Lastlight hymn quotes it.
- **A "Well Read" trophy** for opening all ten issues in the reader, and a small cosmetic: Davin's old lamplighter's coat for Arin.
- **Easter eggs going the other way.** Comic panels hide things players will recognise: Mittens in every Brightwater scene, the twelve roadside lamps in the right places, Tessaly's bell in the grotto.
- **The last page of #10 is the game's first scene,** with the same line of dialogue, and the game's title screen can offer "Read the prequel" to new players.

### Releases

- **A companion itch.io page** for the comic, free with a donation option, linked from the Lanternfall page; a devlog post per issue on both.
- **jeremyanderson.tech:** a page for the series inside the Lanternfall section, with the web reader embedded.
- **GitHub releases:** each issue's reader PDF and CBZ attached to a release in the comics repo; the game's release notes mention the new issue.
- **Back-cover ads:** each issue's back cover advertises the game (or a specific area: the Ember Caves after #7, Nerith after #2), with the itch link and a QR code.
- **Discord:** a #lanternfall-comic channel for release posts and reader comments.
- **Social:** four square slides per issue (cover, two key panels, "play free"), posted with the AI label where the platform asks for one.

## Schedule

The pilot takes longest because it sets the look: the Arc I sheets (stages A to E) take a few overnight runs plus your choosing, then the pilot paints in one night. After that an issue takes one night of painting plus two or three evenings in the studio, so a two-week release pace leaves slack. Arc II's sheets (stages F to I) are made while Arc I is coming out.

```mermaid
gantt
  title Ten issues by mid-May, one every two weeks after a January pilot
  dateFormat YYYY-MM-DD
  axisFormat %b %d
  section Setup
  Bible + Arc I sheets      :2026-12-14, 2026-12-20
  Pilot painted             :2026-12-21, 2026-12-27
  Pilot in the studio       :2026-12-28, 2027-01-09
  Issue 1 out               :milestone, 2027-01-10, 0d
  section Arc I
  Issues 2-5, biweekly      :2027-01-11, 2027-03-06
  Arc II sheets             :2027-02-22, 2027-03-06
  Arc I complete            :milestone, 2027-03-07, 0d
  section Arc II
  Issues 6-10, biweekly     :2027-03-08, 2027-05-15
  Issue 10 out              :milestone, 2027-05-16, 0d
```

| When | Milestone | Done when |
| --- | --- | --- |
| Dec 14–20 | Bible and Arc I sheets | You've chosen every Arc I sheet (stages A to E) and built the face cards |
| Dec 21–27 | Pilot painted | `comic.py check` is clean; issue 1 painted, three takes a panel, picked by likeness |
| Dec 28–Jan 9 | Pilot in the studio | Every page reviewed, balloons placed, weak panels repainted, PDFs built |
| Jan 10 | Issue 1 out | itch companion page, devlog, site page and reader shelf live |
| Jan 24 – Mar 7 | Issues 2–5 | One every two weeks |
| Feb 22 – Mar 6 | Arc II sheets | Stages F to I chosen and carded |
| Mar 21 – May 16 | Issues 6–10 | #10's last page matches the game's opening scene; "Read the prequel" added to the title screen |

The dates assume weekend and evening work. Any issue can slip a week without moving the rest, because nothing in one issue's files depends on the next.

## Risks and open decisions

### Decisions for you

- [ ] **Approve the new canon** in the story bible (Davin and Rowena dying the same night, Kestrel at 14, the Astral Wyrm, the heroes' ages, the two narrators). Everything in Arc II leans on it.
- [ ] **Kestrel: girl or boy?** Decided: a boy. The canon sentence says so.
- [ ] **One art look for game and comic, or two?** Sharing reference grids with the game's ComfyUI art replacement saves a lot of work, but only if the game's art bible is settled first. If it isn't, the comic's pilot can set it.
- [ ] **Where the comic lives:** decided, `comics/first-flame/` in the Laternfall repo, as a Comic Studio project.
- [ ] **Release pace:** every two weeks as planned, or weekly once the pipeline is proven.
- [ ] **Free, or pay-what-you-want** on itch, like your games.

### Risks

| Risk | What it would look like | Plan |
| --- | --- | --- |
| 8 GB of video memory | Slow runs, or Qwen jobs running out of memory | MOSS-Image runs well on the laptop; Qwen (drawn-from sheets, face fixes) uses the int8 model Comic Studio already sets up. Rent a GPU only if a stage is too slow |
| Faces blending in group shots | Arin gets Lyra's hair in a two-shot | Three takes a panel, likeness picking with the same-face penalty, at most three named people a panel, LEFT and RIGHT named |
| Text in the art | Gibberish letters on a sign or a book | Names kept out of prompts (`names:` and `check`), "no text" in style and negative, signs lettered instead |
| Hands and props | Six fingers; the staff in the wrong hand | Props named with a side, never lists, hands small or out of frame in close-ups, extra takes |
| Style creep over ten issues | Arc II looking glossier than Arc I | One style in `project.yaml`, one workflow file, era words only through `style_extra` |
| A sheet changing mid-series | Old and new panels of one character don't match | Choose an arc's sheets before it starts; a new version never replaces a sheet unless you choose it; rebuild the face cards after any change |
| Model licences | A model whose licence doesn't allow released work | Only models whose licence allows released work, as your setup already requires; note each in the project README |
| Reader reaction to AI art | Pushback in some communities | Say plainly on the itch page and in each issue's credits how it was made, and skip groups that ban AI work, as you do with the games |
| Time | Picking and lettering taking longer than planned | The two-week pace has slack; each issue stands alone, so one can slip without moving the rest |
