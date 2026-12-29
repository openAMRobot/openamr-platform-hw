"""Wiring diagram of every zone, terminal by terminal, from the wire list. MIT."""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]; import env
import re,collections,html,zlib,textwrap
import diag
from links import links
from reg import ZONES,SUBC
R=diag.R; BY=diag.BYREF
def tidy(s,n=40):
    s=re.sub(r'to confirm by the electrical lead|to confirm on the delivered unit','TBC',s or '')
    s=re.sub(r'\((?:BOM|row|schematic)[^)]*\)','',s); s=re.sub(r'\s+',' ',s).strip(' ;,')
    return env.fit(s,n) or 'TBC'
def term(t,side):
    t=t or ''; m=re.search(side+r' end: ([^;]*)',t)
    x=(m.group(1) if m else t).lower()
    for k,v in ((r'as supplied','supplied plug'),(r'contact of the plug','plug contact'),(r'contact of the in-line','in-line contact'),(r'5915','SB50 contact'),(r'\blug\b','lug'),(r'ferrule','ferrule'),(r'screw terminal','screw terminal'),(r'moulded|^plug$','moulded plug'),(r'no cut','no cut')):
        if re.search(k,x): return v
    return 'TBC'
WLT={r['ID']+'|'+diag.cl(r['Section']):diag.cl(r['Terminals / ferrules']) for r in diag.WL}
def esc(s): return html.escape(s,quote=True)
def cell(s,n=46):
    """text of a table cell in lines of at most n characters: long terminal texts are wrapped, not cut"""
    q=textwrap.wrap(s,n)
    return esc(s) if len(q)<2 else ''.join(esc(x)+'<BR ALIGN="LEFT"/>' for x in q)
NOTE_K2='C69, C78, C92, C94: do not wire from this picture. The electrical lead designates which auxiliary block of -K2 each one lands on.'
NOTE_LIVE='WARNING: the charge inlet and breaker -Q17 can be live with key switch -QS1 off (C99 taps the battery side of -QS1; OP-449, OP-227).'
def own_rows(ports,E):
    """a terminal that the wire list does not name is never shared by two cables: on a fuse or a switch that would read as a bridge"""
    E=[list(e) for e in E]; cid=lambda e:e[4].split()[0].split('/')[0]
    for n in [n for n in ports if n in BY]:
        new=[]; to={}
        for k,lab in enumerate(ports[n]):
            ids=list(dict.fromkeys(cid(e) for e in E for s in (0,2) if e[s]==n and e[s+1]==f'p{k}')) if re.match(r'terminal (?:TBC|not drawn)',lab) else []
            for i in (ids if len(ids)>1 else [None]): to[k,i]=len(new); new.append(lab+(f', end of {i}' if i else ''))
        for e in E:
            for s in (0,2):
                if e[s]==n: k=int(e[s+1][1:]); e[s+1]=f"p{to.get((k,cid(e)),to.get((k,None)))}"
        ports[n]=new
    return [tuple(e) for e in E]
