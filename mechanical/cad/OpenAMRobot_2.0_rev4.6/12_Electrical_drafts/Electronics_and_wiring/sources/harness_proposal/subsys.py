"""Cable skeleton pictures per subsystem and per harness assembly. MIT.   OAMR_RUN=sub|all|harn (default: everything)   OAMR_ONLY=<number> for one subsystem or H1 to H7 for one harness"""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]; import env
from common import *
from PIL import Image, ImageDraw, ImageFont
from spots import Spots, flat, frame, spread, dot, ink, NOTE
from vtk.util.numpy_support import vtk_to_numpy
F=lambda s:ImageFont.truetype(env.SANS,s)
FB=lambda s:ImageFont.truetype(env.SANSB,s)
DEV=[('battery','#2e7d32',r'LiFePO4 cell|Daly Smart BMS|^BT-[LR] rev|F0 Class T|Battery switch -QS1|Anderson SB50 charge|Cover of the charge inlet'),
 ('distribution','#c62828',r'^Breaker 5SY4|Pin busbar|Distribution block -X1|^K[12] ABB|PNOZ|Fuse terminal|Fuse holder|Relay interface|Terminal block TB|DIN rail|Disconnect terminal|Component plug|End clamp'),
 ('psu','#ef6c00',r'RSD-60G|SD-50B-24|DDR-15G|Getac|Regen resistor'),
 ('compute','#1565c0',r'reComputer'),
 ('controllers','#6a1b9a',r'NUCLEO-H723ZG|NUCLEO-G491RE|^CAN board KAmod|IFX007T|DFRobot|IMU|WAGO 221'),
 ('sensors','#00838f',r'RPLIDAR|LiDAR USB-UART|Orbbec|TF-Luna|MaxBotix'),
 ('motors','#5d4037',r'ZLAC8015D|ZLLG80|ZLTECH|Hub motor'),
 ('upper','#ad1457',r'USB hub StarTech|Emergency stop|RESET push|J-ARM-[LR]|R-PWR-[LR]|Switch module screen'),
 ('connectors','#455a64',r'^J-[A-Z0-9]+ ')]
HIDE=r'^(End clamp|DIN rail)'   # drawn, without a label
NAMES=((r'LiFePO4 cell','Battery cells LiFePO4'),(r'Terminal block TB\d','Terminal blocks TB1 to TB6'),(r'Seeed reComputer','Computer: Jetson Orin on the J401 carrier'),(r'NUCLEO-H723ZG','Base controller NUCLEO-H723ZG'),
 (r'NUCLEO-G491RE','Lift controller NUCLEO-G491RE'),(r'IFX007T','Lift driver shield Infineon IFX007T'),(r'DFRobot DFR0131','Terminal shield DFRobot DFR0131'),(r'F0 Class T','Main fuse -F0 Class T 110 A'),(r'(K[12]) ABB (\S+)',r'Contactor -\1 ABB \2'),
 (r'Distribution block -X1','Distribution block -X1 Weidmueller WPD 100'),(r'Disconnect terminal block','Terminal block Phoenix PT 2,5-TG'),(r'Component plug','Component plug Phoenix P-CO 3036796'),(r'Pin busbar Siemens 5ST3730 over (-Q\d+ \w+ -Q\d+)',r'Pin busbar 5ST3730 over \1'),(r'Relay interface','Relay interface module Finder 38.91'),
 (r'Fuse terminal -F12','Fuse terminal -F12 Phoenix UK 5-HESI'),(r'(J-\S+) (?:fixed half|angled plug)',r'\1 connector'),(r'ZLLG80','Hub motor ZLLG80ASM250-L-B2'),(r'Cover of the charge inlet','Cover of the charge inlet SB50'))
UNIT=r'NUCLEO|RPLIDAR|Orbbec|Hub motor|IFX007T|DFR0131|TB1 to TB6|^J-'   # several bodies are one device (or one row)
FAR={'Motors':r'Getac|Regen','Compute':r'^C40$','Controllers':r'^C4[56]$'}   # coloured, but not part of the frame of the picture
def devname(n):
    """name of a body in the labels, without the notes in brackets"""
    for p,t in NAMES:
        m=re.match(p,n)
        if m: return m.expand(t)
    return re.split(r'\s*[\[(]|:| / |, | with | for the | of the ',n)[0]
