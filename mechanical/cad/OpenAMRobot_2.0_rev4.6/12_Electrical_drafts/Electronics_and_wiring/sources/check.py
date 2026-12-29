"""Checks of the finished edition. MIT.   check.py OUTDIR
1. tables against the body index and the wire list, 2. old terms, 4. money words, dashes and local paths in the PDFs, tables, DOT files and picture texts.
(3. the look at the pictures is done by the AI role that makes the edition, not by this script and not by a person.)"""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.join(os.path.dirname(os.path.abspath(__file__)),'electronics_book')]; import env
import csv,re,glob,json,pickle,collections
import pymupdf
out=sys.argv[1]; bad=0
def say(ok,t):
    global bad; bad+=(not ok); print(('PASS ' if ok else 'FAIL ')+t)
# ---- texts
T=[]
for p in sorted(glob.glob(out+'/*.pdf')):
    d=pymupdf.open(p)
    for i,pg in enumerate(d): T.append((f'{os.path.basename(p)} p{i+1}',pg.get_text()))
    m=d.metadata; say(m['author']==env.AUTHOR and env.ISSUE in m['title'],f'{os.path.basename(p)}: {len(d)} pages, {os.path.getsize(p)/2**20:.1f} MiB, title "{m["title"]}", author "{m["author"]}"')
    say(all(env.STATUS in re.sub(r'\s+',' ',pg.get_text()) for pg in d),f'{os.path.basename(p)}: status line on every page')
    say(env.COVER in re.sub(r'\s+',' ',d[0].get_text()) and re.sub('<.*?>','',env.FACTS) in re.sub(r'\s+',' ',d[0].get_text()),f'{os.path.basename(p)}: page 1 carries the full status sentence and the state of this issue')
for p in sorted(glob.glob(out+'/tables/*.csv')): T.append((os.path.basename(p),open(p,encoding='utf-8').read()))
for p in sorted(glob.glob(env.EL+'/*.dot')+glob.glob(env.HR+'/*.dot')+glob.glob(env.EL+'/img/*.txt')+glob.glob(env.HR+'/*.txt')): T.append((os.path.basename(p),open(p,encoding='utf-8').read()))
print(len(T),'texts')
def look(name,pat,allow=None,flags=0,show=6):
    H=[]
    for n,t in T:
        t=re.sub(r'\s+',' ',t)
        for m in re.finditer(pat,t,flags):
            c=t[max(0,m.start()-60):m.end()+60]
            if not(allow and re.search(allow,c)): H.append((n,c))
    say(not H,f'{name}: {len(H)} hits')
    for n,c in H[:show]: print('      ',n,'|',c)
for l in open(os.environ['OAMR_CHECKS'],encoding='utf-8').read().split('\n'):   # tab separated: name, pattern, text around a hit that is allowed; the word lists are not part of the public scripts
    if l.strip(): a,b,c=(l+'\t\t').split('\t')[:3]; look(a,b,c or None)
# ---- tables against the sources
WL=list(csv.DictReader(open(env.WLD+'/A1.csv',encoding='utf-8-sig'))); ids={r['ID'] for r in WL}
C=list(csv.DictReader(open(f'{out}/tables/Electronics_connectors_{env.TAG}.csv',encoding='utf-8'))); D=list(csv.DictReader(open(f'{out}/tables/Electronics_devices_{env.TAG}.csv',encoding='utf-8')))
got={r['cable'].split()[0] for r in C if r['source'].startswith('wire list')}
say(got==ids,f'connector table: {len(C)} rows, {len(got)} cable IDs from the wire list, wire list {len(WL)} rows and {len(ids)} IDs; missing {sorted(ids-got)}, extra {sorted(got-ids)}')
# every link of the wire list (links.py) with both ends: the device and its own connector and pins stand together in one row of the table; no word of a split cell is lost
from links import links,names_two,cl
nrm=lambda s:re.sub(r'[^a-z0-9]+','',(s or '').lower()); bag={}; mis=[]; lost=[]; two={w['ID'] for w in WL for k in ('From device','To device') if names_two(cl(w[k]))}
for r in C: bag.setdefault(r['cable'].split()[0],[]).append((nrm(r['own connector or terminal']+r['pin']),nrm(' '.join(r.values()))))
for w in WL:
    LS=links(w)
    for l in LS:
        for s in ('a','b'):
            d,c,q=l[s]
            if nrm(c+q) and not any(nrm(c)[:60] in t and nrm(q)[:60] in t for _,t in bag.get(w['ID'],[])): mis.append((w['ID'],w['Section'],d,c,q))
    if LS[0]['full']:
        tok=lambda s:set(re.findall(r'[A-Za-z0-9+-]+',s))-{'from','device','and','then','row'}
        have=tok(' '.join(' '.join(l[s]) for l in LS for s in ('a','b'))); lost+=[(w['ID'],k,sorted(tok(cl(w[k]))-have)) for k in ('From device','From connector','From pin','To device','To connector','To pin') if tok(cl(w[k]))-have]