def build(z,fn,maxw=None,only=None,rank='LR'):
    inz={d['ref'] for d in R if d['zone']==z}
    ports=collections.defaultdict(list)  # node -> [labels]
    def port(node,lab):
        lab=tidy(lab,600)
        if lab in ('TBC TBC','TBC'): lab='terminal TBC'
        if lab not in ports[node]: ports[node].append(lab)
        return f'p{ports[node].index(lab)}'
    E=[]; notes={}
    for r,l in [(r,l) for r in diag.WL for l in links(r)]:   # a cable whose end names two devices is drawn to each of them
        (ad,ac,ap),(bd,bc,bp)=l['a'],l['b']; a=diag.refs_of(ad,ac); b=diag.refs_of(bd,bc)
        A=a[0] if a else None; Bb=b[0] if b else None
        if l['also'] and not (A in inz or Bb in inz):   # the open landing can be on a second part: the drawing of that part shows the cable as well
            q=diag.refs_of(l['also'],ac)
            if q and q[0] in inz: A=q[0]
        if not (A in inz or Bb in inz) or (A and A==Bb): continue
        _c=('power positive' if r['ID']=='C38' else diag.cl(r['Class']))
        if only=='power' and _c not in ('power positive','power negative'): continue
        if only=='control' and _c in ('power positive','power negative'): continue
        if only=='canusb' and _c not in ('CAN','USB'): continue
        if only=='sigsafe' and _c not in ('signal','safety circuit'): continue
        def nd(x,dev):
            if x: return x
            if tidy(dev,44)=='TBC': dev=f"far end of {r['ID']}: TBC"   # an end that no source names is its own box, never shared by two cables
            k='N'+str(zlib.crc32(dev.encode())%10**6); notes[k]=diag.f13(tidy(env.ends(dev),600)); return k
        na=nd(A,ad); nb=nd(Bb,bd)
        def lab2(c,p):   # connector, then pin; a long pin text is marked as such
            if not p or 'single conductor' in p: return c
            if c=='main pole': return c+('; terminal: ' if re.search(r'\b(wire|core)\b',p) else ', terminal ')+p   # the number is the terminal, not the pole
            return c+('; pin: ' if re.search(r'\b(wire|core)\b',p) else ', ' if len(p)>14 and not p.startswith('to confirm') else ' ')+p if c else p
        fl,tl=lab2(ac,ap),lab2(bc,bp)
        pa=port(na,fl); pb=port(nb,tl)
        sec=diag.cl(r['Section']); t=WLT.get(r['ID']+'|'+sec,'')
        cls=('power positive' if r['ID']=='C38' else diag.cl(r['Class'])); typ=diag.cl(r['Function'])+'; type: '+r['Gauge or type'] if r['ID']=='U29' else r['Gauge or type']
        lab=f"{r['ID']}{('/'+sec.split()[0]) if sec and sec!='1 of 1' else ''}  {tidy(typ,90 if typ!=r['Gauge or type'] else 52)}\\n{term(t,'from')} > {term(t,'to')}"
        E.append((na,pa,nb,pb,lab,diag.EC.get(cls,'#555'),'bold' if diag.cl(r['Safety circuit mark']) else 'solid'))
    E=own_rows(ports,E)
    for a,b,t in (diag.INTERNAL if only in (None,'control','sigsafe') else []):
        if a in inz or b in inz:
            E.append((a,port(a,'internal: '+t),b,port(b,'internal: '+t),t,'#78909c','dashed'))
    for d in (R if only is None else []):
        if d['zone']==z and d['ref'] not in ports:
            for c in d['extra'][:3]: port(d['ref'],c[0])
            if d['ref'] not in ports: ports[d['ref']]=['no cable row']
    ids={e[4].split()[0].split('/')[0] for e in E}
    extra=''.join(t+'\\l' for t,on in ((NOTE_K2,ids&{'C69','C78','C92','C94'}),(NOTE_LIVE,ids&{'C11','C13','C99','C02','C03'})) if on)
    L=[f'digraph W {{ rankdir={rank}; splines=true; nodesep=0.18; ranksep=1.3; label="Zone {z}: {ZONES[z][0]}. {env.STATUS}\\l{extra}"; labelloc=b; labeljust=l; fontname="DejaVu Sans"; fontsize=9; fontcolor="#b71c1c"; node [shape=plaintext,fontname="DejaVu Sans",fontsize=9]; edge [fontname="DejaVu Sans",fontsize=8,arrowhead=none];']
    for n,pl in ports.items():
        if n in BY:
            d=BY[n]; ext=n not in inz; col=SUBC[d['sub']]
            head=f'<B>{esc(d["ref"]+"  "+d["tag"])}</B><BR/>{"<BR/>".join(esc(x) for x in textwrap.wrap(re.sub(r" \(.*","",d["name"]),59))}<BR/><FONT POINT-SIZE="7">{"<BR/>".join(esc(x) for x in textwrap.wrap(env.fit(d["part"],400),64))}</FONT>'+(f'<BR/><FONT POINT-SIZE="7">zone {d["zone"]}</FONT>' if ext else '')
            rows=''.join(f'<TR><TD PORT="p{i}" ALIGN="LEFT" BALIGN="LEFT" BGCOLOR="#ffffff">{cell(p)}</TD></TR>' for i,p in enumerate(pl))
            L.append(f'"{n}" [label=<<TABLE BORDER="{1 if not ext else 0}" CELLBORDER="1" CELLSPACING="0" CELLPADDING="3" COLOR="{col}"><TR><TD BGCOLOR="{col}{"55" if not ext else "18"}">{head}</TD></TR>{rows}</TABLE>>];')
        else:
            rows=''.join(f'<TR><TD PORT="p{i}" ALIGN="LEFT" BALIGN="LEFT">{cell(p)}</TD></TR>' for i,p in enumerate(pl))
            L.append(f'"{n}" [label=<<TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="2" COLOR="#9e9e9e"><TR><TD BGCOLOR="#eeeeee"><I>{cell(notes.get(n,n),44).replace(' ALIGN="LEFT"','').removesuffix('<BR/>')}</I><BR/><FONT POINT-SIZE="7">not a modelled part</FONT></TD></TR>{rows}</TABLE>>];')
    for na,pa,nb,pb,lab,col,st in E:
        lab=lab.replace('"',"'")
        L.append(f'"{na}":{pa}:e -> "{nb}":{pb}:w [label="{lab}",color="{col}",fontcolor="{col}",style={st},penwidth={2.2 if st=="bold" else 1.4}];')
    L.append('}'); open(f'{env.EL}/{fn}.dot','w',encoding='utf-8',newline='\n').write('\n'.join(L))
    env.dot(f'{env.EL}/{fn}.dot',f'{env.EL}/img/{fn}.png',120)
if __name__=='__main__':
    from PIL import Image
    import json; SPLIT={}
    for z in ZONES:
        build(z,f'W_{z}'); sz=Image.open(f'{env.EL}/img/W_{z}.png').size
        if sz[0]>2600:
            parts=[]
            for suf,o in (('P','power'),('S','control')):
                build(z,f'W_{z}_{suf}',only=o); a,b=Image.open(f'{env.EL}/img/W_{z}_{suf}.png').size
                if o=='control' and (a*0.108>396 or b*0.108>237):
                    build(z,f'W_{z}_S1',only='canusb'); build(z,f'W_{z}_S2',only='sigsafe',rank='TB'); parts+=['S1','S2']
                else: parts.append(suf)
            SPLIT[z]=parts
            print(z,'split',Image.open(f'{env.EL}/img/W_{z}_P.png').size,Image.open(f'{env.EL}/img/W_{z}_S.png').size)
        else: print(z,sz)
    json.dump(SPLIT,open(env.EL+'/split.json','w'))