def devclass(n):
    if re.match(r'(Screw|Nut|Washer|Heat-set|Hex standoff|Rivet|Round spacer|Standoff|Axle|Star knob|T-slot|XB-|MEC-|TW-|ELP-|ELB-|CBC-|Carrier CAR-)',n): return None   # fasteners and own-made parts
    for k,c,p in DEV:
        if re.search(p,n): return k
    return None
import collections
devs=collections.defaultdict(list)
for n,V,Fc in B:
    if n.startswith(('Cable','Harness')): continue
    k=devclass(n)
    if k: devs[k].append((n,V,Fc))
SUB={'Battery bay and main power':(['battery','distribution'],['C00','C01','C02','C03','C04a','C04b','C11','C61','C77']),
 'Power distribution and safety relay':(['distribution','psu'],['C03','C05','C06','C61','C62','C63','C64','C77','C68','C69','C70','C78','C86','C14','C31','C32','C34','C16','C07','C09']),
 'Compute (Jetson Orin on the J401 carrier) and host link':(['compute','controllers','sensors'],['C14','C14a','C106','C26','C40','C42']),
 'Controllers, CAN and sensors':(['controllers','sensors','connectors'],['C22','C24','C29f','C29r','C38','C41','C42','C45','C46','C37','C106','C18','C20']),
 'Motors, motor driver and brakes':(['motors','psu','distribution'],['C06','C22','C70','C69']),
 'Power supplies (5 V, 24 V brake, 3.3 V, screen)':(['psu','distribution'],['C34','C37','C68','C69','C70','C31','C38']),
 'Lift column, energy chain and upper part':(['upper','controllers','connectors'],['C07','C09','C16','C19','C24','C31','C32','C40','C45','C46','C53'])}
