# Testing Lanternfall

Lanternfall has no unit tests. It's tested by **playing it**: either by hand in a browser, or automatically with a headless browser that presses keys for you. This page covers both.

## Contents

- [Quick checks by hand](#quick-checks-by-hand)
- [The play-test harness](#the-play-test-harness)
- [Scenarios](#scenarios)
- [How the harness works](#how-the-harness-works)
- [Writing a new scenario](#writing-a-new-scenario)
- [Balance simulator](#balance-simulator)
- [Debugging tricks](#debugging-tricks)
- [Docs checks](#docs-checks)
- [Continuous integration](#continuous-integration)

---

## Quick checks by hand

1. `python3 build.py`
2. Open `index.html` in a browser and open the developer console (F12).
3. Add `?noenc` to the URL to turn off random encounters while you walk around.
4. Nothing should appear in red in the console.

| Check | How |
| --- | --- |
| New Game starts | Title → New Game → the intro text → Brightwater |
| Old saves load | Keep an old save in your browser, then Continue |
| Touch controls | Use the browser's device toolbar (Ctrl+Shift+M) with a touch device selected |
| Audio | Press a key first (browsers block audio until you do), then M to toggle |

---

## The play-test harness

`tools/playtest.py` drives the real game in headless Chrome. It seeds a save, presses keys, takes screenshots, and **fails if the page logs any JavaScript error**.

```bash
pip install playwright
playwright install chromium            # or set CHROME=/path/to/chrome to use one you have

python3 build.py
python3 tools/playtest.py                                  # default scenarios, screenshots in playtest-shots/
python3 tools/playtest.py index.html /tmp/shots chapter    # one scenario, chosen output folder
```

The output looks like this:

```text
shot 01_isle_cutscene
isle cutscene presses 12 isle= True obj= Chapter VI: Sail or fly to the island that rose in the far northeast sea.
...
finale presses 422 boss_abyss True chapter6 True crown item True
ERRORS: 0
```

The exit code is `0` when there were no errors and `1` otherwise, so it can gate CI.

---

## Scenarios

| Scenario | What it does | Checks | Screenshots |
| --- | --- | --- | --- |
| `chapter` | Loads a post-ending save at Lv 45 and plays Chapter VI from start to end: the isle rising, Lastlight, Warden Ione, the Ward Hall, the Abyss, a memory scene, both boss phases (HP shrunk to 400) and the epilogue | `isle`, `q_crown`, `combo_lastlight`, `mem1`, `boss_abyss`, `chapter6` flags; the Crown of Dusk & Dawn received | `01`–`09` |
| `orun` | Real battles against Orun, Ashen Isle monsters and Abyss monsters on their own backgrounds | Battles finish; materials drop | `10`–`12` |
| `systems` | Gets the fishing rod, fishes until a catch, forges at Orrin's, toggles Config, opens the quest log and the Lastlight shop | A fish in the inventory; the Forgeheart Ring forged; `CFG` saved | `13`–`19` |
| `newgame` | Starts a fresh game, walks with auto-dash, checks the isle is still underwater, fights an early encounter and an isle encounter | Party is Arin and Lyra at Lv 1; isle tiles are `~` before the ending; isle encounters use the `ash` background | `20`–`21` |
| `comfort` | Seeds a 1.x save and checks it migrates into slot 1; saves to slot 2; auto-save on entering a town; Config; a battle at 4× where round 2 is repeated with Shift; equipment optimisation; the Log; a fake gamepad walking the hero; the post-game encounter toggle; the title's Load Game menu | Save `version` 2, legacy key kept, Auto slot written, repeat deals damage, the hero moves on gamepad input | `22`–`27` |
| `hearts` | All five hero quests from a post-Chapter-VI save: Elder Maren and the 12 lamps (the last wakes the Lamp-Eater), Mira and the Ember Caves riddles and Hearth Warden, Wenna and the Grotto, the jail trapdoor and Vane, an inn dream where Selene fights alone, every hero using a Limit in one battle, a campfire talk, the festival | Each quest's `*_done` and `limit_*` flags and weapon; the Undercity exits to the jail; Limit gauges empty after use; Heartlight received | `30`–`41` |
| `depth` | The 1.6 systems from a Lv 45 save at the Ironhold inn (seeded as a 1.x save, so it also tests the v1→v3 migration) | 19 named checks: 16 Embers each after migration; lighting Vigor with the keyboard; Counter and MP Saver; Vigor's +10% HP; cooking Grilled Trout at the inn and its +12% ATK; fire healing a Magma Slime; Haste and Slow turn speed; the meal counting down; Vane's phase change and its announcement; a rare steal; Sable's two rewards; the board and meal surviving save/load. A failed check counts as an error | `42`–`47` |
| `drowned` | 1.7 from a post-game save in Port Halden (Oswin's quest done) | 22 named checks: Wenna's chart; Brann's bell and its cost; diving onto the sea floor below the spot; entering Nerith; the palace staying shut until Ysolde; Nereus, the Crown and the Rift opening; the Tide and Tidesong; surfacing at another spot; digging map 1; map drops; Old Ivy and a moth ride with no battles; the Undermarket in and out; black-market prices; a save on the sea floor | `48`–`57` |
| `platform` | 1.8 from a fresh start and a post-game save | 13 named checks: trophies unlocking from flags and stored outside the slots; Light Fingers from a rare steal; pre-1.8 saves marking earlier splits unknown; a split's time and delta; play time counting in battle; the battery saver's frame rate; save export, import and refusing a foreign file; and, over a local web server, the service worker taking control, the manifest parsing and an offline reload | `58`–`62` |
| `living` | 1.9 from a fresh start and a post-game save | 26 named checks: the clock running and saving; dusk and night; the inn's *Stay until night*; night encounters and night-only NPCs; weather rolling by region and changing fire and water damage in battle; Berserk and Stop on heroes and enemies, the charms preventing them and bosses ignoring Stop; Tess's starter deck, the deck screen and a full card game with a Lie; Mags's job, the night-only hatch, being caught by a guard, a search proving the vault has an unseen route in and out, the opal and the Night Cloak | `63`–`73` |
| `tiles` | 1.10 tile cache, from a post-game save | 5 named checks: the field draws through the cache; cached tiles match tiles drawn one by one on 18 maps (world, sea floor, vault, towns of every theme, six dungeon floors, interiors) at scale 1, and on 8 of them at 2 and 1.37, comparing 4×4-pixel block averages (Chrome's antialiasing moves by a level or two when a shape moves, so exact pixels can't match); a changed tile rebuilding the cache; the cached world drawing faster | `74`–`75` |
| `mods` | 2.0 mods: builds `mods/example` with `build.py --mod`, plays it, then takes its save to the real game | 11 named checks: the build succeeds; the title knows the mod; the Ember Fox, its drawing, the Ember Tail in Lastlight's shop and the Ashen Isle's day and night tables; a one-field patch leaving the rest; a battle with two Ember Foxes; a save recording its mods; that save loading in the real game with the mod's items left out, the player told, and the field carrying on | `76`–`78` |
| `editor` | 2.0 town editor, in a wide browser window | 14 named checks: `?edit` opens the editor with the town's people; every town passes the walk check in the browser; a fence across the way in, crates on a doorstep and a fenced-in townsperson are each caught; dragging a shop onto the Elder flags him and undo puts it back; painting a row of lamp posts; a too-small building refused and a house added; turning it into an inn; Walk around and Esc back; edits surviving a reload; the exported file building as a mod and passing the check | `79`–`81` |
| `i18n` | 2.0 languages: plays in the pseudo language (`?lang=pseudo`), records every string drawn on the canvas, then builds a French test mod | 8 named checks: `?lang` switches the game and content names; every string drawn on the title, dialogue, each field menu, a shop and a battle is translated; `template.json` has every line the game asked for; the saved language is remembered and English comes back; a language mod builds; its line, a reordered `{1} … {0}`, English where untranslated and its name in Settings; a translation that drops a value stops the build | `82`–`85` |
| `endless` | 2.1 from a post-game save in Brightwater, then a fresh start | 22 named checks: 120 Endless Lantern floors have stairs both ways and a boss on every fifth; floors are seeded and borrow the old dungeons' looks; Hesper appears only after the ending and sends you to 1F; foes are rescaled to the depth; going down records the depth and drops the floor above; the 5F echo is a scaled Gloomcap, and beating it pays out and unlocks a 6F checkpoint; the stairs up lead back to the well; Hesper then offers 6F, and that descent starts fresh; the 10F trophy; in Hollow mode the inn heals nobody, Run is greyed out and bosses get a third phase (not in Normal mode); save slots show Hollow; New Game → Hollow | Hesper, 1F, the 5F echo, the 6F offer, a Hollow battle, the mode menu |
| `home` | 2.2 from a post-game save in Brightwater with the cat found and four fish caught | 35 named checks: Corwin is there; his menu lists four upgrades and the first builds Mittens' bed for 250 G; the music box waits for the first Lantern; the house gains the bed, shelf, tank and music box; Mittens sleeps in her bed; the shelf has trophies; the music box lists heard songs and learns new ones; a chosen song plays at home, not outside, and again on coming home; Mittens follows when asked, one step behind and never blocking, into another town, an inn, a dungeon, the sea floor (behind the bell) and the world map, rides aboard the ship unseen and hops off with you, catches up after a cutscene moves you, sits in on fights (a foe can lose its action to her, bosses ignore her, she can find an item after a win, and she stays out of fights when left at home), and goes home; the compass finds the nearest unopened chest, has nothing to point at once all are open, and shows only in dungeons and only when switched on | Corwin's menu, the house, the music box, Mittens following in town, on the sea floor and on the world map, Mittens in battle, the compass |
| `guests` | 2.4 from a post-game save in Frostmere, with story flags set for each quest in turn | 19 named checks: Wren is your guest while the Observatory is open, is missing from Frostmere and walks behind you with Mittens behind him; he fights, his Starlight hurts a foe, Slow Orbit works once a fight, and he isn't in the party list; after the Wyrm he goes home and Ione comes with the lamp; she heals only when someone is hurt, and then everyone; Brann is only with you at sea, only until the Leviathan, and has no water move; battles can force a guest or none | Wren following with Mittens, Wren in battle |
| `verses` | 2.5 from a post-game save in Brightwater with an Ember Core, bombs, Minnows and Potions | 19 named checks: Corwin can build the bench and it stands in the house; recipes show once you hold the first ingredient; brewing turns an Ember Core and two bombs into two Ember Flasks, and Minnows and Potions into Hi-Potions; every recipe uses real items; the flasks beat a plain bomb; ten brews earn Alchemist; the Ember verse lies beside the relit Ember Lantern and not beside a dark one; picking it up starts the quest; Bram sings it; with all seven he sings the whole rhyme and it unlocks, with its trophy, the music box and the quest done; the title screen then plays the rhyme | The bench, its menu, a verse beside a Lantern |
| `art` | 2.6, served over http like GitHub Pages, then `index.html` copied alone | 15 named checks: the art pack loads in full resolution by default with its pictures, animations, sounds and ten comic issues; the title uses the full-resolution picture; pixel art and vector can be chosen and are kept after a reload; the comic opens at issue 1's cover, arrow keys turn pages while the title menu ignores them, Escape closes it; the art editor opens over the game with every picture, and a fix saved there shows in the game as soon as it closes; `index.html` alone falls back to vector without errors. The `tiles` scenario runs in the vector look, which is what the tile cache draws | The title in full resolution, the comic reader, the art editor |
| `readme` | Takes clean screenshots for the README | — | Lastlight, Ashen Isle, Abyss, Hollow Crown, fishing |

```mermaid
flowchart LR
    subgraph chapter
      c1[Seed a post-ending save] --> c2[World: the isle rises] --> c3[Lastlight + Ione] --> c4[Abyss 1F → 2F memory] --> c5[4F: Crown → Orun] --> c6[Epilogue]
    end
    subgraph systems
      s1[Frostmere: get the rod] --> s2[Fish: wait, bite, reel] --> s3[Ironhold: forge] --> s4[Config, quests, shop]
    end
    subgraph newgame
      n1[Clear storage] --> n2[Intro] --> n3[Walk] --> n4[Isle still hidden] --> n5[Encounters]
    end
```

---

## How the harness works

```mermaid
sequenceDiagram
    participant Py as playtest.py
    participant Br as Headless Chrome
    participant G as Game (index.html)
    Py->>Br: open file://index.html
    Py->>G: localStorage.setItem(save JSON)
    Py->>Br: reload, press Enter (Continue)
    loop each step
        Py->>G: evaluate "void runScript(async () => { ... })"
        Py->>Br: press Enter until Script.running == 0 and UI.stack is empty
        Py->>Br: screenshot
        Py->>G: evaluate checks (G.flags, hasItem, G.mapId)
    end
    Br-->>Py: console errors and page errors collected throughout
    Py->>Py: exit 1 if any error
```

**Key helpers**

| Helper | Purpose |
| --- | --- |
| `boot(save)` | Clears storage, writes a **1.x-format** save (so every scenario also exercises the migration), reloads, and presses Enter to Continue |
| `run(js)` | Starts a game script, such as `await talkIone()` or `await enterLocation('G')`. It uses `void runScript(...)` so `evaluate` doesn't wait on the game's promise |
| `until_idle()` | Presses Enter until no script is running and no UI is open (it skips through dialogue) |
| `ev(js)` | Reads game state: `G.flags.isle`, `hasItem('forge_ring')`, `fishKinds()` |
| `shot(name)` | Saves a screenshot |

**Seeding saves.** `POST` in the script is a post-ending save at Lv 45 with the whole party. Copy it and adjust the `flags`, `mapId`, `x`, `y` and `inv` to start anywhere. The save format is documented in [ARCHITECTURE.md](ARCHITECTURE.md#game-state-and-saves).

**Fast bosses.** Before a fight, `ev("MONSTERS.crown.hp = 400")` shrinks a boss so a scenario finishes quickly. This tests the flow, not the balance. For balance, see [ROADMAP ST-1](../ROADMAP.md#13x--stabilise).

**Mini-games.** The fishing scenario reads the UI component's state (`UI.top().state`, `.pos`, `.zone`) and presses Enter at the right moment, so it's deterministic.

---

## Writing a new scenario

```python
if want('myquest'):
    s = json.loads(json.dumps(POST))                    # copy the base save
    s['flags'].update({'q_scarf': True}); s['mapId'] = 'frostmere'; s['x'] = 6; s['y'] = 14
    await boot(s); await until_idle()
    await run("await talkMarta()"); await until_idle()
    assert await ev("G.flags.scarf_done") is not True   # not finished yet
    await run("const m = getMap('observatory:0'); await changeMap(m.id, m.extras.spot.x, m.extras.spot.y + 1, 'up')", 800)
    await run("await Field.map.entities.find(e => e.kind === 'glint').talk()"); await until_idle()
    print('scarf', await ev("hasItem('red_scarf')"))
    await shot('30_scarf')
```

Run it with `python3 tools/playtest.py index.html /tmp/shots myquest`.

**Tips**

- Always wrap game calls in `run(...)`. Never `await` a game promise directly in `evaluate`.
- After any `run`, call `until_idle()` before the next step.
- Use `G.x`, `G.y`, `G.dir` and `Field.anim = null` to place the player exactly; use `changeMap(...)` to move between maps with all the hooks.
- `ev("G.scene.enemies.forEach(e => e.hp = 1)")` ends a battle on the next hit.

---

## Balance simulator

`tools/balance_sim.py` answers "is this boss fair?" with numbers. It loads the game, injects `tools/balance_sim.js`, which makes the **real** battle code run instantly and lets a simple AI play the party, and then fights each scenario many times.

```bash
python3 tools/balance_sim.py        # 40 runs per scenario
python3 tools/balance_sim.py 100    # more runs, steadier numbers
```

```text
scenario                                 win  rounds (min-max)   KOs  items used per fight
Chapter VI finale Lv42 shop              68%     22 (5-27)      2.4   hiether:3.5 remedy:3.5 plume:0.9 ...
Chapter VI finale Lv42 mid               82%     22 (9-28)      1.4   hiether:4.0 xpotion:0.3 plume:0.5
Chapter VI finale Lv50 best             100%     13 (11-16)      0.0   hiether:1.9 remedy:1.4
```

```mermaid
flowchart LR
    SC[Scenario<br/>party, level, gear, items, bosses] --> SET[setup: build the party<br/>with makeMember + gear]
    SET --> B[new Battle with the real rules<br/>wait and fade made instant]
    B --> AI[AI commandPhase<br/>revive, heal, Barrier, Remedy,<br/>then the strongest attack]
    AI --> B
    B --> R[win or lose, rounds, KOs, items]
    R --> T[(table)]
```

The 1.5 scenarios add the five hero-quest bosses at Lv 44, plus Selene alone against Vesper's Echo (a scenario's `party` can be a single hero).

2.4 adds pairs with and without each guest (`{'opts': {'guest': 'wren'}}`) for the Leviathan at Lv 18 (new `EARLY` gear), the Astral Wyrm at Lv 36 and the Chapter VI finale at Lv 42. With 60 to 80 runs: the Leviathan 98–100% either way (about 4 rounds shorter with Brann), the Wyrm 72–85% → 82–94%, the finale 84% → 92%.

A scenario can have a sixth field, a dict with `opts` (passed to `new Battle`) and `flags` (set on `G.flags`). 2.1 uses it for the Endless Lantern (`{'opts': {'depth': 24}}` fights as on 25F) and Hollow mode (`{'flags': {'hollow': True}}`). Run just those with `SIM_ONLY=endless` or `SIM_ONLY=hollow`. With the hero weapons at Lv 50, the AI wins every fight up to about 40F and almost none on 50F: the wall is meant to be somewhere around there, and further down with a lit Lantern Board and a meal, which the simulator doesn't use.

**The AI** uses a Limit whenever one is ready, revives fallen heroes, heals when two or more are hurt, keeps Barrier and Rally up against bosses, cures a silenced healer with a Remedy, and otherwise uses each hero's strongest affordable attack. It never uses combos, so real players usually finish a little faster.

**Loadouts:** `SHOP` (Lastlight shop gear), `MID` (loot from the Spire and the tomb, mid arena prizes) and `BEST` (forged weapons and top prizes). Add your own dictionaries for other points in the game.

## Debugging tricks

Paste these into the browser console while playing.

| Goal | Console |
| --- | --- |
| No encounters | Open `index.html?noenc`, or `G.flags.noEnc = true` |
| Play in a language | `index.html?lang=es`; `?lang=pseudo` shows untranslated English (see [content/lang/README.md](../content/lang/README.md)) |
| Tiles without the cache | Open `index.html?nocache`, or `TileCache.enabled = false` |
| A town's problems | `townProblems('brightwater')`, or open `index.html?edit` |
| What the tile cache is doing | `TileCache.stats` (chunks on screen, chunks built, moving squares redrawn) |
| Teleport on the world map | `G.x = 79; G.y = 10` |
| Go to a map | `runScript(() => changeMap('abyss:3', 18, 14, 'up'))` |
| Enter a location | `runScript(() => enterLocation('G'))` |
| Give an item | `addItem('fishing_rod')` |
| Set a flag | `G.flags.isle = true; applyWorldFlags(getMap('world'))` |
| Level up | `G.party.forEach(m => { m.level = 45; m.xp = xpForLevel(45); }); healAll()` |
| Start a battle | `runScript(() => startBattle(['crown'], { boss: true, bg: 'crownfall' }))` |
| Print the world | `console.log(getMap('world').tiles.map(r => r.join('')).join('\n'))` |
| Current objective | `mainObjective()` |
| List saves | `ALL_SLOTS.map(s => slotSummary(s))` |
| Save to a slot | `saveGame('2')` |
| Wipe every save | `localStorage.clear()` |
| Fake a gamepad | `navigator.getGamepads = () => [{ buttons: Array.from({length: 16}, (_, i) => ({ pressed: i === 13 })), axes: [0, 0] }]` (holds D-pad down) |

---

## Docs checks

```bash
python3 tools/gentables.py                                  # regenerate docs/GAME_GUIDE.md from data.js
tools/check_mermaid.sh README.md ROADMAP.md CHANGELOG.md docs/*.md
```

`check_mermaid.sh` renders every diagram with the Mermaid CLI and lists any that fail to parse. GitHub would show those as an error box. Set `CHROME=/path/to/chrome` to skip downloading a browser.

---

## Continuous integration

`.github/workflows/playtest.yml` runs on every pull request and on pushes to `main`. It:

1. runs `node tools/content.js --selftest`, which plants 24 typical content and mod mistakes and fails unless the content checker catches each one, then checks a good mod merges;
1. builds the game, which first checks `content/` (schemas and references, `tools/content.js`) and then runs the load-order check (`tools/load_check.js`: the joined script must load in Node without an error), and fails if `index.html` doesn't match `src/` (someone forgot to run `build.py`);
2. regenerates the game guide and `content/lang/template.json` and fails if either is out of date;
3. also checks `manifest.webmanifest` and `sw.js` match the build, then runs the `chapter`, `systems`, `newgame`, `comfort`, `hearts`, `depth`, `drowned`, `platform`, `living`, `tiles`, `mods`, `editor` and `i18n` scenarios, failing on any JavaScript error or failed check;
4. uploads the screenshots as a `playtest-screenshots` artifact.

```mermaid
flowchart LR
    PR[Pull request] --> CS[content.js --selftest] --> B[python3 build.py<br/>checks content/<br/>git diff index.html]
    B --> GG[gentables.py<br/>git diff GAME_GUIDE.md]
    GG --> PT[playtest.py<br/>13 scenarios]
    PT --> A[(screenshots artifact)]
    PT -->|any JS error| X[❌ fail]
    PT -->|ERRORS: 0| OK[✅ pass]
```
