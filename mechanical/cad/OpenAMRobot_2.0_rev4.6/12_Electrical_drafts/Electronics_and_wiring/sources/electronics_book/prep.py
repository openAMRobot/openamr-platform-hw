"""Bodies and cable ends of every device: reads the model and the wire list, writes el/data.pkl. MIT."""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]; import env
import pickle,re,csv,json,collections,numpy as np
from reg import *
from links import links
B=[(r[0],np.array([r[1:4],r[4:7]]),None) for r in json.load(open(env.REND+'/A1_names.json',encoding='utf-8'))]   # name and box per body, same order as A1.pkl
WL=list(csv.DictReader(open(env.WLD+'/A1.csv',encoding='utf-8-sig')))
def cl(s): return re.sub(r'\s+',' ',(s or '').replace('\n',' ')).strip()
# bodies per device
used={}
for d in R:
    d['idx']=[]
    for i,(n,V,F) in enumerate(B):
        if n.startswith(('Cable','Harness')): continue
        if re.search(d['body'],n):
            c=(V.min(0)+V.max(0))/2
            if d['pos'] and not d['pos'](c): continue
            d['idx'].append(i); used.setdefault(i,[]).append(d['ref'])
    if d['idx']:
        V=np.concatenate([B[i][1] for i in d['idx']]); d['lo']=V.min(0); d['hi']=V.max(0)
    else: d['lo']=d['hi']=None
# endpoints
def short(s,n=90):
    s=cl(s); s=s.replace('to confirm by the electrical lead','TBC (electrical lead)').replace('to confirm on the delivered unit','TBC (delivered unit)')
    return s if len(s)<=n else env.fit(s,n)
LK=[(r,l) for r in WL for l in links(r)]   # one link per pair of devices (links.py)
FUNCT={'U29'}   # rows printed with their function before the type, so that they are not taken for another cable
for d in R:
    d['ends']=[]
    for r,l in LK:
        for own,oth in (('a','b'),('b','a')):
            fd,fc,fp=l[oth]
            for dev,con,pin in [l[own]]+([(l['also'],*l['a'][1:])] if own=='a' and l['also'] else []):
                if any(re.search(dr,dev) and (cr is None or re.search(cr,con)) for dr,cr in d['wl']):
                    sec=cl(r['Section']); cid=r['ID']+(f" ({sec})" if sec and sec!='1 of 1' else ''); typ=cl(r['Gauge or type'])
                    if r['ID'] in FUNCT: typ=f"{cl(r['Function'])}; type: {typ}"
                    d['ends'].append(dict(cid=cid,id=r['ID'],con=short(con,400),pin=short(pin,400),far=short(fd,400),fcon=short(fc,400),typ=short(typ,200),cls=cl(r['Class']),st=short(r['Status'],400),func=short(r['Function'],70),farfull=fd,fconfull=fc,term=short(r['Terminals / ferrules'],600),raw=dict(con=con,pin=pin,typ=typ,term=cl(r['Terminals / ferrules']),far=fd,fcon=fc,fpin=fp,st=cl(r['Status'])),full=l['full'],safe='yes' if cl(r['Safety circuit mark']) else ''))
                    break
    seen=set(); u=[]
    for e in d['ends']:
        k=(e['cid'],e['far'])+((e['con'],e['pin']) if e['full'] else ())
        if k not in seen: seen.add(k); u.append(e)
    d['ends']=u
# QA: bodies of electronics not in any device
ELEC=r'^(?!.*(Axle|bracket|End clamp|CBC-01|OpenArm)).*(?:Breaker|busbar|DDR-15G|Component plug|Disconnect terminal|reComputer|^J-|NUCLEO|IMU|CAN board|RSD-60G|WAGO|SH shield|LiDAR USB|RPLIDAR|Orbbec|Emergency stop|RESET push|MaxBotix|TF-Luna|LED RGB|ZLAC|SD-50B|Distribution block|Hub motor|ZLLG|LiFePO4|Daly|F0 Class|stud bar|^K[12] ABB|PNOZ|Finder|Fuse|Terminal block TB|Regen|R-PWR|precharge|Anderson SB50|Battery switch|DFR0131|IFX007T|PTFIX|Switch module|USB hub|Getac)'
left=collections.Counter()
for i,(n,V,F) in enumerate(B):
    if n.startswith(('Cable','Harness')) or re.match(r'(Screw|Nut|Washer|Heat-set|Rivet|Hex standoff|Round spacer|Spring)',n): continue
    if re.search(ELEC,re.split(r' [\[(]',n)[0]) and i not in used: left[re.sub(r':\d+$','',n)[:90]]+=1
dup={i:v for i,v in used.items() if len(v)>1}
# cable IDs not landing on any device
allids={r['ID'] for r in WL}; landed={e['id'] for d in R for e in d['ends']}
nol=sorted(allids-landed,key=lambda s:(int(re.sub(r'\D','',s)),s))
for d in R: d['pos']=None
pickle.dump(dict(R=R,left=left,dup=dup,nol=nol),open(env.EL+'/data.pkl','wb'))
for d in R: print(d['ref'],d['tag'],len(d['idx']),'bodies',len(d['ends']),'ends',[e['cid'] for e in d['ends']][:14])
print('LEFT',dict(left)); print('DUP',{B[i][0][:50]:v for i,v in list(dup.items())[:10]}); print('NOT LANDED',nol)
