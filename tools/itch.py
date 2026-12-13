"""Packs Lanternfall for itch.io's browser upload.

  python3 build.py            (first: index.html must be current)
  python3 tools/itch.py       -> dist/lanternfall-itch.zip (and dist/itch/, the same files unzipped)

itch.io takes at most 1,000 files in an HTML5 zip (and 500 MB unpacked, 200 MB a file). The art
alone is about 1,450 pictures, so they go into a few bundle files (packs/*.bin): each is the pictures'
bytes one after another, and ART_INDEX.packs in the copied index.html says where each picture starts
and ends. The game fetches the packs and turns every picture into a blob URL (src/artpack.js): pixel
art first, full resolution after, and its own vector drawing until they arrive. Music and comic pages
stay as files: they load as they're needed and there are only a couple of hundred.

The copy has no app manifest, service worker or art editor: itch.io runs the game in a frame, where
installing doesn't work, and the editor saves into assets/.
"""
import json, pathlib, re, shutil, sys, zipfile

root = pathlib.Path(__file__).resolve().parent.parent
OUT = root / 'dist' / 'itch'
ZIP = root / 'dist' / 'lanternfall-itch.zip'
PACK_MB = 6          # a pack is about this size, so the art arrives in steps rather than one long wait
MAX_FILES, MAX_BYTES, MAX_FILE = 1000, 500 * 2**20, 200 * 2**20

html = (root / 'index.html').read_text()
m = re.search(r'^const ART_INDEX = (\{.*\});$', html, re.M)
if not m:
    sys.exit('itch.py: no ART_INDEX in index.html; run python3 build.py first')
art = json.loads(m.group(1))
if art.get('base'):
    sys.exit('itch.py: index.html is a modded build; run python3 build.py (without --mod) first')

A = root / 'assets'
pixel = [r for r in art['files']]
hd = ['hd/' + r[:-4] + '.webp' for r in art['hd']]
missing = [r for r in pixel + hd if not (A / r).is_file()]
if missing:
    sys.exit(f'itch.py: {len(missing)} pictures in ART_INDEX are missing from assets/, e.g. {missing[:3]}; run python3 build.py')

if OUT.exists():
    shutil.rmtree(OUT)
(OUT / 'packs').mkdir(parents=True)


def packs_of(rels, kind):
    """Group pictures by their top folder (backgrounds, monsters, ...) into packs of about PACK_MB."""
    groups = {}
    for r in rels:
        top = r.split('/')[1 if kind == 'hd' else 0] if r.count('/') > (1 if kind == 'hd' else 0) else 'misc'
        groups.setdefault(top, []).append(r)
    out = []
    for top, items in sorted(groups.items()):
        cur, size = [], 0
        for r in items:
            n = (A / r).stat().st_size
            if cur and size + n > PACK_MB * 2**20:
                out.append((top, cur)); cur, size = [], 0
            cur.append(r); size += n
        if cur:
            out.append((top, cur))
    return out


packs = []
for kind, rels in (('px', pixel), ('hd', hd)):
    for i, (top, items) in enumerate(packs_of(rels, kind)):
        name = f'packs/{kind}-{top}-{i}.bin'
        entries, off = [], 0
        with open(OUT / name, 'wb') as f:
            for r in items:
                b = (A / r).read_bytes()
                f.write(b)
                entries.append([r, off, len(b)])
                off += len(b)
        packs.append({'file': name, 'hd': kind == 'hd', 'items': entries})

art['packs'] = packs
html = html.replace(m.group(0), 'const ART_INDEX = ' + json.dumps(art, separators=(',', ':')).replace('</', '<\\/') + ';', 1)
# no app install in itch's frame: drop the manifest link (the service worker only registers beside sw.js, which isn't copied)
html = re.sub(r'<link rel="manifest"[^>]*>\n', '', html)
(OUT / 'index.html').write_text(html)

for name in ('favicon-32.png', 'apple-touch-icon.png'):
    if (root / 'icons' / name).is_file():
        (OUT / 'icons').mkdir(exist_ok=True)
        shutil.copy2(root / 'icons' / name, OUT / 'icons' / name)
for a in art['audio']:
    (OUT / 'audio').mkdir(exist_ok=True)
    shutil.copy2(root / 'audio' / f'{a}.mp3', OUT / 'audio' / f'{a}.mp3')
for c in art['comics']:
    d = OUT / c['dir']
    d.mkdir(parents=True, exist_ok=True)
    for p in c['pages']:
        shutil.copy2(root / c['dir'] / p, d / p)

# itch's limits, checked here rather than on upload
files = [p for p in OUT.rglob('*') if p.is_file()]
total = sum(p.stat().st_size for p in files)
big = max(files, key=lambda p: p.stat().st_size)
problems = []
if len(files) > MAX_FILES:
    problems.append(f'{len(files)} files (itch takes {MAX_FILES})')
if total > MAX_BYTES:
    problems.append(f'{total / 2**20:.0f} MB unpacked (itch takes {MAX_BYTES / 2**20:.0f} MB)')
if big.stat().st_size > MAX_FILE:
    problems.append(f'{big.relative_to(OUT)} is {big.stat().st_size / 2**20:.0f} MB (itch takes {MAX_FILE / 2**20:.0f} MB a file)')
if problems:
    sys.exit('itch.py: too big for itch.io: ' + '; '.join(problems))

if ZIP.exists():
    ZIP.unlink()
with zipfile.ZipFile(ZIP, 'w', zipfile.ZIP_DEFLATED) as z:
    for p in sorted(files):
        # pictures, sound and packs are already compressed: store them, deflate the page
        z.write(p, p.relative_to(OUT).as_posix(), compress_type=zipfile.ZIP_DEFLATED if p.suffix == '.html' else zipfile.ZIP_STORED)
print(f'itch.py: wrote {ZIP.relative_to(root)}: {len(files)} files, {total / 2**20:.0f} MB '
      f'({len(pixel)} pixel and {len(hd)} full-resolution pictures in {len(packs)} packs, '
      f'{len(art["audio"])} sounds, {sum(len(c["pages"]) for c in art["comics"])} comic pages)')
