"""PNG of a graphviz drawing without the cairo and pango plugins of graphviz. MIT.

run(SRC.dot, OUT.png, dpi): node dot.mjs makes the layout (format json: every drawing operation with its place),
pymupdf draws the operations on a PDF page with the DejaVu fonts and makes the picture. Same picture size as
`dot -Tpng -Gdpi=<dpi>` (margin of 4 pt on every side)."""
import json, math, os, subprocess, sys
import numpy as np
import pymupdf
import env

_NODE = os.environ.get('OAMR_NODE', 'node')
PAD = 4.0
_F = {}

def _font(bold):
    if bold not in _F:
        _F[bold] = pymupdf.Font(fontfile=env.SANSB if bold else env.SANS)
    return _F[bold]

def _col(c):
    """'#rrggbb', '#rrggbbaa' or a name -> (rgb tuple or None, opacity)"""
    if c in ('transparent', 'none', ''):
        return None, 0.0
    if c.startswith('#'):
        v = [int(c[i:i + 2], 16) / 255 for i in range(1, len(c), 2)]
        return tuple(v[:3]), (v[3] if len(v) > 3 else 1.0)
    return {'black': (0, 0, 0), 'white': (1, 1, 1), 'lightgrey': (0.827, 0.827, 0.827), 'lightgray': (0.827, 0.827, 0.827)}[c], 1.0

def layout(src):
    out = src[:-4] + '.json'
    p = subprocess.run([_NODE, env.SRC + '/dot.mjs', src, out], capture_output=True, text=True, encoding='utf-8')
    if p.returncode:
        raise RuntimeError(f'dot failed on {src}: {p.stderr[-800:]}')
    J = json.load(open(out, encoding='utf-8')); os.remove(out)
    return J

def _even(q, n=24):
    """a chain of Bezier curves -> its points at equal steps of about 1 pt"""
    P = []; t = np.linspace(0, 1, n + 1)[:, None]; u = 1 - t
    for i in range(0, len(q) - 3, 3):
        a, b, c, d = (np.array(v, float) for v in q[i:i + 4]); P.append(u**3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t**3 * d)
    P = np.vstack(P); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; k = np.linspace(0, s[-1], max(3, int(s[-1]) + 1))
    return np.c_[np.interp(k, s, P[:, 0]), np.interp(k, s, P[:, 1])]

def _gap(P, B):
    """distance of every point to the nearest of the boxes (the text lines of a label)"""
    return np.min([np.hypot(np.maximum(np.maximum(b[0] - P[:, 0], 0), P[:, 0] - b[2]), np.maximum(np.maximum(b[1] - P[:, 1], 0), P[:, 1] - b[3])) for b in B], axis=0)

def _hit(A, B, m):
    return A[0] < B[2] + m and B[0] < A[2] + m and A[1] < B[3] + m and B[1] < A[3] + m

def _hull(B):
    return (min(b[0] for b in B), min(b[1] for b in B), max(b[2] for b in B), max(b[3] for b in B))

