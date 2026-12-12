# Lanternfall Architecture

How the engine works, for anyone reading or changing the code. It covers how the single file is built, how the game loop, scenes and scripts fit together, how maps and battles are put together, how the music is sequenced, and what goes into a save.

**Related docs:** [MODDING.md](MODDING.md) (recipes for adding content) · [TESTING.md](TESTING.md) (the play-test harness) · [GAME_GUIDE.md](GAME_GUIDE.md) (what the player sees)

## Contents

- [Design constraints](#design-constraints)
- [Build pipeline](#build-pipeline)
- [Modules](#modules)
- [The main loop](#the-main-loop)
- [Scenes](#scenes)
- [Scripts, dialogue and the UI stack](#scripts-dialogue-and-the-ui-stack)
- [Input](#input)
- [Maps](#maps)
- [Entities](#entities)
- [Rendering](#rendering)
- [Battles](#battles)
- [Audio](#audio)
- [Game state and saves](#game-state-and-saves)
- [Story flags reference](#story-flags-reference)
- [Settings](#settings)

---

## Design constraints

| Constraint | Consequence |
| --- | --- |
| No asset files needed | All art is Canvas 2D paths (`art.js`), and all sound is oscillators and noise (`core.js`). The optional art pack (`artpack.js`, 2.6) draws pictures from `assets/` and plays `audio/` where they exist, and falls back to those everywhere else. |
| Runs from `file://` | No modules, no `fetch`, no workers. The scripts are concatenated into one inline `<script>`. |
| One global scope | Files share top-level `const`s and functions, so load order matters (see [Modules](#modules)). |
| 640×480 logical canvas | Drawing code uses fixed coordinates; `resize()` scales the canvas to fit the window at full device-pixel sharpness. |
| Plays on touch and gamepad | Every action maps to one of 8 inputs: `up`, `down`, `left`, `right`, `ok`, `cancel`, `mute`, `run`. |

---

## Build pipeline

```mermaid
flowchart LR
    subgraph content/
      CJ[items, monsters, shops,<br/>encounters .json]
    end
    CJ --> CC[tools/content.js<br/>schema + reference check] --> CG[generated JS<br/>const ITEMS, MONSTERS, …]
    subgraph src/
      LG[languages] --> i18n[i18n.js] --> core[core.js] --> CG2[content] --> data[data.js] --> art[art.js] --> mons[monsters/*.js] --> bgs[backgrounds/*.js] --> dart[deep_art.js] --> maps[maps.js] --> party[party.js] --> field[field.js] --> tc[tilecache.js] --> interior[interior.js] --> battle[battle.js] --> menu[menu.js] --> crafts[crafts.js] --> hearts[hearts.js] --> deep[deep.js] --> plat[platform.js] --> liv[living.js] --> cards[cards.js] --> heist[heist.js] --> ed[editor.js] --> story[story.js]
    end
    CG -.-> CG2
    story --> B[build.py<br/>concatenate in order]
    B --> H[index.html<br/>HTML + CSS + touch pad + one inline script]
    H --> LC[tools/load_check.js<br/>run once in node: fails on a load error]
    B --> MF[manifest.webmanifest<br/>sw.js]
    IC[tools/make_icons.py] --> ICO[icons/*.png]
    H --> P[Play: open in a browser]
    H & MF & ICO --> GP[GitHub Pages: installable app, offline]
    H & MF & ICO --> I[itch.io: zip]
    H & ICO --> T[src-tauri: desktop builds in CI]
```

`build.py` joins the files in the order listed in its `order=[...]` (an entry like `monsters/*` takes every file in that folder, sorted) and writes `index.html` with the page shell (canvas, touch D-pad, A/B buttons and CSS). Since 1.8 it also writes `manifest.webmanifest` and `sw.js`, the service worker that caches the game for offline play. Its cache name is a hash of the build, so every new `index.html` replaces the old cache. The page is fetched network-first (updates arrive when online), everything else cache-first. The service worker only registers over http(s); opened as a file, the game runs exactly as before. The icons in `icons/` come from `tools/make_icons.py`, which draws them in Chrome with the game's own drawing helpers; rerun it only when the icon changes. **Always edit `src/` and rebuild.** Edits made directly to `index.html` are overwritten by the next build.

**Content.** Items, monsters, shops and encounter tables are JSON in `content/` (2.0, EN-1; see [content/README.md](../content/README.md)). Before building, `build.py` runs `tools/content.js`, which checks each file against its schema in `content/schema/` and checks every reference (a drop names a real item, an encounter a real monster, a town's `shop` a real shop, and so on); any problem stops the build. The tables are then written as `const ITEMS = {…};` and friends, in the place `data.js` used to declare them. `tools/extract.js` reads the same files for the game guide.

**Mods** (2.0, EN-4; see [mods/README.md](../mods/README.md)). `python3 build.py --mod mods/x` asks `tools/content.js` to merge each mod's `content/*.json` into the game's (new ids added, existing ones patched field by field, shop and encounter lists replaced or edited with `add` / `remove`), check the result, and write it out; the mods' `src/*.js` files load after `story.js`. The output is a separate file (`build/lanternfall-modded.html` by default) without the app manifest, icons or service worker; `index.html` is untouched. The build also writes `const MODS = [{ id, name, version }]` (empty for the real game): the title screen shows it, saves record it, and `dropUnknownContent()` in `party.js` drops a save's items that this build doesn't have.

**Text** (2.0, EN-6; see [content/lang/README.md](../content/lang/README.md)). Player-facing text is English wrapped in `tl()`, which is defined first so data built at load time is translated too; that's why the language is fixed for a session and changing it reloads. The function is `tl`, not `t`, because drawing code often keeps the time in a local `t`. `tools/strings.js` collects every line (the same keys `tl()` makes) into `content/lang/template.json`, and `--check`, run by the build, stops a translation that drops a `{0}`.

**Load order.** Every file shares one global scope, in build order. Functions can call anything (they run later), but a top-level value can only read names declared above it: `const A = { look: LOOKS.sailor }` in `cards.js` throws *Cannot access 'LOOKS' before initialization*, because `LOOKS` is in `story.js`. Since 1.10, `build.py` runs `tools/load_check.js`, which executes the joined script once in Node with stand-ins for browser objects, and fails the build with the file and line of the error and where the name is declared. It also catches a `const` or `let` declared twice (a SyntaxError) and, since 2.2, a top-level `function` declared twice, which JavaScript allows: the later one silently replaces the earlier. Then it calls the game's own `townReport()` (`editor.js`): every town is laid out with `buildTown` and walked with `Field.walkable` from its exits, and every door and every townsperson that `populate()` places (by day and night, early and late in the story) must be reachable. Any problem fails the build. If `node` isn't installed the check is skipped with a warning; CI always runs it.

```bash
python3 build.py   # prints the byte size of the new index.html
```

---

## Modules

| File | Responsibility | Defines (main symbols) |
| --- | --- | --- |
| `core.js` | Canvas and scaling, utilities, input, timers and fades, the script runner, the UI stack, dialogue, list menus, toasts, settings, the chiptune sequencer and sound effects | `W` `H` `TS`, `hash` `mulberry` `weighted`, `Input`, `wait` `fadeTo`, `runScript`, `UI`, `say` `narrate` `choose` `listMenu`, `CFG`, `TRACKS`, `Audio_`, `isLoc` |
| *languages* | Generated by `build.py` from `content/lang/*.json` and mods' `lang/` (2.0, EN-6), first in the build so text works at load time | `LANG_PACKS` |
| `i18n.js` | 2.0 (EN-6): `tl()` (a line in the active language, falling back to English; ``tl`…${x}…` `` keys values as `{0}`), the language chosen at load (`?lang=`, the saved choice, English), the pseudo test language, and `translateContent()` for content's names | `tl` `LANG` `languages` `setLanguage` `translateContent` |
| *content* | Generated by `build.py` from `content/*.json` (2.0), with any mods merged in: the data tables, ahead of `data.js` | `ITEMS` `MONSTERS` `ENCOUNTERS` `NIGHT_ENC` `SHOPS` `TOWN_DEFS` `MODS` |
| `data.js` | Pure game data that's still code | `HEROES` `SPELLS` `COMBOS` `ARENA_CUPS` `RECIPES` `FISH` `FISH_SPOTS` `MEALS` `BOARD_NODES` `BOARD_HERO` `PASSIVES` `STATUS_TURNS` `MAX_LEVEL` `xpForLevel` |
| `art.js` | Every drawing function: world, town and dungeon tiles, buildings, characters, weapons, monsters, battle backgrounds, title art | `drawWorldTile` `drawTownTile` `drawDungeonTile` `drawBuilding` `drawChar` `drawMonster` `drawBattleBG` `DTHEME` `WPAL` |
| `maps.js` | World generation, town layouts, dungeon floor generation | `GameMap` `WORLD_LOC` `genWorld` `TOWN_DEFS` `buildTown` `DUNGEONS` `genDungeonFloor` |
| `party.js` | Game state `G`, stats, levelling, Embers and the Lantern Board's effects, meals, inventory, save and load | `G` `makeMember` `stat` `gainXp` `boardBuy` `hasPassive` `spellCost` `mealNow` `immune` `cureAll` `addItem` `saveGame` `loadGame` |
| `field.js` | The exploration scene: movement, ship and airship, NPCs, encounters, lighting, map changes | `Field` `getMap` `populate` `changeMap` `enterLocation` `worldTrack` `fishingSpot` |
| `interior.js` | Building interiors from templates, plus searchable containers | `INT_TEMPLATES` `buildInterior` `enterInterior` `interiorInteract` |
| `battle.js` | The battle scene and combat rules | `Battle` `startBattle` `applyItemEffect` `ngScale` |
| `menu.js` | The field menu and its pages, shops, inns, quest log, bestiary, world map, config | `openMainMenu` `openShop` `innStay` `questMenu` `configMenu` |
| `crafts.js` | The fishing mini-game, Orrin's forge, the Lantern Board screen and cooking | `FishingUI` `goFishing` `forgeMenu` `lanternBoard` `cookMenu` |
| `hearts.js` | The five hero quests, Limits unlocking, campfire talks, the Festival of Lanterns | `learnLimit` `worldQuestEntities` `interiorQuestEntities` `innDream` `campfireTalk` `heartsQuests` |
| `monsters/*.js` | One file per monster family (1.10): `MONSTER_SIZE.slime = [w, h]` and `MONSTER_ART.slime = (g, def, t, { shadow, eyes }) => …` | `MONSTER_ART` `MONSTER_SIZE` entries |
| `backgrounds/*.js` | One file per battle background (1.10): `BATTLE_BGS.plains = (g, t, { sky, ground, hills, stars }, kind) => …`; a background shared by two kinds (plains and beach) reads `kind` | `BATTLE_BGS` entries |
| `tilecache.js` | 1.10: draws the field's tiles into 8×8-tile chunk canvases and redraws only moving squares; `drawTilesDirect` in `field.js` is the uncached path. See [Rendering](#rendering) | `TileCache` `BoxCtx` |
| `deep_art.js` | 1.7 drawing: sea-floor tiles and light, town moods, the dive spot, bell and moth, three monster families and three battle backgrounds. Registers itself with `art.js` | `drawDeepTile` `drawDeepLight` `drawTownMood` `drawBell` `drawMoth` `drawDeepMap` |
| `platform.js` | 1.8: install prompt and service-worker registration, save export and import, trophies, speedrun splits, the battery saver. `platformTick(dt)` runs every frame from the main loop | `installApp` `exportSaves` `importSaves` `Trophies` `TROPHIES` `trophyRoom` `checkSplits` `drawSpeedrun` `frameSkip` |
| `editor.js` | 2.0 (EN-3): the town editor, opened by `index.html?edit` (an HTML side panel beside the canvas; `Field` draws the town with `camAt` and `noPlayer`), and `townProblems()` / `townReport()`, the walk check that both the editor and the build run | `Editor` `EditorScene` `townProblems` `townReport` `EDIT_MODE` |
| `living.js` | 1.9: the clock (`G.clock`, minutes since day 1), night and dusk, the sky tint and light glows, weather per region and its battle multipliers, night NPCs. `advanceClock(dt)` runs from the field's tick | `clockNow` `isNight` `dayPhase` `sleepUntil` `drawSky` `WEATHER` `currentWeather` `weatherMult` `weatherMiss` `drawWeather` `nightNpcs` |
| `cards.js` | 1.9: *Lanterns & Lies*. Card data, the eight players and where they sit, the deck picker, the board game and its AI. A player's look is inline or a key such as `'sailor'` resolved at runtime, never a `LOOKS` entry at load time, because `LOOKS` is defined later | `CARDS` `CARD_FOES` `STARTER_CARDS` `talkCardFoe` `pickDeck` `playCards` `cardAI` `CardGame` `cardQuests` |
| `heist.js` | 1.9: *The Sunset Opal*. The vault map (map kind `heist`), guard patrols on a fixed loop, sight cones blocked by walls, getting caught, the Mirage hatch (night only) and Mags | `HEIST_MAP` `HEIST_GUARDS` `guardAt` `guardSight` `Heist` `heistStart` `heistTurnIn` `heistQuests` |
| `deep.js` | 1.7 The Drowned Kingdom: diving and surfacing, Nerith's people, the palace and Rift bosses, treasure maps, lanternmoths, the Undermarket, the 1.7 quest log | `diveDown` `surfacePrompt` `talkYsolde` `palaceBoss` `hadalBoss` `digTreasure` `treasureMapDrop` `lampMoth` `shopPrice` `deepQuests` `worldPos` |
| `story.js` | NPCs and dialogue, doors, cutscenes, bosses, quests, the title screen, the ending, **and the main loop** | `townNpcs` `bossEncounter` `questList` `mainObjective` `worldEvents` `titleMenu` `frame` |
| `alchemy.js` | 2.5: `ALCHEMY` recipes (`out`, `n`, `needs`), the bench menu and `brew()`. The bench is a Corwin upgrade in `home.js` (tile `V`) | `alchemyBench` `brew` `brewKnown` `brewReady` `drawBench` |
| `verses.js` | 2.5: `VERSES` (id, the dungeon whose Lantern keeps it, two lines), `verseEntity` places a `verse` entity beside a relit Lantern on the last floor, `pickVerse`, `bramVerses` after Old Bram's lines, `versesQuest` for the quest log, and `rhymeUnlocked` (localStorage) for the title song | `verseEntity` `pickVerse` `bramVerses` `versesQuest` `rhymeUnlocked` |
| `guests.js` | 2.4: guests who fight beside you for one quest. `GUESTS` holds each guest's look, moves and `here(flags)` (when they're with you); `guestFor(opts)` picks one for a battle (`opts.guest` forces one, `opts.noGuest` none); `guestAct` is their turn, pushed into the round's speed order as side `'g'`; `guestFollower` puts Wren or Ione on the field ahead of Mittens. Built before `editor.js`: the editor fills towns with their people as the page loads, and Frostmere's and Lastlight's lists check `GUESTS` | `guestFor` `guestAct` `pickGuestMove` `guestStats` `drawBattleGuest` `guestFollower` `guestJoins` `guestLeaves` |
| `home.js` | 2.2: Corwin and the upgrades he builds into Arin's house (`homeTiles` adds the tiles when the house is built), the shelf, tank and music box, Mittens following you on every map (`catFollower`, `followStep`; a `follow` entity never blocks the way, is `hidden` while you ride a vehicle, and drawn in a bubble under the sea), Mittens in battle (`catInBattle`, `catDistract` before a foe acts, `catFind` after a win, `drawBattleCat`), the songs you've heard (`heardSong`, called by `Audio_.play`) and the compass needle (`drawCompassHint`). Built before `editor.js`, because the editor fills a town with its people as the page loads and Brightwater's people include Corwin | `homeNpcs` `talkCorwin` `homeInteract` `homeCat` `catFollower` `followStep` `musicBox` `homeSong` `compassTarget` `drawCompassHint` |
| `endless.js` | 2.1: the Endless Lantern (Hesper and her menu, starting and leaving a descent, echo bosses and checkpoints), `foeScale()` (every foe in every battle: depth scaling, then New Game+, then Hollow mode's third phase) and Hollow mode's rules. Last in the build | `endlessNpcs` `startEndless` `leaveEndless` `endlessBoss` `foeScale` `endlessScale` `hollowPhase` `isHollow` `pickMode` |

```mermaid
flowchart TB
    story[story.js] --> field[field.js]
    story --> battle[battle.js]
    story --> menu[menu.js]
    story --> crafts[crafts.js]
    story --> hearts[hearts.js]
    story --> deep[deep.js]
    deep --> battle
    hearts --> battle
    crafts --> menu
    field --> maps[maps.js]
    field --> interior[interior.js]
    field --> art[art.js]
    battle --> art
    battle --> party[party.js]
    menu --> party
    maps --> data[data.js]
    party --> data
    art --> core[core.js]
    data -.-> core
    field --> core
    battle --> core
    menu --> core
```

Arrows mean "calls into". Calls are resolved at **run time**, so a function can call one defined later in the build order. But a top-level `const` that *reads* another file's value at load time must come after that file. (`data.js` changing `MONSTERS` at load is one example.) `hearts.js` loads before `story.js`, so its campfire lines are built by a function (`campfires()`) rather than a top-level array: they use the speaker constants (`A`, `LY`, …) that `story.js` defines.

---

## The main loop

The loop lives at the bottom of `story.js` so that everything it touches is already defined.

```mermaid
sequenceDiagram
    participant RAF as requestAnimationFrame
    participant F as frameInner(now)
    participant I as Input
    participant T as Timers and Fade
    participant U as UI stack
    participant S as G.scene
    RAF->>F: frame(now)
    F->>I: update(dt): key repeat and "pressed this frame"
    F->>T: updateTimers(dt), updateFade(dt)
    F->>U: update(dt): the top non-passive component gets input
    alt UI is busy, or a script is running
        Note over S: scene.update() is skipped
    else idle
        F->>S: scene.update(dt): movement, menus
    end
    F->>S: scene.tick(dt): animations always run
    F->>S: scene.draw(ctx)
    F->>U: UI.draw(ctx)
    F->>F: toasts, then the fade overlay
```

- `dt` is capped at 50 ms so a stall doesn't teleport anything.
- **Battle speed:** while `G.scene` is a `Battle`, timers and scene animation run at `dt × BATTLE_SPEEDS[CFG.battleSpeed]` (1×, 2× or 4×). Dialogue boxes keep normal speed so messages stay readable.
- `frame()` wraps everything in `try/catch` and logs each distinct error **once**, so one bad draw can't freeze the game.

---

## Scenes

A scene is any object with `tick(dt)`, `update(dt)` and `draw(g)`, assigned to `G.scene`.

```mermaid
stateDiagram-v2
    [*] --> TitleScene
    TitleScene --> BlackScene: New Game (intro text)
    BlackScene --> Field
    TitleScene --> Field: Continue
    Field --> Battle: random encounter, boss, arena
    Battle --> Field: win or run
    Battle --> GameOverScene: party wiped
    GameOverScene --> Field: wake at the last inn
    Field --> EndingScene: Hollow Spire cleared
    EndingScene --> TitleScene
    Field --> BlackScene: Chapter VI epilogue
    BlackScene --> Field
```

| Scene | File | Notes |
| --- | --- | --- |
| `TitleScene` | story.js | Animated sky; the menu is a `ListMenu` on top |
| `BlackScene` | story.js | Fading lines of serif text (intro, Chapter VI epilogue) |
| `Field` | field.js | One object reused for every map; `Field.enter(mapId, x, y, dir)` switches maps |
| `Battle` | battle.js | A new instance per fight; `startBattle(ids, opts)` returns `'win'`, `'lose'` or `'run'` |
| `GameOverScene` | field.js | Shown briefly before waking at the inn |
| `EndingScene` | story.js | Sunrise, party silhouettes and epilogue lines |

---

## Scripts, dialogue and the UI stack

Story logic is written as plain `async` functions. A script **awaits** UI components, which resolve when the player closes them.

```mermaid
sequenceDiagram
    participant P as Player
    participant Fi as Field.interact()
    participant R as runScript(fn)
    participant Sc as async talkIone()
    participant UI as UI stack
    P->>Fi: Press Enter facing an NPC
    Fi->>R: runScript(() => e.talk(e))
    R->>R: Script.running++ (field input pauses)
    R->>Sc: await fn()
    Sc->>UI: await say('Warden Ione', '…')
    UI-->>P: Dialog with a typewriter effect
    P->>UI: Enter
    UI-->>Sc: resolves
    Sc->>UI: await choose(...) → index
    Sc->>Sc: addItem(), set G.flags, refreshEntities()
    Sc-->>R: returns
    R->>R: Script.running-- (field input resumes)
```

| Helper | Returns | Use it for |
| --- | --- | --- |
| `say(name, text)` | `0` | A line of dialogue with a speaker tag |
| `sayAll([[name, text], ...])` | — | A conversation |
| `narrate(text)` | `0` | Narration with no speaker |
| `choose(name, text, choices, cancelIndex)` | the chosen index | Yes/no and multiple choice |
| `listMenu({ items, title, help, onChange, lr, ... })` | an index, or `-1` | Every menu |
| `openPanel(fn)` / `closePanel(p)` | a panel | Passive drawings behind menus (stats, previews) |
| `toast(text)` | — | A brief banner at the top of the screen |
| `wait(ms)`, `fadeTo(alpha, ms, colour)` | a promise | Timing and screen fades |

**The UI stack.** `UI.push(component)` returns a promise. Only the top **non-passive** component receives input, and every component draws, bottom to top. A component closes itself with `UI.close(this, value)`, which resolves the promise. `FishingUI` in `crafts.js` is a complete example of a custom component.

---

## Input

```mermaid
flowchart LR
    K[keydown / keyup<br/>KEYMAP by e.code] --> D[Input.down]
    T[Touch D-pad, A, B, R<br/>pointer events] --> V[Input.vdown]
    GP[Gamepad API<br/>polled every frame] --> PD[Input.pad]
    D --> U[Input.update dt]
    V --> U
    PD --> U
    U --> P["Input.p(action)<br/>pressed this frame, with key repeat"]
    U --> Hh["Input.h(action)<br/>held"]
```

- Arrow keys repeat after 0.3 s, every 0.08 s.
- **Gamepads** (standard mapping) are read through `PAD_BUTTONS`: D-pad or left stick to move, A = ok, B/Y/Start = cancel, X = run, Select = mute.
- A `ListMenu` can take `hotkeys: { action: value }` to close with a value when that action is pressed. The battle menu uses `{ run: -10 }` for *repeat last turn*.
- `UI.update` clears pressed state after the top component reads it, so one press never triggers two things.
- **Run** is `Input.h('run') !== CFG.dash`: with auto-dash on, holding Shift walks instead.

---

## Maps

Every map is a `GameMap` with `tiles[y][x]` (one character per tile), a `kind`, and `entities`. `getMap(id)` builds a map on first use and caches it in `G.maps`. The cache is **not** saved: maps are rebuilt from their seeds and definitions after loading.

| `kind` | id format | Built by | Example |
| --- | --- | --- | --- |
| `world` | `world` | `genWorld()` | the overworld, 98×56 |
| `town` | town key | `buildTown(id)` from `TOWN_DEFS` | `lastlight` |
| `interior` | `in:<town>:<building>` | `buildInterior(id)` from `INT_TEMPLATES` | `in:lastlight:wardhall` |
| `dungeon` | `<dungeon>:<floor>` | `genDungeonFloor(did, f)` from `DUNGEONS` | `abyss:3` |
| `deep` | `deep` | `genDeep()` from the world map | the sea floor, 49×28 |

### The sea floor (1.7)

`genDeep()` builds the world first (with the Ashen Isle raised), then makes one sea-floor tile for every 2×2 block of the world: sand where all four are open sea, rock otherwise. It carves trenches between the four dive spots, Nerith (`H`), the Drowned Palace (`0`) and the Hadal Rift (`I`), adds kelp, boulders, coral, vents and three wrecks with noise, and removes boulders and coral until a flood fill from the first dive spot reaches every key point. The Rift tile stays rock until `applyDeepFlags` opens it (`boss_palace`).

```mermaid
flowchart LR
    S[Ship on a dive spot ◎<br/>world x, y] -- "Enter: diveDown" --> D[Sea floor<br/>x / 2, y / 2]
    D -- "walk onto a bell line u: surfacePrompt" --> S2[Ship at that spot<br/>on the surface]
    D -- "walk onto H / 0 / I" --> L[enterLocation<br/>town or dungeon]
    L -- "leave: locDef / locMap" --> D
```

Locations on the sea floor live in `DEEP_LOC` instead of `WORLD_LOC`. `locDef(ch)` finds a location in either table and `locMap(ch)` says which map it is on; `enterLocation`, `leaveTown` and `stairs` use them. A town with `exitTo` (the Undermarket) leaves to that map instead.

### World generation

```mermaid
flowchart TD
    A[Noise blobs per continent<br/>A west, B north, C dusk, E star, F desert, H ash] --> B[Terrain by region<br/>noise picks mountains, forest, snow, desert, ash]
    B --> C[Beaches where land meets sea]
    C --> D[River on continent A]
    D --> E[Hand-shaped features<br/>shrine peninsula, Whisperwood ring, oasis, mesa valley]
    E --> F[Place locations A–G and 1–7<br/>clear the land around them]
    F --> G[Roads, bridge, harbor channel]
    G --> H[Mountain rings: mines, Isle of Dusk, Abyss crater]
    H --> I[Snapshot region H into m.isle,<br/>then sink it back to sea]
    I --> J[Find the whirlpool spot]
    J --> K[(GameMap world)]
    K --> L[applyWorldFlags on every populate<br/>bridge, ship, airship, raise the isle]
```

Generation is deterministic (seeded noise via `hash`), so the world never needs saving. Story changes are applied over the top by `applyWorldFlags`.

**World tile legend**

| Char | Tile | Walkable | Char | Tile | Walkable |
| --- | --- | --- | --- | --- | --- |
| `~` | Sea | Ship only | `r` | River | No |
| `.` | Grass, or ash on region H | ✓ | `s` | Beach | ✓ |
| `T` | Forest | ✓ (×1.5 encounters) | `P` | Snowy pines | ✓ (×1.5) |
| `n` | Hills | ✓ (×1.5) | `d` | Dead woods | ✓ (×1.5) |
| `^` | Mountain | No | `M` | Snowy mountain | No |
| `*` | Snow | ✓ | `q` | Corrupted ground | ✓ |
| `z` | Desert | ✓ | `v` | Cactus | ✓ |
| `m` | Mesa | No | `=` | Road | ✓ |
| `x` | Broken bridge | No | `b` | Repaired bridge | ✓ |
| `A`–`G` | Town entrance | ✓ | `1`–`9` | Dungeon entrance | ✓ |

**Regions** (`map.region[y][x]`) decide encounters, battle backgrounds and music:

| Region | Area | Encounter table | Battle background | Music |
| --- | --- | --- | --- | --- |
| `A` (west of the river) | Brightwater plains | `r1` | by tile | `world` |
| `A` (east of the river) | Eastern lowlands | `r2` | by tile | `world` |
| `B`, `E` | North, Observatory isle | `r3` | snow, forest, plains | `world` |
| `C` | Isle of Dusk | `r4` | `dusk` | `world` |
| `F`, `G` | Sunscar Desert, Aerie valley | `r5` | `desert` | `desert` |
| `H` | Ashen Isle | `r6` | `ash` | `ash` |
| sea | — | `sea` | `sea` | `sea` |

### Dungeon generation

```mermaid
flowchart TD
    S[mulberry seed = dungeon seed + floor × 977] --> R[Place 8–9 non-overlapping rooms<br/>last floor: a fixed boss room at the top]
    R --> C[Connect each room to the nearest earlier one<br/>+ 2 random extra corridors]
    C --> St[Stairs: up in the start room,<br/>down in the farthest room by BFS]
    St --> F[Boss room: lantern, boss, pillars]
    F --> Dc[Decorations and chests<br/>each placement re-checked with BFS<br/>so every room stays reachable]
    Dc --> Q[A free corner kept for quest objects<br/>extras.spot]
    Q --> T[Torches on wall faces]
```

**The Endless Lantern (2.1)** uses the same generator. `genDungeonFloor(did, f)` reads its definition from `dungeonDef(did, f)`, which for `endless` is `endlessDef(f)`: the band's borrowed theme, decorations and encounter table, a seed per floor, generated loot, and `floors` set so that every fifth floor is a "last" floor with a boss room. On those floors the way down (`>`) goes where the lantern would stand, behind the boss. `DUNGEONS.endless` is added after the `DUNGEONS` literal, so the guide's dungeon table (which reads the literal) leaves it out. Map ids are `endless:<f>`, floors behind the party are dropped from `G.maps`, and the stairs up on any floor end the descent.

| Char | Dungeon tile | Char | Interior tile |
| --- | --- | --- | --- |
| `#` | Wall | `#` `=` | Wall top, wall face |
| `.` | Floor | `K` | Counter (talk across it) |
| `<` `>` | Stairs up, down | `b` `p` `x` | Barrel, pot, crate (searchable) |
| `~` | Water (fishable in the Shrine) | `B` `T` `c` | Bed, table, chair |
| `L` | Lava | `A` `W` | Altar, pew |
| `o` | Pillar | `I` | Bars |
| `k` | Crystal | `O` `a` | Telescope, anvil |
|  |  | `E` | Exit door |

---

## Entities

`populate(map)` rebuilds `map.entities` from story state every time a map is entered, and again after every script finishes (`refreshEntities()`). That's why NPC "!" marks and defeated bosses update by themselves.

| `kind` | Comes from | Interact |
| --- | --- | --- |
| `npc` | `townNpcs(id)`, `interiorNpcs(m)` | `talk()`; NPCs with `wander: true` drift up to 2 tiles from home; `mark: true` shows "!" |
| `chest` | `DUNGEONS[did].loot` | Opens once; remembered as `G.flags['chest:<map>:<x>,<y>']` |
| `lantern` | The boss room | Examine; glows once `G.flags['lantern_<did>']` is set |
| `boss` | The boss room, until `G.flags[bossFlag(map)]` (`boss_<did>`, or `boss_endless_<f>`) | Starts `bossEncounter(did)` when you get within 2 tiles |
| `glint`, `cat` | `questEntities(map)` at `extras.spot` | Quest pick-ups and memories |
| `riddle` | `questEntities` in the Ember Caves | Lyra's riddle braziers |
| `roadlamp` | `worldQuestEntities(map)` on the world | Arin's 12 roadside lamps; they block movement like posts |
| `hatch` | `interiorQuestEntities(m)` in the Ironhold jail | The trapdoor to the Undercity |

---

## Rendering

- **Tiles** go through the tile cache (`tilecache.js`, 1.10). Each map is drawn once into 8×8-tile chunks, canvases at the screen's real pixel scale; the camera snaps to whole device pixels so a chunk lands on the screen pixel for pixel. Each frame only the squares that move are redrawn, clipped to themselves. That works because of two rules every tile follows: it paints its own 32×32 square fully opaque (so a square shows only its own tile and later tiles that overhang it), and it moves only through its `t` argument. Before caching, each tile is dry-run on `BoxCtx`, a stand-in canvas that paints nothing but records how far the tile reaches and whether it read `t`. A tile may reach 2 squares sideways or down and 8 up (the diving bell's line); one that reaches further turns the cache off for that map. A changed tile (`GameMap.set`) bumps `map.rev`, which throws the chunks away. `?nocache` turns it off; `drawTilesDirect` draws tiles one by one, the way it always did.
- **Sprites** are collected into a list (buildings, entities, ship, airship, player), sorted by their bottom edge, then drawn. This gives correct overlap.
- **Dungeon light** is a radial gradient around the player, plus additive torch and Lantern glows.
- **Characters** are drawn by `drawChar(g, look, x, y, dir, step, scale, pose)` from a `look` object (`skin`, `hair`, `style`, `body`, `accent`, and optional `hat`, `robe`, `beard`, `cape`, `hood`, `weapon`). `npcLook(seed, overrides)` makes random villagers.
- **Monsters** are drawn by `drawMonster(g, def, x, y, {t, scale})`, which calls the family's function in `MONSTER_ART[def.fam]` (one file per family in `src/monsters/`). Colours come from `def.c`, so one family covers many monsters (the Gloam Knight is a recoloured `knight`). `monsterHeight` and `monsterWidth` feed battle layout and targeting.

```mermaid
pie showData
    title Monsters per drawn family (63 total)
    "slime" : 6
    "beast" : 6
    "serpent" : 5
    "knight" : 5
    "bat" : 4
    "crab" : 4
    "golem" : 4
    "goblin" : 3
    "skeleton" : 3
    "ghost" : 3
    "witch" : 3
    "eye" : 3
    "king" : 3
    "8 smaller families" : 11
```

---

## Battles

```mermaid
classDiagram
    class Battle {
      enemies[]
      pa[] party animation state
      buffs rally, barrier
      opts boss, bg, music, arena, canRun, keepScene, noVictory, party
      run() result
      commandPhase()
      partyAct(i, cmd)
      enemyAct(e)
      enemyTarget(e)
      checkPhase(e)
      weakMult(def, elem)
      takeSteal(e, point)
      doCombo(i, cmd)
      victory()
      playFx(kind, points)
    }
    class startBattle {
      ids, opts
      returns win, lose or run
    }
    startBattle ..> Battle : creates, awaits run()
    Battle ..> SPELLS : skills and enemy moves
    Battle ..> MONSTERS : via ngScale()
    Battle ..> COMBOS
```

| Option | Effect |
| --- | --- |
| `boss: true` | No running, a boss intro line, boss music; sleep and silence don't work |
| *(monster)* `actions: 2` | The monster gets that many turns per round (the Hollow Crown and Orun) |
| `bg` | Battle background key (`plains`, `abyss`, `crownfall`, …) |
| `music` | Override the track (`final`, `crown`) |
| `arena: true`, `canRun: false` | Arena rules; a loss returns to the arena instead of a game over |
| `keepScene: true` | Don't fade back to the field; used between boss phases |
| `noVictory: true` | Skip the rewards screen; used for the first phase of two-phase bosses |
| `party: ['selene']` | Fight with only these heroes (Selene's dream duel). A loss returns `'lose'`; the caller decides whether that's a game over |

### Limits

Each hero's `m.limit` (0–100, saved with the party) rises by `damage ÷ max HP × 140` whenever they're hit, once `G.flags['limit_<id>']` is set. `limitReady(m)` adds a ★ command at the top of the battle menu, and `Battle.doLimit(i, cmd)` runs that hero's effect (defined in `LIMITS` in `data.js`, implemented in `battle.js`). *Repeat last turn* turns a spent Limit into an Attack.

### Enemy turns

```mermaid
flowchart TD
    T[enemyAct e] --> P{e.phaseNew?}
    P -->|yes| PM[Announce the phase message]
    P -->|no| S
    PM --> S{Asleep?}
    S -->|yes| Z[Skip turn]
    S -->|no| A["Pick a move: weighted(e.phase.acts or def.acts)"]
    A --> HL{"ai: 'healer' and a monster<br/>below half HP?"}
    HL -->|70%| HEAL[Use its heal on the most hurt monster]
    HL -->|no| SIL{Silenced and the move is magic?}
    SIL -->|yes| ATK[Attack instead]
    SIL -->|no| TG["enemyTarget(e): ai 'weakest' / 'magehunter' / random"]
    ATK --> TG
    TG --> HIT["Blind: 50% miss · Ghost Step: 25% dodge<br/>then damage, statuses, Counter"]
```

`damageEnemy(e, dmg, col, crit, elem)` handles absorbs (`weakMult` returns `-1`; the hit heals) and calls `checkPhase(e)`, which moves a boss into its next `phases` entry once its HP falls below that entry's `hp` share. The phase takes effect at once (its `actions` count from the next round); the message is shown on the boss's next turn. `ngScale(def)` applies New Game+ multipliers. The full formulas are in the [game guide](GAME_GUIDE.md#formulas).

### Lantern Board, passives and meals

- `stat(m, s)` is `(base + gear + board) × meal`. `maxHp` and `maxMp` add the board but not the meal.
- `hasPassive(m, id)` checks the lit `p1`/`p2`/`p3`/`cap` nodes against `BOARD_HERO[m.id]`. `battle.js` reads it in a few places: turn start (Auto-Regen, Auto-Haste, Lookout), `damageMember` (Quick Limit, Resolve), `enemyAct` (Ghost Step, Counter), damage and healing (Wildfire, Twilight, Tidal Grace) and `spellCost` (MP Saver).
- `G.meal = { id, left }` counts down at the end of every `Battle.run()`, whatever the result. `mealIs(effect)` and `mealMult(stat)` read it; `immune()` treats the Hotpot's `ward` as immunity to every ailment.

---

## Audio

Music is sequenced live. Each track in `TRACKS` has a tempo and up to four voices written in a small text notation.

```text
{ bpm: 104, voices: [
  { w: 'square',   g: 0.038, s: 'E5:4 F5:2 E5:2 B4:8 | ...' },   // lead
  { w: 'triangle', g: 0.13,  s: pump(['E2','C2', ...], 'half') }, // bass helper
  { w: 'drum',     g: 0.04,  s: 'k:4 h:4 s:4 h:4 '.repeat(8) }   // k kick, s snare, h hat
] }
```

- A token is `NOTE:STEPS`. A step is a 16th note, so `4` is a quarter note. `r` is a rest, and `|` is only a visual bar line.
- `pump(roots, 'oct' | 'half' | 'whole')` builds bass lines from one root per bar.
- `Audio_.play(name)` schedules notes 0.25 s ahead on a 60 ms timer. Tracks loop unless `loop: false`.
- `Audio_.sfx(name)` plays one-shot effects built from tones and filtered noise.

```mermaid
flowchart LR
    T[TRACKS name] --> PS[parseSeq: tokens to notes]
    PS --> SCH[Scheduler every 60 ms<br/>queues notes 0.25 s ahead]
    SCH --> OSC[Oscillator or noise burst<br/>+ envelope]
    OSC --> MG[musicGain] --> M[master]
    SFX[sfx name] --> SG[sfxGain] --> M
    M --> OUT[(Speakers)]
```

| Track | Plays in | Track | Plays in |
| --- | --- | --- | --- |
| `title` | Title screen | `battle` | Normal battles |
| `world` | Overworld | `boss` | Boss battles |
| `sea` | On the ship | `final` | The Hollow King |
| `sky` | On the airship | `crown` | The Hollow Crown and Orun |
| `desert` | Sunscar, Mirage | `victory` | Victory fanfare |
| `town` | Most towns | `ending` | Ending, Chapter VI epilogue |
| `ashtown` | Lastlight | `gameover` | Party wiped |
| `dungeon` | Most dungeons | `ash` | Ashen Isle |
| `spire` | Hollow Spire | `abyss` | Crownfall Abyss |

Browsers block audio until the first key press or tap (`Audio_.unlock()`).

---

## Game state and saves

Everything that persists lives in the global `G` (`party.js`). `saveGame(slot)` writes the fields below as JSON to `localStorage['lanternfall_save_v2_<slot>']`. There are three manual slots (`1`, `2`, `3`) and one auto-save slot (`auto`).

| Field | Type | Meaning |
| --- | --- | --- |
| `version` | number | Save format version (currently `3`) |
| `savedAt` | ms timestamp | Shown in slot menus; **Continue** picks the newest |
| `party` | `{id, level, xp, hp, mp, weapon, armor, acc, limit, board, embers, capxp}[]` | Heroes in formation order; the first four fight. `board` is the lit Lantern Board node ids |
| `meal` | `{id, left}` or null | The active meal and how many battles it has left |
| `splits` | `{flag: seconds or null}` | Speedrun splits for this run (1.8); `null` means the Lantern was lit before splits existed |
| `clock` | number | Game minutes since 00:00 on day 1 (1.9). Missing in older saves, which start at 08:00 |
| `cards`, `lastDeck` | `{cardId: count}`, `cardId[]` or null | The *Lanterns & Lies* collection and the last deck played (1.9) |
| `inv` | `{itemId: count}` | Inventory, including key items |
| `gold`, `playTime` | number | Play time counts on the field and, since 1.8, in battle |
| `flags` | `{key: any}` | **All story progress**; see below |
| `seen`, `killed` | `{monsterId: n}` | Bestiary |
| `mapId`, `x`, `y`, `dir` | | Where to resume |
| `ship`, `onShip`, `airship`, `inAir` | | Vehicle positions |
| `lastInn` | `{town}` | Where you wake after a game over |
| `carry` | object or null | New Game+ data |

```mermaid
flowchart LR
    G[(G in memory)] -- "saveGame(slot)" --> LS[(lanternfall_save_v2_1 / 2 / 3 / auto)]
    LS -- "readSlot → migrateSave → loadGame(slot)" --> G
    OLD[(lanternfall_save_v1<br/>1.0–1.3)] -- copied once into slot 1<br/>original kept --> LS
    G -- maps rebuilt from seeds --> M[G.maps cache]
    M -- applyWorldFlags / populate --> V[What you see]
    CFGs[(lanternfall_cfg_v1)] <--> CFG[CFG settings]
```

### Versioning and migrations

Every save carries a `version`. When a slot is read, `migrateSave` applies `MIGRATIONS[v]` step by step until the save reaches `SAVE_VERSION`. To change the save format:

1. Bump `SAVE_VERSION`.
2. Add `MIGRATIONS[oldVersion] = d => ({ ...d, version: oldVersion + 1, /* reshape */ })`.
3. Never delete old migrations: a player may skip several releases.

```mermaid
flowchart LR
    v1[v1 save<br/>no version] -- "MIGRATIONS[1]" --> v2[v2<br/>version, savedAt]
    v2 -- "MIGRATIONS[2] (1.6)" --> v3[v3<br/>board, embers, capxp, meal]
    v3 -. "MIGRATIONS[3], when needed" .-> v4[v4 …]
```

### When the game saves

| Trigger | Slot |
| --- | --- |
| Menu → Save | The slot you choose |
| Resting at an inn, the Chapter VI epilogue | Current slot (one press), or choose a slot |
| The ending credits | Current slot |
| Entering a town or dungeon (if Auto-save is on) | `auto` |

`G.slot` is the current slot. It's set when you load or save, and a new game picks the first empty slot.

## Story flags reference

`G.flags` is a flat object. New features add new keys; nothing is ever removed.

| Group | Flags | Set when |
| --- | --- | --- |
| Main quest | `q1` `lantern1` `bridge` `oswin` `lantern2` `ship` `metKestrel` `kestrel` `lantern3` `dawnkey` `lantern4` `ending` | Each step of the [walkthrough](GAME_GUIDE.md#walkthrough) |
| Party | `selene` | Selene joins |
| Doors | `shrineOpen` `mineOpen` `tombOpen` `obsOpen` `spireOpen` `abyssOpen` | A sealed dungeon is first opened |
| Bosses | `boss_<dungeon>` (`hollow` `shrine` `mine` `tomb` `observatory` `spire` `abyss`), `leviathan` | A boss is defeated |
| Lanterns | `lantern_<dungeon>`, `lantern5` (Fifth Flame), `lantern_sun` | A Lantern is relit |
| Optional story | `sunseal` `chart` `airship` `bounty` `bounty_done` | Tomb, Observatory, Leviathan bounty |
| Side quests | `q_cat` `cat_found` `cat_done`, `q_locket` `locket_done`, `q_hammer` `hammer_done`, `q_stars`, `q_scholar` `scholar_done` | Quest steps |
| Arena | `arenaMet`, `cup_<id>` | Cups won |
| Chapter VI | `isle` `seenLast` `q_crown` `combo_lastlight` `mem1` `mem2` `boss_abyss` `lantern_abyss` `chapter6` `ioneThanks` | Chapter steps |
| Hearts | `q_road` `lamp_0`…`lamp_11` `road_done`; `q_grimoire` `caveOpen` `riddle_0` `riddle_1` `grimoire_done`; `q_grotto` `grottoOpen` `grotto_done`; `q_debt` `seen_undercity` `debt_done`; `q_echo` `echo_done`; `limit_<hero>`; `camp_<n>` `heartsAll`; `festival` | The five hero quests, Limits, campfire talks, the festival |
| Fishing | `q_fish` `fish_r1` `fish_r2`, `fish_<fishId>` (count caught) | Fishing |
| Forge | `forgeMet` `forged` (count) `forge_done` | Forging |
| First visits | `seenHalden` `seenFrost` `seenIron` `seenAerie` `seen_<dungeon>`, `visit_<locationChar>` | Arrival lines; world map labels |
| Containers | `chest:<mapId>:<x>,<y>`, `srch:<mapId>:<x>,<y>` | A chest opened or a container searched |
| Endless Lantern (2.1) | `seen_endless`, `endless_best` (deepest floor, from 1F), `endless_ck` (checkpoint floor, from 0), `endless_wick`; per descent `boss_endless_<f>` and `chest:endless:<f>:<x>,<y>`, cleared when a descent starts | Kept through New Game+ (except the per-descent ones) |
| Alchemy and verses (2.5) | `home_bench`, `brewed_<item>`, `brewed_total`, `q_verses`, `verse_<id>` (found), `sung_<id>` (Bram sang it), `rhyme_done`. The title song is `lanternfall_rhyme` in localStorage, shared by every save | The bench, Bram, the quest log, the title screen |
| Home (2.2) | `met_corwin`, `home_catbed`, `home_shelf`, `home_tank`, `home_musicbox`, `home_song` (the music box's song), `cat_follow`, `heard:<track>` (one per song heard) | Corwin, the house, Mittens, the music box |
| Meta | `ngplus` (cycle number), `hollow` (Hollow mode), `noEnc` | New Game+, Hollow mode, debugging |

---

## Settings

`CFG` (in `core.js`) holds player preferences. It's stored apart from the save, in `localStorage['lanternfall_cfg_v1']`, so settings survive New Game and NG+.

| Key | Values | Read by |
| --- | --- | --- |
| `muted` | boolean | `Audio_` |
| `dash` | boolean | `Field.startMove` |
| `textSpeed` | 0 Normal (55 chars/s), 1 Fast (120), 2 Instant | `Dialog` |
| `battleSpeed` | 0 (1×), 1 (2×), 2 (4×) | `frameInner` while in battle |
| `autosave` | boolean (default on) | `autoSave()` |
| `noEnc` | boolean; only takes effect after the ending | `Field.encounterCheck` |
| `bigText` | boolean | `Dialog` (21 px text, taller box) |
| `contrast` | boolean | `drawWindow` (solid black, yellow border) |
| `keys` | `{ code: action }` or `null` for the defaults | `applyKeymap()`; edited on the Controls page through `KeyCapture` |