W,H=2400,1600
rw=vtk.vtkRenderWindow(); rw.SetOffScreenRendering(1); rw.SetSize(W,H); rw.SetMultiSamples(0); rw.SetNumberOfLayers(2)
BG=vtk.vtkRenderer(); BG.SetBackground(1,1,1); BG.SetLayer(0); rw.AddRenderer(BG)
ALLDEV=poly([(V,Fc) for k in devs for _,V,Fc in devs[k]])
ALLCAB=poly([(c['V'],c['F']) for c in cables])
hexc=lambda h:tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
def render(title,dkeys,cids,view,fname,cap,note='',ghost=True,devlabels=True):
    r=vtk.vtkRenderer(); r.SetLayer(1); r.SetBackground(1,1,1); r.SetUseDepthPeeling(1); r.SetMaximumNumberOfPeels(8); r.SetViewport(0.19,0.06,0.81,0.93); rw.AddRenderer(r)
    if ghost: r.AddActor(actor(ALLDEV,(0.75,0.75,0.78),0.10,0)); r.AddActor(actor(ALLCAB,(0.7,0.7,0.7),0.12,0))
    pts=[]
    for k in dkeys:
        if not devs[k]: continue
        r.AddActor(actor(poly([(V,Fc) for _,V,Fc in devs[k]]),hexc(dict((a,b) for a,b,_ in DEV)[k]),0.85))
    sel=[c for c in cables if any(i in cids for i in c['ids'])]
    bycol=collections.defaultdict(list)
    for c in sel:
        k=[k for k in pri if k in c['cls']]; k=k[0] if k else 'signal'; bycol[k].append((c['V'],c['F']))
    for k,p in bycol.items(): r.AddActor(actor(poly(p),COL[k]))
    allV=([c['V'] for c in sel] if not dkeys else [c['V'] for c in sel]+[V for k in dkeys for nn,V,_f in devs[k] if not re.search('OpenArm|cell',nn)])
    if dkeys==['upper','controllers','connectors']: allV=[c['V'] for c in sel]
    V=np.concatenate(allV); lo,hi=np.percentile(V,1,0),np.percentile(V,99,0); cc=(lo+hi)/2
    d=np.array(view); cam=r.GetActiveCamera(); cam.SetFocalPoint(*cc); cam.SetPosition(*(cc+2500*d/np.linalg.norm(d))); cam.SetViewUp(*((1,0,0) if abs(d[1])>0.9 else (0,1,0))); cam.SetViewAngle(30)
    r.ResetCamera(lo[0],hi[0],lo[1],hi[1],lo[2],hi[2]); far=next((p for k,p in FAR.items() if title.startswith(k)),'^$')
    frame(r,W,H,np.concatenate([V[::5] if len(V)>500 else V for V in [c['V'] for c in sel if not any(re.search(far,i) for i in c['ids'])]+[V for k in dkeys for n,V,_ in devs[k] if not re.search(far,n)]]),0.95,None if dkeys else 2.0); rw.Render()
    w=vtk.vtkWindowToImageFilter(); w.SetInput(rw); w.Update(); a=w.GetOutput()
    img=vtk_to_numpy(a.GetPointData().GetScalars()).reshape(H,W,-1)[::-1,:,:3]; im=Image.fromarray(img.copy()); dr=ImageDraw.Draw(im)
    co=vtk.vtkCoordinate(); co.SetCoordinateSystemToWorld()
    dl={}; cover=[]   # devices with a label, by the text of the label; the other devices only cover
    for k in dkeys:
        for n,Vd,Fd in devs[k]:
            if not devlabels or re.match(HIDE,n): cover.append((Vd,Fd))
            else: dl.setdefault(devname(n),(k,[]))[1].append((Vd,Fd))
    f=F(17); f2=F(15); MAX=int(0.19*W)-30
    def fitw(s,w,f):   # as env.fit, by the width in pixels
        n=len(s)
        while n>8 and f.getlength(env.fit(s,n))>w: n-=1
        return env.fit(s,n)
    S=Spots(rw,r,{**{id(c):flat([(c['V'],c['F'])]) for c in sel},**{s:flat(b) for s,(_,b) in dl.items()}},block=[flat(cover)] if cover else [])
    lab=[]; away=[]
    for i in cids:
        own=[c for c in sel if i in c['ids'] and not c['bundle']] or [c for c in sel if i in c['ids']]
        if not own: continue
        p=anchor(np.concatenate([c['V'] for c in own])); co.SetValue(*map(float,p)); q=co.GetComputedDoubleDisplayValue(r)
        x,y,seen=S.at([id(c) for c in own],q[0],H-q[1])
        if seen is None: away.append(i); continue
        k=cls_of(i); rl=RL.get(i,{}); ln=''
        for kk in ('Total length, A1 (mm)','Length in the model, A1 (mm)'):
            try: v=float(rl.get(kk,'')); ln=f'{v/1000:.2f} m' if v>=20 else 'placeholder body'; break
            except: pass
        p=re.sub(r'\s*\(type state: (\w+)\)',r' [\1]',rl.get('Wire type today','')).split(' | '); m=re.match(r'(.*?)\s*(\[\w+\])?$',max(p,key=len)); base=m[1]
        tail=f" {m[2] or ''} | {ln}"; w=MAX-f2.getlength(tail); wt=fitw(base,w,f2)
        if wt!=base and ';' in base: wt=fitw(base.split(';')[0],w-24,f2).removesuffix(' ...')+' ...'
        if len(p)>1 and not wt.endswith(' ...'): wt+=' ...'
        c=tuple(int(255*t) for t in COL.get(k,(0,0,0))); lab.append((x,y,[(fitw(f"{i} {rl.get('Name (function)','')}",MAX,f),f,ink(c)),(wt+tail,f2,(70,70,70))],c,seen))
    for s,(k,b) in dl.items():
        co.SetValue(*map(float,b[0][0].mean(0))); q=co.GetComputedDoubleDisplayValue(r); x,y,seen=S.at(s,q[0],H-q[1])
        if seen is None: away.append(s)
        else: c=tuple(int(255*t) for t in hexc(dict((a,c) for a,c,_ in DEV)[k])); n=len(b); lab.append((x,y,[(fitw('■ '+s+(f' x {n}' if n>1 and not re.search(UNIT,s) else ''),MAX,f),f,ink(c))],c,seen))
    left=[l for l in lab if l[0]<W/2]; right=[l for l in lab if l[0]>=W/2]; hgt=lambda l:22 if len(l[2])<2 else 40; TOP,BOT=104,H-62; rows=[]
    for a,b,mid in ((left,right,max),(right,left,min)):   # a side that is too full gives the labels nearest to the middle to the other side
        while sum(hgt(l)+6 for l in a)>BOT-TOP: l=mid(a,key=lambda l:l[0]); a.remove(l); b.append(l)
    for side,al in ((left,'l'),(right,'r')):
        side.sort(key=lambda l:l[1]); hs=[hgt(l) for l in side]
        for (x,y,t,c,seen),h,ly in zip(side,hs,spread([l[1] for l in side],hs,TOP,BOT) if side else []):
            tw=max(ft.getlength(s) for s,ft,_ in t); tx=12 if al=='l' else W-12-tw; rows.append((x,y,t,c,seen,tx,tw,tx+tw+5 if al=='l' else tx-5,ly,h))
    for x,y,t,c,seen,tx,tw,ex,ly,h in rows: dr.line([(ex,ly+h/2),(x,y)],fill=c,width=2)
    for x,y,t,c,seen,*_ in rows: dot(dr,x,y,c,seen,4)
    for x,y,t,c,seen,tx,tw,ex,ly,h in rows:
        dr.rectangle([tx-2,ly,tx+tw+2,ly+h],fill=(255,255,255))
        for q,(s,ft,fc) in enumerate(t): dr.text((tx,ly+1+20*q),s,font=ft,fill=fc)
    dr.text((12,12),f"OpenAMRobot 2.0 {env.ISSUE}, {env.CONF}, cable skeleton: {title}",font=FB(28),fill=(0,0,0))
    dr.text((12,50),f'Chassis hidden. {cap} Label of a cable: ID and function; below: wire type today [state] | total length A1.',font=F(18),fill=(70,70,70))
    if away: note=(note+' ' if note else '')+'Outside of this view: '+', '.join(away)+'.'
    if note: dr.text((12,74),env.fit(note,250),font=F(16),fill=(70,70,70))
    dr.text((12,H-34),env.STATUS+" Harness of the model, not for cutting. "+NOTE,font=F(18),fill=(150,0,0))
    im.convert('RGB').save(f'{env.HR}/ss/{fname}.jpg',quality=84); rw.RemoveRenderer(r)
