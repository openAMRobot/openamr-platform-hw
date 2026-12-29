"""Cells of the sheet Harness of the electrical BOM 7.17-K v5.5.2, as the first edition of the harness proposal printed them (chapter 11 table and the H tables). MIT.
The BOM file itself is not read. Only cable, type, status and cut length are taken.
  python bom_cells.py FIRST_EDITION.pdf  -> ev/bom552_harness.csv"""
import sys, os, re, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pymupdf, env
MM = 72 / 25.4
d = pymupdf.open(sys.argv[1]); out = []
CW = [22, 70, 70, 60, 22, 20, 22]
for pg in d:
    t = pg.get_text()
    if 'BOM v5.5.2 type' not in t: continue
    ys = set()
    for g in pg.get_drawings():
        for it in g['items']:
            if it[0] == 'l' and abs(it[1].y - it[2].y) < 0.05 and abs(it[1].x - it[2].x) > 100: ys.add(round(it[1].y, 1))
    ys = sorted(ys)
    xs = sorted({round(it[1].x, 1) for g in pg.get_drawings() for it in g['items'] if it[0] == 'l' and abs(it[1].x - it[2].x) < 0.05})
    cols = xs[:9]
    words = pg.get_text('words')
    for a, b in zip(ys, ys[1:]):
        row = [''] * 8
        for w in sorted((w for w in words if a - 0.5 <= (w[1] + w[3]) / 2 <= b + 0.5), key=lambda w: (round(w[3]), w[0])):
            for k in range(8):
                if cols[k] - 1 <= w[0] < (cols[k + 1] - 1 if k + 1 < len(cols) else 1e9): row[k] += (' ' if row[k] else '') + w[4]; break
        if re.match(r'^[CU]\d', row[0]): out.append((pg.number + 1, row))
with open(env.EV + '/bom552_harness.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['Cable', 'Section', 'Conductors / type', 'Status', 'Cut mm (prelim.)', 'Note of the proposal'])
    for p, r in out:
        cid, _, sec = r[0].partition(' '); w.writerow([cid, sec, r[1], r[2], '' if r[5] == '-' else r[5], r[7]])
print(len(out), 'rows', len({r[0].split()[0] for _, r in out}), 'cables, pages', sorted({p for p, _ in out}))
