'use strict';
// ============================================================
//  EXTRAS (2.6): the art look, the art editor and the prequel comic, from the title screen
//  (Extras) and Config. The editor and the comic reader open over the game in the page itself;
//  while one is open the game ignores its own keys, pad and touch buttons.
// ============================================================
const Overlay = {
  open: null,   // the element on screen, or null
  show(el, onKey) {
    this.close();
    this.open = el; this.onKey = onKey || null;
    document.body.appendChild(el);
    Input.down = {}; Input.vdown = {}; Input.clear();
    return new Promise(res => { this.done = res; });
  },
  close(value) {
    if (!this.open) return;
    this.open.remove(); this.open = null; this.onKey = null;
    Input.down = {}; Input.vdown = {}; Input.clear();
    const d = this.done; this.done = null; if (d) d(value);
  }
};
// the game's input sleeps while an overlay is up
(function () {
  const upd = Input.update;
  Input.update = function (dt) { if (Overlay.open) { this.clear(); return; } return upd.call(this, dt); };
  window.addEventListener('keydown', e => {
    if (!Overlay.open) return;
    e.stopImmediatePropagation();   // registered in the capture phase, so the game's own key handler never sees it
    if (Overlay.onKey) Overlay.onKey(e);
  }, true);
})();
function overlayBox(inner) {
  const el = document.createElement('div');
  el.style.cssText = 'position:fixed;inset:0;z-index:50;background:rgba(5,4,12,.94);display:flex;flex-direction:column;font:14px system-ui,sans-serif;color:#e8dcc8';
  el.innerHTML = inner;
  return el;
}
const overlayBtn = 'background:#1c1838;color:#e8dcc8;border:1px solid #4a4380;border-radius:8px;padding:6px 12px;font:inherit;cursor:pointer';

// ---------------- the art editor ----------------
// editor.html in a frame over the game. It saves fixes to this browser (or, under tools/art_server.py,
// straight into assets/), and tells the game which pictures changed so they show at once.
async function openArtEditor() {
  if (location.protocol === 'file:') { await narrate(tl('The art editor needs the game served over http: run python3 tools/art_server.py, or use the GitHub Pages copy.')); return; }
  const changed = new Set();
  const el = overlayBox(`<div style="display:flex;align-items:center;gap:10px;padding:6px 10px;background:#0e1430;border-bottom:1px solid #2a2f5a">
    <b style="font-family:Georgia,serif;color:#f0c870">Art editor</b><span style="opacity:.7">Fixes show in the game as soon as you close this.</span>
    <span style="flex:1"></span><button data-x style="${overlayBtn}">Back to the game (Esc)</button></div>
    <iframe src="${ART_BASE}editor.html" style="flex:1;border:0;width:100%;background:#070a1a"></iframe>`);
  const onMsg = e => { if (e.origin === location.origin && e.data && e.data.lfArt && typeof e.data.rel === 'string') changed.add(e.data.rel); };
  window.addEventListener('message', onMsg);
  el.querySelector('[data-x]').onclick = () => Overlay.close();
  const frame = el.querySelector('iframe');
  frame.onload = () => { try { frame.contentWindow.addEventListener('keydown', e => { if (e.key === 'Escape' && !e.defaultPrevented && e.target.tagName !== 'INPUT') Overlay.close(); }); frame.contentWindow.focus(); } catch (e) { } };
  await Overlay.show(el, e => { if (e.key === 'Escape') Overlay.close(); });
  window.removeEventListener('message', onMsg);
  ART.reload([...changed]);
  if (changed.size) toast(tl`${changed.size} edited pictures loaded`);
}

