# Art pipeline

How the art pack in `assets/` and the music and sound in `audio/` were made: generated locally in
ComfyUI on a laptop with an 8 GB GPU, then cleaned and cut to the game's sizes. Nothing here runs in
the build or the game; it's kept so the art can be made again or extended.

| File | What it is |
| --- | --- |
| `art_manifest.py` | Writes `manifest.json` from the game's own data: every character, monster, background, prop, tile and icon, with its prompt, size and file path. Run it from the repo root after adding something new. |
| `manifest.json` | That list (731 pictures). |
| `lanternfall_batch.py` | Runs the stages (heroes, walk, poses, monsters, backgrounds, props, tiles, and the later front-view, world and interior redos), picks the best take of each, and cleans it into `assets/`. |
| `lanternfall.lanternfall.json`, `picks.json` | The batch settings, and the takes chosen by hand. |
| `pipeline.py`, `pixel_clean.py` | The ComfyUI client and the cut-out, grid-reduction and palette tools it uses. |
| `hd_export.py` | Cuts the full-resolution pictures (`assets/hd/*.webp`) from the same renders at 4x (backgrounds and the painted world map at 2x). |
| `audio.py`, `audio.yaml` | The 25 music tracks (ACE-Step 1.5), 7 jingles and 71 sound effects (Stable Audio Open Small). |

[PIPELINE.md](PIPELINE.md) is the batch's own guide: stages, timings and how to run it through the
sprite-tools queue. The comic's scripts and series canon are in [`comics/`](../../comics/PLAN.md).

Models: MOSS-Image with a pixel-art LoRA for single pictures, Qwen-Image-Edit 2511 with a
four-direction walk LoRA for walk sheets, poses and animation frames. All are Apache 2.0.

## Fixing pictures

Use the art editor (`editor.html`, or Extras → Art editor in the game). To save straight into
`assets/`, run `python3 tools/art_server.py` and open the game it serves; then commit the changed
files and run `python3 build.py`.