say(not mis,f'connector and pin cells of all {len(WL)} wire list rows, both ends, stand in the connector table; missing {mis}')
say(not lost,f'{len(two)} cables with an end that names two devices ({" ".join(sorted(two))}): every word of their end cells is printed; lost {lost}')
own=lambda ref,i:[r['own connector or terminal']+' '+r['pin'] for r in C if r['ref']==ref and r['cable'].split()[0]==i]
say(own('E507','C68')==['13, 23 '] and not any('13, 23' in x for x in own('E402','C68')) and own('E401','C70')==['wire 1: J3 J3+','wire 2: J3 BGND'] and own('E505','C70')==['wire 1: NO auxiliary x4'] and [own('E505',f'C{i}') for i in (65,66,67)]==[['terminal 2 '],['terminal 4 '],['terminal 6 ']] and [own('E506',f'C{i}') for i in (65,66,67)]==[['terminal 1 '],['terminal 3 '],['terminal 5 ']],'contacts of C68 at -T1 and -K10, of C70 at -K1 and -U1, of C65 to C67 at -K1 and -K2')
hp=[(n,re.sub(r'\s+',' ',t)) for n,t in T if n.startswith('Harness_design')]
no=[n for n,t in hp if re.search(r'\bC(69|78|92|94)\b',t) and '-K2' in t and 'do not wire from this picture' not in t]
nb=[n for n,t in T if n.startswith('Electronics_layout') and re.search(r'\bC(69|78|92|94)\b',t) and '-K2' in t and not re.search(r'(?i)do\s+not\s+wire\s+(?:C69,\s+C78,\s+C92,\s+C94\s+)?from\s+this\s+(?:picture|table|page)',t)]
say(not nb,f'layout book: pages that name C69, C78, C92 or C94 with -K2 without "do not wire from this ...": {nb}')
n5=sum(re.sub(r'\s+',' ',t).count(env.K2LINE) for n,t in T if n.startswith('Electronics_layout')); say(n5==4,f'layout book: the sentence stands under {n5} of the 4 views of zone Z5')
say(not no,f'harness proposal: "do not wire from this picture" on {sum("do not wire from this picture" in t for _,t in hp)} pages; pages that name C69, C78, C92 or C94 with -K2 without it: {no}')
# second look of 29 December 2026: words for work on the robot, the two studs of -QS1, rows of unnamed terminals
COND='only in the dead state that the electrical lead has named in writing (OP-98)'; LIVE=COND+'. Treat these cables as live also with key switch -QS1 open and fuse F0 out: C00, C01, C02, C04a, C04b, C11, C13, C99 and the balance harness in U29 (its cell side stays live after any disconnect of the main path).'
BATT='The battery stays disconnected until the bench checks are signed by two people; its first connection is HOLD POINT 6-B of OAMR2-DOC-030.'
q=[int(n.split(' p')[-1]) for n,t in hp for _ in range(t.count(LIVE))]; o=[n for n,t in T if re.search(r'C00, C01, C04a|do not make these cables',re.sub(r'\s+',' ',t))]
say(q==[5,68,68] and not o,f'harness proposal: list of the cables that are treated as live, with C02, on pages {q}; texts with the list without C02: {o}')
p68=next(t for n,t in hp if n.endswith(' p68')); part=lambda a:re.split(r'\b[1-7]\. (?=[A-Z])|\bStep [1-7]:|What the safety chain',p68[p68.index(a)+len(a):])[0]
no=[a for a in ('3. Robot, base','4. Robot, base','5. Robot, lift','6. Checks before power','Step 5:','Step 6:','Step 7:') if COND not in part(a)]+[a+' battery' for a in ('3. Robot, base','Step 5:') if BATT not in part(a)]
say(not no,f'harness proposal p68: every step on the robot carries the words of OP-98, step 3 and Step 5 keep the battery disconnected until HOLD POINT 6-B; missing {no}')
no=[n for n,t in hp if re.search(r'(?i)measured? on (?:the )?robot|fit on robot|on the robot|with power off',t) and COND not in t]
say(not no,f'harness proposal: pages that tell to fit, remove, measure or check on the robot without the words of OP-98: {no}')
say(own('E602','C02')==['stud on the -F0 side single conductor'] and own('E602','C03')==['stud on the load side single conductor'] and all(any(s in t for _,t in hp) for s in ('stud on the -F0 side','stud on the load side')),f"-QS1: C02 on \"{own('E602','C02')[0]}\", C03 on \"{own('E602','C03')[0]}\", in the table, the pictures and the harness proposal")
import html
sh=[]
for p in glob.glob(env.EL+'/W_*.dot'):
    t=open(p,encoding='utf-8').read(); name={(n,k):re.sub(r'\s+',' ',html.unescape(re.sub('<.*?>',' ',v))).strip() for n,b in re.findall(r'^"([^"]+)" \[label=<(.*?)>\];$',t,re.M|re.S) for k,v in re.findall(r'<TD PORT="(p\d+)"[^>]*>(.*?)</TD>',b)}; use=collections.defaultdict(set)
    for a,pa,b,pb,l in re.findall(r'^"([^"]+)":(p\d+):e -> "([^"]+)":(p\d+):w \[label="([^"]*)"',t,re.M):
        for k in ((a,pa),(b,pb)): use[k].add(l.split()[0].split('/')[0])
    sh+=[(os.path.basename(p),k[0],name[k],sorted(v)) for k,v in use.items() if k[0][0]=='E' and len(v)>1 and re.match(r'(?:terminal (?:TBC|not drawn)|(?:tap )?stud|line side|main pole)',name[k])]