def place(J):
    """A cable label belongs to its own line. Graphviz leaves some labels nearer to the line of another cable. Such a label moves
    along its own line to a free place where its own line is the nearest one. -> {number of the edge: (dx, dy)}, layout points, y up."""
    side = J.get('rankdir', 'TB') in ('TB', 'BT'); off = (3.0, 0.0) if side else (0.0, 2.0)   # a label stands a little off its line
    x0, y0, x1, y1 = map(float, J['bb'].split(',')); solid, line, col, text = [], [], [], {}
    for o in J.get('objects', []):
        P = [p for k in ('_draw_', '_ldraw_') for q in o.get(k, []) for p in q.get('points', [])]
        if P: solid.append((min(p[0] for p in P), min(p[1] for p in P), max(p[0] for p in P), max(p[1] for p in P)))
    def rows(ops):
        B = []; size = 10.0
        for o in ops:
            if o['op'] == 'F': size = o['size']
            elif o['op'] == 'T' and o['text'].strip():
                w = min(_font(False).text_length(o['text'].rstrip(), size), o['width'] or 1e9); x = o['pt'][0] - {'c': o['width'] / 2, 'r': o['width'], 'l': 0}[o['align']]
                B.append((x, o['pt'][1] - 0.12 * size, x + w, o['pt'][1] + 0.76 * size))
        return B
    if rows(J.get('_ldraw_', [])): solid.append(_hull(rows(J['_ldraw_'])))
    for i, e in enumerate(J.get('edges', [])):
        P = [_even(o['points']) for o in e.get('_draw_', []) if o['op'] in 'bB']; line.append(np.vstack(P) if P else np.full((1, 2), 1e6))
        col.append(next((o['color'] for o in e.get('_draw_', []) if o['op'] == 'c'), '')); R = rows(e.get('_ldraw_', []))
        if P and R: text[i] = R
    if not text: return {}
    every = np.vstack(line); first = np.r_[0, np.cumsum([len(p) for p in line])[:-1]]; own = np.repeat(np.arange(len(line)), [len(p) for p in line])
    want = {i: np.array([0.0 if j == i else (3.0 if c == col[i] else 1.0) for j, c in enumerate(col)]) for i in text}   # by how much a foreign line must be farther
    def at(i, d): return [(b[0] + d[0], b[1] + d[1], b[2] + d[0], b[3] + d[1]) for b in text[i]]
    def state(i, d):
        """own distance, how much too near a foreign line is, length of foreign lines under the letters, length of the own line that touches them"""
        g = _gap(every, at(i, d)); m = np.minimum.reduceat(g, first); o = float(m[i]); n = o + want[i] - m; n[i] = 0
        return o, float(n.max()), int(((g < 0.3) & (own != i)).sum()), int(((g < 1.8) & (own == i)).sum())
    pos = {i: off for i in text}; hull = {i: _hull(at(i, off)) for i in text}
    def score(i, d):
        B = _hull(at(i, d))
        c = 500 * sum(_hit(B, S, 3.0) for S in solid) + 500 * sum(_hit(B, hull[j], 2.0) for j in hull if j != i) + (500 if B[0] < x0 or B[1] < y0 or B[2] > x1 or B[3] > y1 else 0)
        if c: return c
        o, near, under, through = state(i, d)
        return 5 * max(near, 0) + 4 * under + 4 * through + 0.5 * o + 1.5 * max(0.0, o - 3.0) + 0.02 * math.hypot(d[0] - off[0], d[1] - off[1])
    def wrong(i):
        o, near, under, through = state(i, pos[i]); return near > (2.0 if o > 3.5 else 3.0) or under > 1 or o > 16
    def tries(i):
        P = line[i]; H = _hull(text[i]); w, h = H[2] - H[0], H[3] - H[1]; n = len(P)
        for k in range(int(0.05 * n), int(0.95 * n), max(1, n // 50)):
            x, y = P[k]
            for f in (-0.5, -0.2, 0.2, 0.5):   # over, under, right and left of this point of its line
                c = x + f * w; q = P[np.abs(P[:, 0] - c) < w / 2 + 1][:, 1]
                if len(q):
                    for g in (2, -2, -6): yield (c - w / 2 - H[0], q.max() + g - H[1]), 0.0; yield (c - w / 2 - H[0], q.min() - g - h - H[1]), 1.5
                c = y + f * h; q = P[np.abs(P[:, 1] - c) < h / 2 + 1][:, 0]
                if len(q): yield (q.max() + 3 - H[0], c - h / 2 - H[1]), (0.0 if side else 1.0); yield (q.min() - 3 - w - H[0], c - h / 2 - H[1]), 1.5
    for _ in range(4):
        moved = 0
        for i in sorted((i for i in text if wrong(i)), key=lambda i: (-score(i, pos[i]), i)):
            c, k, d = min(((score(i, d) + a, k, d) for k, (d, a) in enumerate(tries(i))), default=(1e9, 0, None))
            if c < score(i, pos[i]) - 1: pos[i] = d; hull[i] = _hull(at(i, d)); moved += 1
        if not moved: break
    return {i: (float(d[0]), float(d[1])) for i, d in pos.items()}

def page_of(J):
    x0, y0, x1, y1 = map(float, J['bb'].split(','))
    off = J['_place'] = place(J)
    W, H = x1 - x0 + 2 * PAD + (3.0 if J.get('rankdir', 'TB') in ('TB', 'BT') else 0.0), y1 - y0 + 2 * PAD
    doc = pymupdf.open(); pg = doc.new_page(width=W, height=H)
    X = lambda p: pymupdf.Point(p[0] - x0 + PAD, H - (p[1] - y0 + PAD))
    sh = pg.new_shape(); texts = []; ground = []
    def ops(L, edge=None):
        pen, po, fill, fo, lw, dash, size, bold = (0, 0, 0), 1.0, None, 1.0, 1.0, None, 10.0, False
        for o in L or []:
            k = o['op']
            if k == 'c': pen, po = _col(o['color'])
            elif k == 'C': fill, fo = _col(o['color'])
            elif k == 'S':
                s = o['style']
                if s.startswith('setlinewidth'): lw = float(s[13:-1])
                elif s == 'bold': lw = 2.0
                elif s == 'dashed': dash = '[6 3] 0'
                elif s == 'dotted': dash = '[1 3] 0'
                elif s == 'solid': dash = None
            elif k == 'F': size = o['size']
            elif k == 't': bold = bool(o['fontchar'] & 1)
            elif k in 'pP':
                pts = [X(p) for p in o['points']]; sh.draw_polyline(pts + pts[:1])
                sh.finish(color=pen, fill=fill if k == 'P' else None, width=lw, dashes=dash, closePath=True, fill_opacity=fo, stroke_opacity=po or 1.0)
            elif k == 'L':
                sh.draw_polyline([X(p) for p in o['points']]); sh.finish(color=pen, width=lw, dashes=dash, closePath=False, stroke_opacity=po or 1.0)
            elif k in 'bB':
                q = [X(p) for p in o['points']]
                for i in range(0, len(q) - 3, 3): sh.draw_bezier(q[i], q[i + 1], q[i + 2], q[i + 3])
                sh.finish(color=pen, fill=fill if k == 'B' else None, width=lw, dashes=dash, closePath=False, fill_opacity=fo, stroke_opacity=po or 1.0)
            elif k in 'eE':
                cx, cy, rx, ry = o['rect']; c = X((cx, cy)); sh.draw_oval(pymupdf.Rect(c.x - rx, c.y - ry, c.x + rx, c.y + ry))
                sh.finish(color=pen, fill=fill if k == 'E' else None, width=lw, dashes=dash, fill_opacity=fo)
            elif k == 'T':
                f = _font(bold); w = f.text_length(o['text'], size); s = size
                if o['width'] and w > o['width'] * 1.02: s = size * o['width'] / w; w = o['width']   # never wider than the layout allows
                p = X(o['pt']); p = pymupdf.Point(p.x + edge[0], p.y - edge[1]) if edge else p; x = p.x - (w / 2 if o['align'] == 'c' else (w if o['align'] == 'r' else 0))
                texts.append((x, p.y, o['text'], s, bold, pen or (0, 0, 0)))
                if edge: ground.append(pymupdf.Rect(x - 0.5, p.y - 0.76 * s, x + f.text_length(o['text'].rstrip(), s) + 0.5, p.y + 0.03 * s))
    ops(J.get('_draw_'))
    for o in J.get('objects', []): ops(o.get('_draw_')); ops(o.get('_ldraw_'))
    for i, e in enumerate(J.get('edges', [])):
        for k in ('_draw_', '_hdraw_', '_tdraw_', '_ldraw_', '_hldraw_', '_tldraw_'): ops(e.get(k), off.get(i, (0.0, 0.0)))
    ops(J.get('_ldraw_'))
    for r in ground:   # white ground behind the letters of a cable label: a line that crosses the label does not strike it through
        sh.draw_rect(r); sh.finish(color=None, fill=(1, 1, 1), width=0, fill_opacity=0.88)
    sh.commit()
    byc = {}
    for x, y, t, s, b, c in texts: byc.setdefault(c, []).append((x, y, t, s, b))
    for c, L in byc.items():
        tw = pymupdf.TextWriter(pg.rect)
        for x, y, t, s, b in L: tw.append((x, y), t, font=_font(b), fontsize=s)
        tw.write_text(pg, color=c)
    return doc, pg, texts

def run(src, png, dpi):
    J = layout(src); doc, pg, texts = page_of(J); off = J['_place']
    pix = pg.get_pixmap(dpi=dpi, alpha=False); pix.save(png)
    open(png[:-4] + '.txt', 'w', encoding='utf-8').write('\n'.join(t[2] for t in texts))   # the words of the picture, for the text checks
    s = dpi / 72; H = pg.rect.height; x0, y0 = map(float, J['bb'].split(',')[:2]); L = []   # the lines in pixels with the first word of their labels, for a picture that is cut into pages
    for i, e in enumerate(J.get('edges', [])):
        P = [_even(o['points']) for o in e.get('_draw_', []) if o['op'] in 'bB']; T = [(o['pt'][0] + off.get(i, (0, 0))[0], o['text']) for o in e.get('_ldraw_', []) if o['op'] == 'T' and o['text'].strip()]
        if P and T: P = np.vstack(P)[::4]; L.append([T[0][1].split()[0], next((o['color'] for o in e['_draw_'] if o['op'] == 'c'), '#000000'), round((T[0][0] - x0 + PAD) * s), [[round((x - x0 + PAD) * s), round((H - (y - y0 + PAD)) * s)] for x, y in P.tolist()]])
    json.dump(L, open(png[:-4] + '.lines.json', 'w'))
    doc.close(); return pix.width, pix.height

if __name__ == '__main__':
    print(run(sys.argv[1], sys.argv[2], int(sys.argv[3])))