views={'front right':(1,0.6,0.9),'rear left':(-1,0.6,-0.9),'top':(0.001,1,0)}
env.tick('model loaded'); RUN=os.environ.get('OAMR_RUN',''); ONLY=os.environ.get('OAMR_ONLY','')
for kk,(t,(dk,ci)) in (enumerate(SUB.items(),1) if RUN in ('','sub') else []):
    if ONLY not in ('',str(kk)): continue
    for vn,vd in views.items():
        fn=re.sub(r'\W+','_',t)[:40]+'__'+vn.replace(' ','_'); render(t,dk,ci,vd,fn,'Coloured: electronics and cables of this group; grey: other electronics and cables.'); env.tick(fn)
allc=sorted({i for c in cables for i in c['ids']},key=lambda s:(int(re.sub(r'\D','',s)),s))
for vn,vd in (list(views.items())+[('right side',(0,0.3,1)),('rear',(-1,0.3,0))] if RUN in ('','all') else []):
    render('complete skeleton, all electronics and all routed cables',[k for k,_,_ in DEV],allc,vd,'ALL__'+vn.replace(' ','_'),'Coloured: all electronics and all routed cables of the model.',ghost=False,devlabels=False); env.tick('all',vn)
import proposal as PR
GT=collections.defaultdict(set)
for r in PR.rows:
    if r['route']: GT[r['grp']].add(r['id'])
for g,ids in (sorted(GT.items()) if RUN in ('','harn') else []):
    if ONLY not in ('',g): continue
    ids=sorted(ids,key=lambda s:(int(re.sub(r'\D','',s)),s))
    for vn,vd in views.items():
        a,b=PR.GROUPS[g].rstrip(')').split(' (',1); render(f'harness {g}: {a}',[],ids,vd,f'HARN_{g}__'+vn.replace(' ','_'),'Coloured: cables of this harness; grey: electronics and other cables.',f'In this harness: {b}.',devlabels=False); env.tick(g,vn)
