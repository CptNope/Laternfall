# Lanternfall — A Tale of the Four Flames

[![Play on itch.io](https://img.shields.io/badge/play-itch.io-fa5c5c?logo=itchdotio&logoColor=white)](https://cptnope.itch.io/lanternfall)
[![Donate on itch.io](https://img.shields.io/badge/donate-itch.io-e8a84a?logo=itchdotio&logoColor=white)](https://cptnope.itch.io/lanternfall/donate)
[![Discord](https://img.shields.io/badge/Discord-join%20the%20chat-5865F2?logo=discord&logoColor=white)](https://discord.gg/eXWcYpUf4T)
[![Read the write-up](https://img.shields.io/badge/write--up-jeremyanderson.tech-2f6b4a)](https://jeremyanderson.tech/project/lanternfall-browser-jrpg/)
[![Latest release](https://img.shields.io/github/v/release/CptNope/Laternfall?color=e8c24a&label=release)](https://github.com/CptNope/Laternfall/releases/latest)
[![Play-test](https://github.com/CptNope/Laternfall/actions/workflows/playtest.yml/badge.svg)](https://github.com/CptNope/Laternfall/actions/workflows/playtest.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-3a8fd0)](LICENSE)
![Vector or art pack](https://img.shields.io/badge/art-vector%20%2B%20art%20pack-7b3fa8)
![Runs offline](https://img.shields.io/badge/runs-from%20one%20HTML%20file-2f6b4a)

A classic 16-bit-style JRPG where **every pixel and every note is generated in code**. Characters, monsters, tiles, buildings, interiors, spell effects and the chiptune soundtrack are all drawn and played at runtime with Canvas 2D paths and the Web Audio API, so `index.html` plays entirely on its own.

Since 2.6 it also comes with an **[art pack](#the-art-pack-the-comic-and-the-art-editor)**: every character, monster, background, tile and prop repainted, a recorded score and sound set, all made locally in ComfyUI. Play in full resolution, pixel art or the original vector look, read **_The First Flame_**, the ten-issue prequel comic, and fix any picture in the built-in **art editor**.

![Title screen](docs/screenshots/title.png)

| | |
| --- | --- |
| 🎮 **[Play now](https://cptnope.itch.io/lanternfall)** | Free in your browser, on desktop or mobile |
| 💛 **[Donate](https://cptnope.itch.io/lanternfall/donate)** | Lanternfall is free; a donation helps more games get made |
| 📰 **[Read the write-up](https://jeremyanderson.tech/project/lanternfall-browser-jrpg/)** | How it was made, on jeremyanderson.tech |
| 📖 **[Game guide](docs/GAME_GUIDE.md)** | Walkthrough, every monster, item, quest, fish and recipe |
| 🗺️ **[Roadmap](ROADMAP.md)** | What's planned next |
| 📚 **[Prequel comic plan](comics/PLAN.md)** | *The First Flame*: ten issues, the design bible, and how the art is made |
| 📝 **[Changelog](CHANGELOG.md)** | What changed in each version |
| 🛠️ **[Docs for developers](#documentation)** | Architecture, modding, testing |

## Contents

- [Play](#play)
- [The story](#the-story)
- [By the numbers](#by-the-numbers)
- [The party](#the-party)
- [Features](#features)
- [The world](#the-world)
- [Side quests and the Arena](#side-quests-and-the-arena)
- [Screenshots](#screenshots)
- [The art pack, the comic and the art editor](#the-art-pack-the-comic-and-the-art-editor)
- [How it's made](#how-its-made)
- [Documentation](#documentation)
- [What's next](#whats-next)
- [Support Lanternfall](#support-lanternfall)
- [Contributing](#contributing)
- [Credits and license](#credits-and-license)

---

## Play

**[Play free on itch.io](https://cptnope.itch.io/lanternfall)** in your browser, on desktop or mobile. More about the game, plus help and support, is on the [Lanternfall project page](https://jeremyanderson.tech/project/lanternfall-browser-jrpg/). If you enjoy it, you can [support it with a donation on itch.io](https://cptnope.itch.io/lanternfall/donate).

**Run it locally:** open `index.html` in any modern browser. It's one self-contained file with no dependencies, and no build step is needed to play.

**Install it as an app (1.8):** open **[cptnope.github.io/Laternfall](https://cptnope.github.io/Laternfall/)** and choose **Install** on the title screen (or your browser's install button; on iPhone and iPad, Share → *Add to Home Screen*). It opens in its own window and plays **offline**. The itch.io page can't install, because it runs the game inside a frame.

**Desktop downloads (1.8):** Windows, macOS and Linux builds are attached to [1.8.0](https://github.com/CptNope/Laternfall/releases/tag/v1.8.0) and to every release from [2.2.0](https://github.com/CptNope/Laternfall/releases/tag/v2.2.0) on, on the [Releases page](https://github.com/CptNope/Laternfall/releases). (1.9 to 2.1 were tagged after the fact, so they have the game file only.) They're unsigned, so Windows SmartScreen and macOS Gatekeeper will ask you to confirm the first time (on macOS: right-click → Open).

**Moving your saves:** saves live in the browser or app you play in. **Transfer saves** on the title screen exports every slot, your settings and trophies to a file, and imports them on another device.

**Host it yourself:** enable **GitHub Pages** for your fork (Settings → Pages → deploy from branch `main`, root folder). `build.py` writes the manifest, service worker and icons that make it installable.

### Controls

| Action | Keyboard | Touch | Gamepad |
| --- | --- | --- | --- |
| Move | Arrow keys / WASD | D-pad | D-pad / left stick |
| Confirm, talk, search, open | Enter, Space, Z, E | A | A |
| Menu, back | Esc, X, Backspace, Q | B | B, Y or Start |
| Walk faster | Hold Shift (or turn on auto-dash) | Hold R | Hold X |
| Repeat last battle turn | Shift | R | X |
| Land the airship | Enter while flying | A | A |
| Fish (with a rod) | Enter while facing water | A | A |
| Sound on/off | M | Menu → Config | Select |

**Config** (Menu → Config) has sound, **auto-dash**, **text speed** (Normal, Fast, Instant), **battle speed** (1×, 2×, 4×), **auto-save**, **large text**, **high contrast**, rebindable **controls**, (after the ending) **encounters on/off**, a **speedrun timer** with Lantern splits, and a **battery saver** (30 fps). Settings are remembered between sessions.

**Saving:** three save slots plus an auto-save that writes whenever you enter a town or dungeon. Save from the menu anywhere, or with one press when you rest at an inn. On the title screen, *Continue* picks up your newest save and *Load Game* opens any slot. Saves from older versions move into slot 1 automatically.

---

## The story

> Long ago, the Hollow Night swallowed the world. Four Lanterns were lit to chain it beneath the earth — Ember, Tide, Stone, and Dawn. For a thousand years, their flames held. …Until tonight.

You play Arin, the young lamplighter of Brightwater. When the Ember Lantern goes dark, he and his oldest friend Lyra set out to rekindle it. A hooded woman is snuffing the Lanterns one by one, and her voice is one Lyra hasn't heard in seven years.

Beyond the main quest, the desert holds the tomb of the king who lit the first Lantern, and the truth about who the Hollow King really is.

**Chapter VI: The Crownless King** (post-game). After the credits, step back out into the world. An ash-covered island rises from the far northeast sea. On it is Lastlight, a village that waited a thousand years under the waves for the Hollow King's crown to fall. Descend the four floors of the Crownfall Abyss, piece together two brothers' memories, and face the crown that is looking for a new head. Recommended level: 42+.

**Hearts of the Lamplighters** (post-game). Each hero has one thing left unfinished: Arin's father's roadside lamps, Lyra's mother's grimoire, Oswin's drowned teacher, Kestrel's debt to the thieves' guild, and the voice that still talks to Selene in her sleep. Each quest ends in a **Limit** and an ultimate weapon, and all five together end in the Festival of Lanterns.

**The Endless Lantern** (post-game, 2.1). Something has burned at the bottom of Brightwater's well since before the first king. Hesper will send you down: floor after floor, borrowed from every dungeon you've cleared, with an echo of an old boss every fifth floor and no bottom. How deep can you go? And when you start again, try **Hollow mode**: no inns, no running, and bosses that rise a third time.

```mermaid
flowchart LR
    E((Ember)) --> T((Tide)) --> S((Stone)) --> D((Dawn)) --> N((Night))
    E -.- e1[Whisperwood Hollow]
    T -.- t1[Sunken Shrine]
    S -.- s1[Emberdeep Mines]
    D -.- d1[Hollow Spire]
    N -.- n1[Crownfall Abyss<br/>Chapter VI]
    F((Fifth Flame)) -.- f1[Starfall Observatory<br/>optional]
    O((Sun)) -.- o1[Tomb of the First King<br/>optional]
    classDef ember fill:#ff9a3a,stroke:#7a3a0a,color:#1a0a00
    classDef tide fill:#5af0d0,stroke:#13406a,color:#06222a
    classDef stone fill:#ff6a2a,stroke:#5a1a0a,color:#1a0500
    classDef dawn fill:#ffe08a,stroke:#8a6a1a,color:#2a1a00
    classDef night fill:#b8a8ff,stroke:#3a2a6a,color:#0a0520
    classDef fifth fill:#a8d8ff,stroke:#1a3a6a,color:#05101a
    classDef sun fill:#ffc04a,stroke:#7a5010,color:#2a1500
    class E ember
    class T tide
    class S stone
    class D dawn
    class N night
    class F fifth
    class O sun
```

*The Lanterns, in the order you relight them. The [walkthrough](docs/GAME_GUIDE.md#walkthrough) has the full route.*

---

## By the numbers

| | Count | | Count |
| --- | --- | --- | --- |
| Playable heroes | **5** (4 fight at once) | Monsters | **94** in 24 drawn families (5 only at night) |
| Towns | **9** (one under the sea, one under Ironhold) | Boss battles | **17** |
| Dungeons | **12** (32 floors), plus the Endless Lantern | Skills and spells | **40**, plus **45** enemy abilities |
| Side quests | **23** | Combo techs and Limits | **12** and **5** |
| Arena cups | **6** | Weapons, armour, accessories | **48**, **23**, **46** |
| Fish | **13** | Forge recipes | **12** |
| Music tracks | **21** | Image or audio files | **0** in the game (the app icons are drawn by a script) |
| Level cap | **50**, then the Lantern Board | Source lines | ~9,950 across 59 files |
| Trophies | **37** | Platforms | Browser, installable app (offline), Windows, macOS, Linux |
| Lantern Board passives | **11** | Meals | **11** |
| Ways to travel | **5**: foot, ship, airship, diving bell, lanternmoth | Treasure maps | **5** |
| Cards | **36**, against **8** players | Weather | **6** kinds, by region |

```mermaid
mindmap
  root((Lanternfall))
    Explore
      Walk, sail, fly
      Every building can be entered
      Search barrels and crates
      World map with objectives
    Fight
      Turn-based, side view
      Combos for 2 or 3 heroes
      Steal, statuses, elements
      Bosses that change tactics
      Arena gauntlets
    Grow
      Levels up to 50
      The Lantern Board
      Gear and accessories
      Forge with materials
      New Game+ and Hollow mode
      The Endless Lantern
    Relax
      Fishing mini-game
      Cooking at inns
      Bestiary
      60+ townsfolk
```

---

## The party

Four heroes fight at a time. The fifth waits in reserve and still earns half EXP.

| Hero | Class | Plays like | Signature skills | Final skill | Limit |
| --- | --- | --- | --- | --- | --- |
| **Arin** | Lamplighter | Sturdy fighter with holy strikes and support | Cure, Sunstrike, Rally, Lionheart | Dawnbreak (Lv 42) | ★ First Light |
| **Lyra** | Flamecaller | Elemental nuker | Fire, Ice, Bolt, Sleep, Flare, Starfall | Supernova (Lv 44) | ★ Phoenix Rite |
| **Oswin** | Tide Priest | Healer and protector | Cura, Raise, Barrier, Renew, Holy, Curaga, Haste | Sanctuary (Lv 42) | ★ High Tide |
| **Kestrel** | Rogue | Fastest hero; stealing and multi-hits | Steal, Twin Strike, Smoke Bomb, Flash Powder, Shadowstep, Mug | Thousand Cuts (Lv 42) | ★ Grand Larceny |
| **Selene** | Duskmage | Dark magic; joins after her story chapter | Shade, Drain, Gravity, Slow, Nightfall, Requiem | Eventide (Lv 44) | ★ Long Night |

Every skill and the level it's learned at is in the [game guide](docs/GAME_GUIDE.md#the-party).

---

## Features

**World**
- A large overworld: three continents, the Sunscar Desert, a corrupted isle, a star-island, a mesa-walled valley you can only reach by air, and (after the ending) the Ashen Isle
- **The sea floor**: a second, dark world map under the sea, reached by diving bell, with the sunken city of Nerith at its heart
- **Day and night**: a clock runs while you explore. Nights are moonlit, lamps glow, other monsters come out and other people walk the streets. Inns let you sleep until night.
- **Weather** by region (rain, snow, sandstorms, fog, ash) that you see on the field and feel in battle
- Travel on foot, by **ship**, by **airship**, by **diving bell** and on the back of a **lanternmoth**
- **9 towns** (Brightwater, Port Halden, Ironhold, Frostmere, desert Mirage, sky-valley Aerie, ash-bound Lastlight, sunken Nerith and the Undermarket beneath Ironhold), with more than 70 NPCs whose dialogue changes as the story moves on
- **Walk inside every building**: inns, shops and smithies with keepers behind counters, homes, chapels, a jail, a palace, an observatory hut. Search barrels, pots and crates for hidden items.
- **12 dungeons, 32 floors**: Whisperwood Hollow, Sunken Shrine, Emberdeep Mines, Hollow Spire, the Tomb of the First King, the Starfall Observatory, the Crownfall Abyss, the three hero-quest dungeons (the Ember Caves, the Sea Mother's Grotto and the Undercity), and under the sea the Drowned Palace and the Hadal Rift. They have torchlight and treasure, and most have a Lantern at the heart. After the ending, the **Endless Lantern** goes down forever.

**Battle**
- Classic turn-based, side-view combat: Attack, Skill, **Combo**, Item, Defend, Run
- **12 combo techs**: dual and triple attacks such as Flame Edge, Crossfang, Twin Stars, Shadow Waltz, Lantern Light and Last Light (taught in Lastlight). They use every member's turn and MP.
- Elemental weaknesses, **resistances and absorbs**, critical hits, stealing (with **rare steals**), buffs, poison, sleep, silence, **blind, slow, haste, berserk, stop**, regen and auto-revive. The [formulas](docs/GAME_GUIDE.md#formulas) are all documented.
- **Smarter enemies**: some hunt your weakest hero or your casters, healers mend their allies, and every boss **changes tactics when hurt**
- **Limits**: a gauge that fills as each hero takes damage, unlocking a once-per-charge super move
- **94 monsters** in 24 drawn families, including **17 boss battles**: two two-phase finales, a sea monster, the First King, an optional superboss dragon, five personal nemeses (one a solo duel), a drowned king and a secret superboss at the bottom of the sea

**Progression**
- Levels up to **50**, learned skills, and weapon, armour and accessory slots, with **46 accessories**
- **The Lantern Board**: from level 30, Embers light nodes on each hero's board: stats, three passives (Counter, MP Saver, Auto-Haste, Ghost Step and more) and a capstone
- **Formation** menu: four fight, and the reserve earns half EXP
- **Orrin's Forge**: monsters drop materials (Ember Cores, Frost Crystals, Sun Gold, Star Shards, Dusk Silk, Abyss Ash, Deep Pearls). Orrin in Ironhold forges them into 12 pieces of gear, including each hero's best weapon. The bestiary shows who drops what.
- **Fishing**: get a rod from the Ice Fisher in Frostmere, then fish any pond, river, harbour or sea. 13 kinds of fish, each with its own spots, and a timing mini-game that gets harder for rarer fish. One legend only rises once every Lantern burns. Innkeepers **cook** your catch into 11 meals that buff the next three battles.
- **The Aerie Arena**: six cups of back-to-back battles with unique prizes, up to the Grand Champion gauntlet and the post-game Eclipse Cup
- **23 side quests** in a quest log, including five personal hero quests, the Festival of Lanterns, the Drowned Kingdom, five buried treasures and a night heist past patrolling guards, with the main objective always shown
- ***Lanterns & Lies***: a card game against eight players around the world, with 36 cards to win and one face-down bluff a game
- **Campfire talks** when you rest with a Tent
- A **bestiary** with stats, weaknesses, resistances, AI, steals and drops (Sable rewards you at 45 and for every creature), and a **world map** with your next objective marked
- **New Game+**: finish the story to replay with your levels and gear against stronger enemies
- **The Endless Lantern** (2.1): a post-game dungeon with no bottom, an echo of an old boss every fifth floor, checkpoints and a depth record. **Hollow mode**: no healing at inns, no running, and bosses that rise a third time
- **Alchemy and Bram's verses** (2.5): an alchemy bench at home turns spare materials and fish into flasks and draughts, and a verse of the old Lantern rhyme waits beside each relit Lantern. Bring all seven to Old Bram for a new title song
- **Guests** (2.4): Brann sails with you against the Leviathan, Wren climbs the Observatory with you, and Warden Ione walks into the Crownfall Abyss beside you. Each fights on their own for one quest
- **Arin's house** (2.2): Corwin the carpenter builds a trophy shelf, a fish tank, a music box that plays any song you've heard, and a bed for Mittens, who will follow you anywhere, even into battle. The Sailor's Compass points to unopened chests

**Comfort**
- Three save slots and auto-save, with versioned saves that upgrade themselves
- Battle speed up to 4×, *repeat last turn* with one button, and a dialogue **Log**
- **Gamepad** support, a touch **R** button, auto-dash, **rebindable keys**, adjustable text speed, **large text** and **high-contrast** windows
- **Equip → Optimise** puts on the best gear you own in one step
- **Installable and offline** (1.8): install from GitHub Pages as an app, or download the Windows, macOS and Linux builds
- **37 trophies** shared by every save, a **speedrun timer** with splits at each Lantern, and **Transfer saves** to move between devices

**Sound**
- An original chiptune soundtrack of 21 tracks (title, overworld, sea, sky, desert, towns, dungeons, the Spire, the Ashen Isle, the Abyss, the sea floor, Nerith, the Undermarket, battle, boss, two final battles, victory, ending, game over), sequenced live in Web Audio

**Make your own**
- **Content as data**: items, monsters, shops, random battles and town layouts are JSON files with schemas ([content/README.md](content/README.md)), checked before every build
- **A town editor** in the game itself: open `index.html?edit` to move buildings, paint paths, water and decorations, see where everyone stands, walk around in it, and save it as a mod
- **Mods**: a folder of changes, built into a separate copy of the game with `python3 build.py --mod` ([mods/README.md](mods/README.md))
- **Ready for translation**: every line goes through one function, a translation is one JSON file, and Settings has a Language option ([content/lang/README.md](content/lang/README.md)). No translation ships yet

---

## The world

```mermaid
flowchart LR
    subgraph West[Western continent]
      BW[Brightwater] --- HO[Whisperwood Hollow]
      BW -- river bridge --- PH[Port Halden]
      PH --- SS[Sunken Shrine]
    end
    subgraph North[Northern continent]
      IH[Ironhold] --- EM[Emberdeep Mines]
      IH --- FM[Frostmere]
    end
    BW --- EC[Ember Caves]
    PH --- GR[Sea Mother's Grotto]
    IH --- UC[The Undercity<br/>under the jail]
    subgraph East[Sunscar Desert]
      MI[Mirage] --- TB[Tomb of the First King]
      AE[Aerie<br/>air only]
    end
    SEA((Open sea))
    PH == ship ==> SEA
    SEA ==> IH
    SEA ==> MI
    SEA ==> DU[Isle of Dusk<br/>Hollow Spire]
    SEA ==> OB[Starfall Observatory]
    SEA ==> AI[Ashen Isle<br/>Lastlight, Crownfall Abyss]
    TB == airship ==> AE
```

![World map](docs/screenshots/world-map.png)

---

## Side quests and the Arena

| Quest | Where it starts | Reward |
| --- | --- | --- |
| The Lost Cat | Pip, Brightwater | Pip's Candle |
| Nell's Locket | Nell, Port Halden | Tide Pendant |
| The Stonebrand | Orrin, Ironhold | Dwarven Band |
| Bounty: Leviathan | Brann, Port Halden (after you get the ship) | 4000 gold, Sailor's Compass |
| Stars Over Frostmere | Wren, Frostmere | Opens the Starfall Observatory and its superboss |
| Monster Scholar | Sable, Frostmere | Silk Ribbon |
| The First King | Sultana Imara, Mirage | The airship *Aurora* |
| Arena Legend | Arena Master, Aerie | Lantern Crown |
| The Ones That Got Away | Ice Fisher, Frostmere | Angler's Ring (6 kinds), Moonfin Charm (all 13) |
| Orrin's Forge | Orrin, Ironhold (after The Stonebrand) | Orrin's Seal (forge 3 items) |
| The Lamplighter's Road | Elder Maren (after the ending) | Sunbearer, ★ First Light |
| Mother's Grimoire | Mira (after the ending) | Hearthstaff, ★ Phoenix Rite |
| The Drowned Priesthood | Sister Wenna (after the ending) | Abbot's Bell, ★ High Tide |
| Old Debts | Ironhold jail guard (after the ending) | Pickpocket's Prize, ★ Grand Larceny |
| Echo of Vesper | Mira (after the ending) | Duskstar, ★ Long Night |
| The Festival of Lanterns | Elder Maren (all five done) | Heartlight |

| Arena cup | Suggested level | Prize |
| --- | --- | --- |
| Bronze | 24+ | Gale Sandals |
| Silver | 28+ | Champion Belt |
| Gold | 32+ | Sage Circlet |
| Platinum | 36+ | Phoenix Charm |
| Grand Champion | 42+ | Lantern Crown |
| Eclipse Cup (after Chapter VI) | 46+ | Eclipse Mantle |

Every opponent, reward and requirement is in the [game guide](docs/GAME_GUIDE.md#side-quests).

---

## Screenshots

| | |
| --- | --- |
| ![Brightwater](docs/screenshots/town.png) | ![Overworld and ship](docs/screenshots/overworld.png) |
| ![Inn interior](docs/screenshots/interior-inn.png) | ![Smithy interior](docs/screenshots/interior-shop.png) |
| ![Battle](docs/screenshots/battle.png) | ![Combo tech](docs/screenshots/combo.png) |
| ![Dungeon](docs/screenshots/dungeon.png) | ![Tomb of the First King](docs/screenshots/tomb.png) |
| ![Sunscar Desert](docs/screenshots/desert.png) | ![Mirage](docs/screenshots/mirage.png) |
| ![Airship over the sky valley](docs/screenshots/airship.png) | ![Aerie](docs/screenshots/aerie.png) |
| ![Arena](docs/screenshots/arena.png) | ![Astral Wyrm](docs/screenshots/astral-wyrm.png) |
| ![Frostmere](docs/screenshots/frostmere.png) | ![Final boss](docs/screenshots/final-boss.png) |
| ![Bestiary](docs/screenshots/bestiary.png) | ![Ending](docs/screenshots/ending.png) |
| ![The Ashen Isle](docs/screenshots/ashen-isle.png) | ![Lastlight](docs/screenshots/lastlight.png) |
| ![Crownfall Abyss](docs/screenshots/crownfall-abyss.png) | ![The Hollow Crown](docs/screenshots/hollow-crown.png) |
| ![Fishing](docs/screenshots/fishing.png) | |

---

## The art pack, the comic and the art editor

New in 2.6. Each one is in the game, under **Extras** on the title screen.

| | |
| --- | --- |
| **Three looks** | **Full resolution** (the default), **pixel art** or the original **vector** drawing and synth music. Change it under Extras, in Config → Art, or while playing: **F8** turns the vector look on and off and **F9** switches between pixel art and full resolution. Anything without a picture keeps its vector drawing. |
| **The First Flame** | The prequel comic, ten issues of ten pages, in a reader over the game: arrow keys, a tap or a gamepad turn the pages, and it remembers where you stopped. |
| **Art editor** | Clean up and redraw any picture or animation: a pencil, a fill and a picker, removal of the white edge pixels left by the background cut-out (one picture or a whole list at once), animation frames with onion skin, and separate settings for pixel and full-resolution pictures. Fixes show in the game as soon as you close the editor. |

**Where fixes are kept.** On GitHub Pages (or any web server) the editor keeps your fixes **in your browser**, and the game there uses them. **Export edits** downloads them as a zip laid out like `assets/`. To save straight into the repo instead, run `python3 tools/art_server.py`: it serves the game with the editor writing into `assets/` (originals kept in `.art-originals/` for Revert). Commit the changes and run `python3 build.py`.

**Files.** The pictures are in `assets/` (pixel art as PNG, full resolution in `assets/hd/` as WebP), the music and sound in `audio/`, the comic pages in `comics/first-flame/*/pages/`. `build.py` lists what exists in the game (`ART_INDEX`) and in `art-index.js` for the editor, so adding a file and rebuilding is all it takes. How they were made is in [`tools/art-pipeline/`](tools/art-pipeline/README.md). Opened as a single file with no folders beside it, the game plays in the vector look; opened straight from disk, music and sound stay synth, because browsers won't let a page read files beside it.

**itch.io.** The browser upload takes at most 1,000 files, and the art alone is about 1,450 pictures, so the itch build packs them: `python3 build.py` then `python3 tools/itch.py` writes `dist/lanternfall-itch.zip` (about 220 files and 112 MB, under itch's 1,000 files and 500 MB), ready to upload as the HTML5 file. The pictures go into 14 bundle files that the game unpacks in the browser, pixel art first and full resolution after, playing in the vector look for the second or two until they arrive. Music and comic pages stay as files. That copy has no install button and no art editor, which can't work inside itch's frame. Every push to `main` also builds the zip on GitHub (Actions → *itch.io build* → the `lanternfall-itch` artifact).

## How it's made

Lanternfall is plain JavaScript split across 55 source files: 19 modules, plus one file per monster family and per battle background. `build.py` joins them into one `index.html`, and checks that it loads.

```mermaid
flowchart LR
    subgraph Source[src/]
      direction TB
      core[core.js<br/>engine, UI, audio] ~~~ data[data.js<br/>game data]
      art[art.js, monsters/, backgrounds/<br/>all drawing] ~~~ maps[maps.js<br/>world and dungeons]
      field[field.js<br/>exploration] ~~~ battle[battle.js<br/>combat]
      story[story.js<br/>dialogue and events] ~~~ more[party, interior,<br/>menu, crafts]
    end
    Source --> B[build.py] --> H[index.html<br/>one file, zero assets]
    H --> W[Browser: Canvas 2D + Web Audio]
```

- **Art:** every tile, character and monster is a function that draws Canvas paths. Monsters share 24 "families" and get their look from colour palettes, so one drawing serves many monsters. The field's tiles are drawn once into chunks and only the moving ones are redrawn each frame.
- **World:** the overworld comes from seeded noise and the dungeons from a seeded room-and-corridor generator, so layouts are the same for everyone and never need saving.
- **Music:** tracks are written in a tiny text notation (`'E5:4 G5:4 C6:8'`) and played by a scheduler on Web Audio oscillators.
- **Story:** events are plain `async` functions (`await say(...)`, `await startBattle(...)`), so adding a scene is mostly writing dialogue.

### Code layout

`index.html` is generated. Edit the files in `src/`, then run `python3 build.py`.

| File | What it does |
| --- | --- |
| `src/core.js` | Canvas scaling (sharp at any resolution), input and touch, UI windows, dialogue and menus, the async script runner, settings, and the chiptune sequencer and sound effects |
| `src/data.js` | Heroes, skills, combo techs, arena cups, forge recipes, fish, meals, the Lantern Board, the EXP curve |
| `src/art.js` | Vector art: world, town and dungeon tiles, buildings, characters, vehicles, the title screen; `drawMonster` and `drawBattleBG`, and the `MONSTER_ART` / `MONSTER_SIZE` / `BATTLE_BGS` registries |
| `src/monsters/*.js` | One file per monster family (21), each registering its drawing and size (1.10) |
| `src/backgrounds/*.js` | One file per battle background (15) (1.10) |
| `src/deep_art.js` | 1.7 art: the sea floor, Nerith's mood, the diving bell, lanternmoths, the jelly / angler / Tide families and three battle backgrounds |
| `src/maps.js` | The seeded overworld generator (continents, river, desert, sky valley, roads, the hidden Ashen Isle), the sea floor generated beneath it, town layouts, dungeon floors with reachability checks |
| `src/party.js` | Party stats, levelling, inventory, save and load |
| `src/tilecache.js` | 1.10: draws each map's tiles once into chunks and redraws only the moving squares each frame |
| `src/field.js` | Exploration: movement, ship and airship, camera, NPCs, chests, stairs, random encounters, dungeon lighting, fishing spots |
| `src/interior.js` | Building interiors: layouts, furniture, counters, searchable containers |
| `src/battle.js` | Turn-based combat, targeting, combos, statuses, damage formulas, effects, rewards, New Game+ scaling |
| `src/menu.js` | Field menu (items, magic, equip, status, formation, quests, bestiary, world map, save, config), shops, inns |
| `src/crafts.js` | The fishing mini-game and Orrin's forge |
| `src/hearts.js` | The five hero quests, Limits unlocking, campfire talks and the Festival of Lanterns |
| `src/deep.js` | 1.7 The Drowned Kingdom: diving and surfacing, Nerith, the Palace and the Rift, treasure maps, lanternmoths and the Undermarket |
| `src/platform.js` | 1.8: install as an app, transfer saves, trophies, the speedrun timer and splits, the battery saver |
| `src/living.js` | 1.9: the clock, day and night, the sky tint and glows, regional weather and its battle effects, night NPCs |
| `src/cards.js` | 1.9: *Lanterns & Lies*: the cards, the players, the deck screen, the board and the AI |
| `src/heist.js` | 1.9: *The Sunset Opal*: the vault map, guard patrols and sight lines |
| `src/i18n.js` | 2.0: `tl()`, languages, the pseudo test language |
| `src/editor.js` | 2.0: the town editor (`index.html?edit`) and the town walk check the build runs |
| `src/story.js` | NPC dialogue, cutscenes, story flags, quests, the arena, boss events, the title screen, the endings, the main loop |
| `src/alchemy.js` | 2.5: the alchemy bench's recipes, menu and brewing |
| `src/verses.js` | 2.5: Old Bram's seven verses, where they lie, his singing, the title song |
| `src/guests.js` | 2.4: guests who fight beside you for one quest (Brann, Wren, Ione): who is with you, their moves, drawing them in battle and on the field |
| `src/home.js` | 2.2: Arin's house (Corwin's upgrades, the trophy shelf, fish tank and music box), Mittens following you, the songs you've heard, compass hints |
| `src/endless.js` | 2.1: the Endless Lantern (the keeper, descents, echoes, checkpoints), foe scaling by depth, and Hollow mode |
| `manifest.webmanifest`, `sw.js`, `icons/` | Generated: the installable-app files (`build.py`, `tools/make_icons.py`) |
| `src-tauri/` | The desktop app (Tauri): a native window around `index.html`, built by CI |
| `content/` | 2.0: items, monsters, shops and encounter tables as JSON, with a schema for each ([content/README.md](content/README.md)) |
| `mods/` | 2.0: mods, built in with `build.py --mod`, and an example mod ([mods/README.md](mods/README.md)) |
| `tools/` | The play-test harness, the content checker, the load-order check, the boss balance simulator, the guide-table generator, the icon renderer and the diagram checker |

**Debug:** add `?noenc` to the URL to turn off random encounters, or `?edit` for the town editor. There are more tricks in [TESTING.md](docs/TESTING.md#debugging-tricks).

---

## Documentation

| Document | For | What's inside |
| --- | --- | --- |
| [Game guide](docs/GAME_GUIDE.md) | Players | Walkthrough, world, towns and shops, dungeons, every skill, combo, monster, boss, item, fish and recipe, battle formulas |
| [Architecture](docs/ARCHITECTURE.md) | Developers | Build pipeline, modules, main loop, scenes, the script runner, maps and generation, rendering, battles, audio, save format, story flags |
| [Modding guide](docs/MODDING.md) | Contributors | Step-by-step recipes for monsters, art, items, skills, combos, NPCs, quests, towns, dungeons, bosses, music, fish, recipes and cups |
| [Making a mod](mods/README.md) | Modders | Change items, monsters, shops, battles and towns in a mod folder, without editing the game; the town editor is `index.html?edit` |
| [Testing guide](docs/TESTING.md) | Contributors | The headless play-test harness and its scenarios, the boss balance simulator, CI, debugging tricks |
| [Roadmap](ROADMAP.md) | Everyone | Milestones 1.3.x to 2.5, the backlog, technical debt, the release process |
| [Changelog](CHANGELOG.md) | Everyone | Every version since 1.0.0 |
| [itch.io page copy](docs/itch/itch-page.md) | Store | Store text and assets |
| [Project write-up](https://jeremyanderson.tech/project/lanternfall-browser-jrpg/) | Everyone | How the game was made, screenshots and help, on jeremyanderson.tech |
| [Getting help and support](.github/SUPPORT.md) | Players | Bug reports, ideas, email and ways to support the game |

---

## What's next

```mermaid
timeline
    title Planned milestones
    Nov 2026 : 1.4 Comfort ✓ : save slots, battle speed, gamepad, CI, boss balance
    Nov 2026 : 1.5 Heroes ✓ : five hero quests, Limits, campfire talks
    Nov 2026 : 1.6 Depth ✓ : Lantern Board, cooking, smarter enemies
    Jul 2027 : 1.7 World : the Drowned Kingdom under the sea
    Nov 2026 : 2.0 Lantern Engine ✓ : content as data, mods, town editor, languages
    Nov 2026 : 2.1 Endless Lantern ✓ : a dungeon with no bottom, Hollow mode
    Nov 2026 : 2.2 Home and companions ✓ : Arin's house, the music box, Mittens, compass hints
    Nov 2026 : 2.3 Mittens ✓ : the cat comes everywhere, and into battle
    Nov 2026 : 2.4 Guests ✓ : Brann, Wren and Ione fight beside you
    Nov 2026 : 2.5 Alchemy and verses : an alchemy bench, Bram's rhyme, a new title song
```

The full plan, with priorities and technical debt, is in [ROADMAP.md](ROADMAP.md).

---

## Support Lanternfall

Lanternfall is free, with **no ads and no purchases**, and it will stay that way. If you enjoy it, here's how you can help:

- 💛 **[Donate on itch.io](https://cptnope.itch.io/lanternfall/donate)**. Any amount helps more games get made. The **Sponsor** button at the top of this repository links there too.
- ⭐ **Star this repository**, and rate or comment on the [itch.io page](https://cptnope.itch.io/lanternfall).
- 📣 **Share it.** Send the game, or the [write-up on jeremyanderson.tech](https://jeremyanderson.tech/project/lanternfall-browser-jrpg/), to someone who misses 16-bit RPGs.
- 🐞 **Report bugs and suggest ideas** with the [issue forms](https://github.com/CptNope/Laternfall/issues/new/choose). See [getting help](.github/SUPPORT.md).

---

## Contributing

1. Read the [modding guide](docs/MODDING.md) to find where your change goes.
2. Edit `src/`, then run `python3 build.py`.
3. Run `python3 tools/playtest.py`; it should end with `ERRORS: 0`. CI runs it on your pull request as well. If you touched a boss, run `python3 tools/balance_sim.py`.
4. Add a line to [CHANGELOG.md](CHANGELOG.md) under `[Unreleased]`, and open a pull request.

Ideas and bug reports are welcome as [issues](https://github.com/CptNope/Laternfall/issues/new/choose). [How to propose something](ROADMAP.md#how-to-propose-something) explains what helps.

---

## Credits and license

Made by **Jeremy Anderson** · [jeremyanderson.tech](https://jeremyanderson.tech) · [Lanternfall write-up](https://jeremyanderson.tech/project/lanternfall-browser-jrpg/) · [itch.io](https://cptnope.itch.io/lanternfall) · [Donate](https://cptnope.itch.io/lanternfall/donate)

MIT. See [LICENSE](LICENSE).