say(not sh,f'wiring pictures: studs, poles and unnamed terminals with two cables on one row: {sh}')
oth={x for r in C if r['source']=='package papers' for x in re.findall(r'\b[CU]\d{2,3}[a-z]?\b',r['cable'])}
say(oth<=ids,f'cable IDs in the rows of the package papers: {len(oth)}, not in the wire list {sorted(oth-ids)}')
N=json.load(open(env.REND+'/A1_names.json',encoding='utf-8')); DD=pickle.load(open(env.EL+'/data.pkl','rb')); R=DD['R']
say([d['ref'] for d in R]==[r['ref'] for r in D] and len({r['ref'] for r in D})==len(D),f'device table: {len(D)} rows, references unique and equal to the registry')
no=[d['ref'] for d in R if not d['idx']]
say(no==['E217'],f'devices without a body in the model: {no} (E217 J-PWR-L is named as such)')
say(not DD['dup'] and not DD['left'],f'{sum(len(d["idx"]) for d in R)} of {len(N)} bodies in {len(R)} devices; in two devices {len(DD["dup"])}, electronic bodies in no device {dict(DD["left"])}')
# third look of 29 December 2026: the rule of the device cards, its label on every card, the sentence on the CAN page
bk=[(n,re.sub(r'\s+',' ',t)) for n,t in T if n.startswith('Electronics_layout')]; LAB='Check on the robot (rule on the first page of the device cards):'
CARD='Order: zone, then reference. Rule for every line "Check on the robot": work on screws, terminals, plugs and covers is done '+LIVE+' A check that needs supply is done only by the steps of OAMR2-DOC-030, after the hold points before them are met.'
p=[n.split()[-1] for n,t in bk if CARD in t]; q=[n.split()[-1] for n,t in bk if LAB in t]
say(len(p)==1 and p[0]==q[0],f'layout book: rule for the line "Check on the robot" on page {p}; the first page of the device cards is {q[0] if q else None}')
k=sum(t.count(LAB) for _,t in bk); c=sum(1 for d in R if d['lo'] is not None); x=[n for n,t in bk if re.search(r'Check on the robot(?! \(rule on the first page of the device cards\):|")',t)]
say(k==c==84 and not x,f'layout book: {k} of {c} device cards name the rule at the line "Check on the robot"; pages with a card that does not: {x}')
d=pymupdf.open(glob.glob(out+'/Electronics_layout*.pdf')[0]); g=next(pg for i,pg in enumerate(d) if i>1 and 'CAN topology and terminations' in pg.get_text())
y=[b[3] for b in g.get_text('blocks') if re.sub(r'\s+',' ',b[4]).strip()=='The check of the termination per bus is done '+COND+'.']; top=min(g.get_image_bbox(i)[1] for i in g.get_images(full=True))
say(len(y)==1 and y[0]<=top+1 and 'Check per bus, dead state of OP-98' in open(env.EL+'/img/CAN.txt',encoding='utf-8').read() and not any('Check per bus, power off' in t for _,t in T),f'layout book p{g.number+1}: sentence for the check of the termination above the picture, "Check per bus, dead state of OP-98" in the picture')
print('RESULT','FAIL' if bad else 'PASS',bad)
