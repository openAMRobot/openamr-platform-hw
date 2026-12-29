"""Folders, fonts, edition texts and the graphviz call of all scripts of the two electrical documents. MIT.

One folder holds everything the scripts read and write:
  OAMR_ELEC_BASE=<folder>
    rend/A1.pkl      tessellated model: list of (name, vertices, faces) per body        (model_to_pkl.py)
    wl/              wire list, route list, label list, papers of 12_Electrical_drafts, solder audit   (inputs.py)
    ev/              cells of the Harness sheet of the electrical BOM: type, status, cut length  (bom_cells.py)
    fonts/           DejaVu fonts                                                        (inputs.py)
    el/  hr/         working folders of the electronics book and of the harness proposal
"""
import os, re, sys, subprocess, time
BASE = os.environ.get('OAMR_ELEC_BASE', '').replace('\\', '/').rstrip('/')
if not BASE:
    sys.exit('set OAMR_ELEC_BASE to the working folder first (see README.md)')
REND, WLD, EV, EL, HR, FONTS = (f'{BASE}/{d}' for d in ('rend', 'wl', 'ev', 'el', 'hr', 'fonts'))
for _d in (REND, WLD, EV, EL, EL + '/img', HR, HR + '/ss', FONTS):
    os.makedirs(_d, exist_ok=True)
SRC = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')

# ---- edition: the only place where issue, date and status are typed
ISSUE = 'rev 4.6 issue 7'
CONF = 'A1'
DATE = '28 December 2026'
STATUS = f'{ISSUE}, PRELIMINARY. Working document, not for building or wiring.'
COVER = f'{ISSUE}, configuration {CONF}, PRELIMINARY, working document for the final round, not for building or wiring; nothing was built, wired, powered or measured.'
FACTS = ('<b>State of this issue.</b> No cable is released for cutting. RS485 is not used: the BMS is on its CAN port. The printed carrier CBC-01 rev A of the four CAN boards is PRELIMINARY and is not printed '
         'before the delivered CAN board is measured (OP-502). The adapter plate MEC-004 is released; its joint to the lift is PRELIMINARY (OP-496, with the questions OP-503 to OP-508 to the maker of the lift). '
         f'The Thor option kit is not part of configuration {CONF} and is on HOLD for four reasons: the right arm touches RIO-01 (OP-497); its antenna lead has no route and no lead that fits (OP-477); '
         'its cables do not fit the shared trunk, lane and riser (OP-483); the drawing of ABB-01 was not checked by a second person.')
AUTHOR = 'Botshare Ltd'
TAG = 'rev4.6_issue7_A1'
K2LINE = 'C69, C78, C92, C94 at -K2: do not wire from this picture. The electrical lead designates which auxiliary block of -K2 each one lands on.'

SANS, SANSB = FONTS + '/DejaVuSans.ttf', FONTS + '/DejaVuSans-Bold.ttf'
COND, CONDB = FONTS + '/DejaVuSansCondensed.ttf', FONTS + '/DejaVuSansCondensed-Bold.ttf'

def pic(p):
    """the picture, or with OAMR_DRAFT=1 a grey field in its place (test of the texts and tables before the pictures exist)"""
    if os.path.exists(p) or not os.environ.get('OAMR_DRAFT'): return p
    q = f'{BASE}/draft.png'
    if not os.path.exists(q):
        from PIL import Image
        Image.new('RGB', (240, 160), (225, 228, 232)).save(q)
    return q

_T0 = time.time()
def tick(*a):
    """progress line with the seconds since the start of the script"""
    print(*a, f'{time.time() - _T0:.1f} s', flush=True)

def fit(s, n):
    """text of at most n characters; a cut lies between words and is marked with ' ...'"""
    s = re.sub(r'\s+', ' ', s).strip(); cut = len(s) > n
    if cut:
        s = s[:n - 3].rsplit(' ', 1)[0]
        s = re.sub(r'(?: (?:the|of|and|in|on|to|with|a|at|for|by|from|or|its|=|no|not|is|are|be))+$', '', s)
    if s.count('(') > s.count(')'): s = s[:s.rindex('(')]
    s = s.rstrip(' ,;:.'); return s + ' ...' if cut else s

def ends(s):
    """'wire 1: A; wire 2: A; wire 3: B' as 'wires 1, 2: A; wire 3: B' (neighbours only, the order of the list stays)"""
    p = [re.fullmatch(r'wire (\d+): (.+)', x.strip()) for x in s.split(';')]; g = []
    if len(p) < 2 or not all(p): return s
    for m in p:
        if g and g[-1][0] == m[2]: g[-1][1].append(m[1])
        else: g.append((m[2], [m[1]]))
    return '; '.join(f"wire{'s' if len(n) > 1 else ''} {', '.join(n)}: {t}" for t, n in g)

def dot(src, png, dpi):
    """dot -Tpng -Gdpi=<dpi> SRC -o PNG, by the wasm build of graphviz (dot.mjs) and pymupdf (dotpng.py)."""
    import dotpng
    dotpng.run(src, png, dpi)