// ---------------- the comic reader ----------------
function comicIssues() { return (ART_INDEX.comics || []).filter(c => c.pages.length); }
async function openComic(start = 0) {
  const issues = comicIssues();
  if (!issues.length) { await narrate(tl('The comic pages aren\'t beside the game.')); return; }
  let ii = Math.max(0, Math.min(start, issues.length - 1)), pi = 0;
  const el = overlayBox(`<div style="display:flex;align-items:center;gap:8px;padding:6px 10px;background:#0e1430;border-bottom:1px solid #2a2f5a;flex-wrap:wrap">
    <b style="font-family:Georgia,serif;color:#f0c870">The First Flame</b><select data-i style="${overlayBtn}"></select>
    <span data-n style="opacity:.75;min-width:90px"></span><span style="flex:1"></span>
    <button data-p style="${overlayBtn}">◀ Back</button><button data-f style="${overlayBtn}">Next ▶</button><button data-x style="${overlayBtn}">Close (Esc)</button></div>
    <div data-v style="flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:8px;cursor:pointer">
    <img data-img alt="" style="max-width:100%;max-height:100%;object-fit:contain;box-shadow:0 0 40px rgba(0,0,0,.6)"></div>`);
  const $ = q => el.querySelector(q), img = $('[data-img]'), sel = $('[data-i]');
  issues.forEach((c, i) => { const o = document.createElement('option'); o.value = i; o.textContent = `${i + 1}. ${c.title}`; sel.appendChild(o); });
  const name = n => n.startsWith('cover') ? tl('Cover') : n.startsWith('back') ? tl('Back cover') : tl`Page ${parseInt(n.replace(/\D/g, ''), 10)}`;
  const show = () => {
    const c = issues[ii];
    img.src = `${ART_BASE}${c.dir}/${c.pages[pi]}`; sel.value = ii;
    $('[data-n]').textContent = `${name(c.pages[pi])} · ${pi + 1}/${c.pages.length}`;
    const next = c.pages[pi + 1] ? `${ART_BASE}${c.dir}/${c.pages[pi + 1]}` : issues[ii + 1] && `${ART_BASE}${issues[ii + 1].dir}/${issues[ii + 1].pages[0]}`;
    if (next) new Image().src = next;   // the next page loads while you read
    try { localStorage.setItem('lanternfall_comic_place', JSON.stringify([ii, pi])); } catch (e) { }
  };
  const step = d => {
    pi += d;
    if (pi >= issues[ii].pages.length) { if (ii < issues.length - 1) { ii++; pi = 0; } else pi = issues[ii].pages.length - 1; }
    if (pi < 0) { if (ii > 0) { ii--; pi = issues[ii].pages.length - 1; } else pi = 0; }
    show();
  };
  try { const p = JSON.parse(localStorage.getItem('lanternfall_comic_place')); if (start < 0 && p && issues[p[0]]) { ii = p[0]; pi = Math.min(p[1], issues[ii].pages.length - 1); } } catch (e) { }
  sel.onchange = () => { ii = +sel.value; pi = 0; show(); };
  $('[data-p]').onclick = () => step(-1); $('[data-f]').onclick = () => step(1); $('[data-x]').onclick = () => Overlay.close();
  $('[data-v]').onclick = e => step(e.clientX < innerWidth / 3 ? -1 : 1);
  show();
  const pad = setInterval(() => {   // a gamepad turns pages too
    const gp = navigator.getGamepads ? [...navigator.getGamepads()].find(Boolean) : null; if (!gp) return;
    const b = i => gp.buttons[i] && gp.buttons[i].pressed, now = b(15) || b(0) ? 1 : b(14) ? -1 : b(1) ? 9 : 0;
    if (now && now !== pad.last) { if (now === 9) Overlay.close(); else step(now); }
    pad.last = now;
  }, 80);
  await Overlay.show(el, e => {
    if (e.target === sel) return;
    if (['ArrowRight', 'ArrowDown', 'PageDown', ' ', 'Enter', 'KeyD'].includes(e.key) || e.code === 'KeyD') { e.preventDefault(); step(1); }
    else if (['ArrowLeft', 'ArrowUp', 'PageUp', 'Backspace'].includes(e.key) || e.code === 'KeyA') { e.preventDefault(); step(-1); }
    else if (e.key === 'Escape' || e.code === 'KeyX') Overlay.close();
  });
  clearInterval(pad);
}

// ---------------- Extras (title screen) ----------------
async function extrasMenu() {
  let idx = 0;
  while (true) {
    const comics = comicIssues().length;
    const items = [{ label: tl('Art'), right: ART.lookLabel(), disabled: ART.ok === false }, { label: tl('Read the comic'), right: comics ? tl`${comics} issues` : '', disabled: !comics },
      { label: tl('Art editor'), disabled: ART.ok === false || location.protocol === 'file:' || !!ART_INDEX.packs }, { label: tl('Back') }];
    const helps = [ART.ok === false ? tl('The art folder isn\'t beside the game, so it plays in the original vector look.') : tl('Full resolution, pixel art or the original vector drawing and synth. F8 and F9 switch too.'),
      tl('Lanternfall: The First Flame, the prequel comic. Arrows or tap to turn pages.'),
      tl('Clean up and redraw the game\'s pictures and animations. Your fixes show in the game.'), ''];
    const k = await listMenu({ x: W / 2 - 140, y: 190, w: 280, rows: items.length, title: tl('Extras'), items, index: idx, help: i => helps[i], helpY: H - 52,
      lr(i, d) { if (i === 0 && ART.ok !== false) { cycleLook(d); Audio_.sfx('cursor'); UI.close(this, -2); } } });
    if (k === -1 || k === 3) return;
    if (k === -2) { idx = 0; continue; }
    idx = k;
    if (k === 0) cycleLook(1);
    if (k === 1) await openComic(-1);
    if (k === 2) await openArtEditor();
  }
}
function cycleLook(d) {
  const i = ART_LOOKS_LIST.findIndex(l => l.id === ART.look), n = ART_LOOKS_LIST.length;
  ART.setLook(ART_LOOKS_LIST[(i + (d || 1) + n) % n].id, true);
}
