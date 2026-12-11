# Lanternfall: The First Flame (Comic Studio project)

The prequel comic, set up for [Comic Studio](https://github.com/CptNope/Comic-Studio) and a local
ComfyUI. The plan and the full design bible are in [`../PLAN.md`](../PLAN.md); this folder is what
gets painted.

| File | What it holds |
| --- | --- |
| `project.yaml` | The **series canon**. Every issue is painted from it: the style and negative words, 54 cast descriptions (each character at each age, creatures, props), 28 places, each character's never list (`cast_avoid`) and the names the model must never see. |
| `_cast/cast.json` | What each of the 79 reference sheets shows. |
| `_cast/comic-bible.md` | The series bible the studio shows (press **B**): rules for the image model, eras, every character with their sheet and colours, places, the order the sheets are made in, and the continuity ledger. |
| `_cast/jobs/*.sheets.json` | The sheet paintings, in stages A to I. |
| `01-two-halves/issue.yaml` | Issue 1, the pilot: cover, 8 pages, 32 panels and a back-cover ad for the game. |

It needs a Comic Studio with **series canon** (issues read `project.yaml`), sheets drawn from other
sheets and `cast_avoid`. Older versions would ignore most of `project.yaml`.

## Set up

1. Copy this folder into Comic Studio's `comics/` folder, so it is `comics/first-flame/`.
2. Check the pilot: `python comic.py check comics/first-flame/01-two-halves/issue.yaml`. It prints
   every prompt, then any consistency warnings. Read a few prompts before painting anything.

## Order of work

**1. Reference sheets, in stages.** Queue each stage (put a `.job.json` in Comic Studio's `queue/`
folder with `{"cmd": "pipeline", "config": "comics/first-flame/_cast/jobs/<stage>.sheets.json"}`),
then choose one take of every sheet in the studio (Bible, the sheet, **Use this**) before the next
stage. A stage that draws sheets from others can only run once those are chosen.

| Stage | What | For |
| --- | --- | --- |
| A-arc1-people | Ozymar, Nereus, Ysolde, Ione's ancestor, the first Sultana | Arc I |
| B-arc1-drawn-from-1 | Old Ozymar, Orun, Ozymar as a boy (drawn from young Ozymar) | Arc I |
| C-arc1-drawn-from-2 | Orun turning, Orun as a boy (drawn from Orun) | Arc I |
| D-arc1-drawn-from-3 | The Hollow King (drawn from Orun turning) | Arc I |
| E-arc1-world | Arc I creatures, props and places | Arc I |
| F-arc2-people | Arin at 12, Lyra at 11, Kestrel, Oswin, Maren, Vane, Ivy, Mittens, the Hollow King's shadow | Arc II |
| G-arc2-drawn-from-1 | Arin at 19, Lyra at 18, Selene at 15 | Arc II |
| H-arc2-drawn-from-2 | Vesper, Davin, Rowena, Mira | Arc II |
| I-arc2-world | Arc II creatures, props and places | Arc II |

The pilot needs stages A to E. Approve a sheet only when every part of its description shows, props
are in the stated hand, the colours match the bible's swatches, and there is no text on it.

**2. Face cards.** `python faces.py cards comics/first-flame/_cast/sheets comics/first-flame/_cast/cards`
(again whenever a character sheet changes).

**3. Paint the issue.** Queue
`{"cmd": "pipeline", "config": "comics/first-flame/01-two-halves/issue.yaml", "skip_finalize": true}`.
Three takes a panel; about 2 to 3 hours for the pilot on an 8 GB laptop GPU.

**4. Pick by likeness.** `python faces.py plan comics/first-flame/01-two-halves`.

**5. Fix in the studio.** `python comic.py build comics/first-flame/01-two-halves/issue.yaml --quick`,
then `Edit comic.bat`. Review every page, pick takes, move balloons, repaint what needs it, then
**Rebuild pages**. The final build without `--quick` writes the print and reader PDFs.

## Keeping it consistent

- Change a description in `project.yaml` (and in `../PLAN.md`), never in an issue. `check` lists any
  issue that replaces one.
- A new age or form is a new cast name (`ARIN@19`), with its sheet drawn from the earlier one.
- Never put a name in `art`: `check` warns about every name listed in `names:`.
- Each panel says the story state it needs in `notes` (lamps lit or dark, the crown's size), from the
  continuity ledger in the bible.
- Arc I issues set `style_extra: "ancient kingdom, timeless mythic age, white sandstone and gold"` and
  the era negatives in `negative_extra`; Arc II issues use the Arc II words from the bible.
