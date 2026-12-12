"""Serve Lanternfall locally with the art editor saving straight into the repo.

  python3 tools/art_server.py            opens http://127.0.0.1:8765/ (the game; Extras → Art editor)
  python3 tools/art_server.py --editor   opens the editor on its own page
  python3 tools/art_server.py --port 9000 --no-open

The editor's Save writes the fixed picture over assets/<path>. The first time a picture is saved,
its original is copied to .art-originals/<path> (ignored by git), so Revert can put it back and
"?orig" can show it. Commit assets/ when you're happy; delete .art-originals afterwards.

Only this computer can connect (127.0.0.1), and saving needs the token written into the editor page
when it's served, so other pages in your browser can't write files.
"""
import argparse, http.server, json, os, pathlib, re, shutil, sys, uuid, webbrowser

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / 'assets'
ORIG = ROOT / '.art-originals'
TOKEN = uuid.uuid4().hex
SAFE = re.compile(r'^[A-Za-z0-9_./ -]+\.(png|webp|json)$')


def under(base, rel):
    """base/rel, or None if rel isn't a plain picture path inside base."""
    if not SAFE.match(rel) or '..' in rel.split('/'):
        return None
    p = (base / rel).resolve()
    return p if str(p).startswith(str(base.resolve()) + os.sep) else None


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def log_message(self, fmt, *args):
        if not self.path.startswith(('/assets/', '/audio/', '/comics/')):
            sys.stderr.write('  ' + fmt % args + '\n')

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')   # saved pictures show on the next load
        super().end_headers()

    def send(self, code, body=b'', ctype=None):
        self.send_response(code)
        if ctype:
            self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path, _, query = self.path.partition('?')
        if path == '/editor.html':
            html = (ROOT / 'editor.html').read_text(encoding='utf-8').replace('__EDIT_TOKEN__', TOKEN)
            return self.send(200, html.encode(), 'text/html; charset=utf-8')
        if path == '/edits.json':   # the pictures changed since the server first saw them
            edits = sorted(p.relative_to(ORIG).as_posix() for p in ORIG.rglob('*') if p.is_file()) if ORIG.is_dir() else []
            return self.send(200, json.dumps(edits).encode(), 'application/json')
        if path.startswith('/assets/') and 'orig' in query.split('&'):
            o = under(ORIG, path[len('/assets/'):])
            if o and o.is_file():
                ctype = {'.png': 'image/png', '.webp': 'image/webp'}.get(o.suffix, 'application/json')
                return self.send(200, o.read_bytes(), ctype)
        return super().do_GET()

    def _target(self):
        rel = self.path[len('/edit/'):] if self.path.startswith('/edit/') else ''
        if self.headers.get('X-Edit-Token') != TOKEN:
            return None, None
        return rel, under(ASSETS, rel)

    def do_PUT(self):
        rel, dest = self._target()
        if not dest:
            return self.send(403)
        keep = ORIG / rel
        if dest.exists() and not keep.exists():
            keep.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(dest, keep)
        elif not dest.exists() and not keep.exists():
            keep.parent.mkdir(parents=True, exist_ok=True)
            keep.write_bytes(b'')   # an empty original: Revert removes the new file
        data = self.rfile.read(int(self.headers.get('Content-Length', 0)))
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.with_name(dest.name + '.part')
        tmp.write_bytes(data)
        os.replace(tmp, dest)
        print(f'  saved assets/{rel}')
        self.send(204)

    def do_DELETE(self):
        rel, dest = self._target()
        if not dest:
            return self.send(403)
        keep = ORIG / rel
        if keep.is_file():
            if keep.stat().st_size:
                shutil.copy2(keep, dest)
            elif dest.exists():
                dest.unlink()
            keep.unlink()
            print(f'  reverted assets/{rel}')
        self.send(204)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--port', type=int, default=8765)
    ap.add_argument('--editor', action='store_true', help='open the editor on its own page')
    ap.add_argument('--no-open', action='store_true', help="don't open a browser")
    a = ap.parse_args()
    for port in range(a.port, a.port + 10):
        try:
            srv = http.server.ThreadingHTTPServer(('127.0.0.1', port), Handler)
            break
        except OSError:
            continue
    else:
        sys.exit(f'No free port from {a.port} to {a.port + 9}')
    url = f'http://127.0.0.1:{port}/' + ('editor.html' if a.editor else '')
    print(f'Lanternfall with the art editor: {url}\n(the editor saves into {ASSETS}; Ctrl+C stops the server)')
    if not a.no_open:
        webbrowser.open(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
