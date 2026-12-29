"""Pictures of a zone with electronics and cables only, cable IDs on the cables. MIT.   OAMR_ONLYZ=Z2 for one zone"""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]; import env
import re,numpy as np,vtk
from render import *
EC={'power positive':(0.85,0.1,0.1),'power negative':(0.12,0.12,0.12),'safety circuit':(1.0,0.5,0.0),'CAN':(0.85,0.68,0.0),'USB':(0.1,0.35,0.9),'signal':(0.5,0.2,0.8)}
import csv
WLc={}
for r in csv.DictReader(open(env.WLD+'/A1.csv',encoding='utf-8-sig')): WLc.setdefault(r['ID'],re.sub(r'\s+',' ',r['Class']).strip())
CAB=[]
for i,(n,V,Fq) in enumerate(B):
    if re.match(r'^Cable [CU]\d',n) or n.startswith('Harness bundle'):
        ids=re.findall(r'\b([CU]\d{2,3}[a-z]?)\b',n)
        if not ids: continue
        CAB.append(dict(i=i,ids=ids,bundle=n.startswith('Harness'),lo=V.min(0),hi=V.max(0)))
def cls_of(cid):
    b=re.sub(r'[a-z]$','',cid); return WLc.get(cid) or WLc.get(b) or 'signal'
def clean(z,view,fname,title,sub,extra_box=None):
    dz=[d for d in R if d['zone']==z and d['lo'] is not None]
    lo,hi=zbox(z,25)
    r=vtk.vtkRenderer(); r.SetLayer(1); r.SetBackground(1,1,1); r.SetUseDepthPeeling(1); r.SetMaximumNumberOfPeels(6); r.SetViewport(0.2,0.06,0.8,0.93); rw.AddRenderer(r)
    for d in dz:
        op=0.22 if d['ref'] in ('E501','E708') else 1.0
        col=(0.75,0.85,0.6) if d['ref']=='E501' else hexc(SUBC[d['sub']])
        r.AddActor(actor(DEVP[d['ref']],col,op))
    sel=[c for c in CAB if np.all(c['hi']>=lo) and np.all(c['lo']<=hi)]
    tags=[]
    for c in sel:
        pd=clip(poly([(B[c['i']][1],B[c['i']][2])]),lo,hi)
        if pd.GetNumberOfPoints()==0: continue
        col=(0.45,0.45,0.48) if c['bundle'] else EC.get(cls_of(c['ids'][0]),(0.4,0.4,0.4))
        r.AddActor(actor(pd,col,1.0))
        tags.append((pd,('bundle ' if c['bundle'] else '')+' '.join(c['ids'][:6])+(' ...' if len(c['ids'])>6 else ''),col,c['bundle'],c['ids'][:6]))
    V=np.concatenate([np.array([d['lo'],d['hi']]) for d in dz]); blo,bhi=np.maximum(V.min(0),lo),np.minimum(V.max(0),hi)
    if z=='Z7': blo,bhi=zbox(z,10)
    cc=(blo+bhi)/2; dv=np.array(view,float); cam=r.GetActiveCamera(); cam.SetFocalPoint(*cc); cam.SetPosition(*(cc+3000*dv/np.linalg.norm(dv)))
    cam.SetViewUp(*((1,0,0) if abs(dv[1])>0.95 else (0,1,0))); cam.SetViewAngle(25)
    r.ResetCamera(blo[0],bhi[0],blo[1],bhi[1],blo[2],bhi[2]); cam.Zoom(1.12); r.ResetCameraClippingRange(); rw.Render()
    w=vtk.vtkWindowToImageFilter(); w.SetInput(rw); w.Update()
    img=vtk_to_numpy(w.GetOutput().GetPointData().GetScalars()).reshape(H,W,-1)[::-1,:,:3]; im=Image.fromarray(img.copy()); dr=ImageDraw.Draw(im)
    co=vtk.vtkCoordinate(); co.SetCoordinateSystemToWorld()
    def proj(p): co.SetValue(*map(float,p)); q=co.GetComputedDoubleDisplayValue(r); return q[0],H-q[1]
    # device labels in margins
    lab=[]; away=[]; see=('E501','E708')
    S=Spots(rw,r,{**{d['ref']:DEVP[d['ref']] for d in dz if d['ref'] not in see},**{j:t[0] for j,t in enumerate(tags)}},soft={d['ref']:DEVP[d['ref']] for d in dz if d['ref'] in see})
    for d in dz:
        Vd=np.concatenate([B[i][1] for i in d['idx']]); c=np.median(Vd,0); p=Vd[np.argmin(((Vd-c)**2).sum(1))]
        x,y,seen=S.at(d['ref'],*proj(p))
        if seen is None: away.append(d['ref'])
        else:
            nm=env.fit(re.sub(r' \(.*','',d['name']),46); pt=d['part'].split(';')[0]; pt=env.fit(d['part'],64) if len(d['part'])<=64 or len(pt)>60 else pt+' ...'
            lab.append((x,y,f"{d['ref']} {d['tag']}  {nm}",pt,tuple(int(255*t) for t in hexc(SUBC[d['sub']])),seen))
    left=sorted([l for l in lab if l[0]<W/2],key=lambda t:t[1]); right=sorted([l for l in lab if l[0]>=W/2],key=lambda t:t[1])
    f1=FB(17); f2=F(15); boxes=[]; rows=[]
    def place(lst,xl,al):
        n=len(lst)
        if not n: return
        top,bot=112,H-60; step=min(66,(bot-top)/n); ys=[top+(bot-top-step*n)/2+step*k for k in range(n)]
        for (x,y,t1,t2,c,seen),ly in zip(lst,ys):
            tw=max(dr.textlength(t1,font=f1),dr.textlength(t2,font=f2)); tx=xl if al=='l' else xl-tw; ex=tx+tw+6 if al=='l' else tx-6
            boxes.append((tx-3,ly-1,tx+tw+3,ly+38)); rows.append((x,y,t1,t2,c,seen,tx,tw,ex,ly))
    place(left,14,'l'); place(right,W-14,'r')
    for x,y,t1,t2,c,seen,tx,tw,ex,ly in rows: dr.line([(ex,ly+17),(x,y)],fill=c,width=2)
    for x,y,t1,t2,c,seen,*_ in rows: dot(dr,x,y,c,seen)
    for x,y,t1,t2,c,seen,tx,tw,ex,ly in rows: dr.rectangle([tx-3,ly-1,tx+tw+3,ly+38],fill=(255,255,255),outline=c); dr.text((tx,ly),t1,font=f1,fill=(0,0,0)); dr.text((tx,ly+20),t2,font=f2,fill=(70,70,70))
    # cable tags: on the cable where it stays visible beside the tag, else next to it with a line
    f3=FB(15); boxes+=[(x-9,y-9,x+9,y+9) for x,y,*_ in rows]; done={}
    def free(b): return b[0]>484 and b[2]<W-484 and b[1]>112 and b[3]<H-52 and all(b[2]<o[0] or b[0]>o[2] or b[3]<o[1] or b[1]>o[3] for o in boxes)
    def beside(M,b,g=30):   # visible pixels of the cable around the tag
        x0,y0,x1,y1=[int(v) for v in b]; return int(M[max(0,y0-g):y1+g,max(0,x0-g):x1+g].sum())-int(M[y0:y1+1,x0:x1+1].sum())
    put=set()
    for j,(_,t,col,bund,ids) in sorted(enumerate(tags),key=lambda x:x[1][3]):
        P2=S.points(j); ok=(P2[:,0]>480)&(P2[:,0]<W-480)&(P2[:,1]>110)&(P2[:,1]<H-50)
        if not ok.any(): continue
        P2=P2[ok]; P2=P2[np.argsort(((P2-P2.mean(0))**2).sum(1))]; M=S.mask(j); h=dr.textlength(t,font=f3)/2+3; c8=tuple(int(255*v) for v in col); b=None
        if any(abs(P2[:,0]-u).min()<130 and abs(P2[:,1]-v).min()<40 and M.sum()<4000 for u,v in done.get(t,[])): put|=set(ids); continue   # short piece next to a tag of the same cable
        for x,y in P2:
            q=(x-h,y-10,x+h,y+10)
            if free(q) and beside(M,q)>=150: b=q; break
        for x,y in (P2 if b is None else []):
            if not free((x-4,y-4,x+4,y+4)): continue
            q=next((q for q in ((x+dx-h,y+dy-10,x+dx+h,y+dy+10) for dx,dy in ((h+18,0),(-h-18,0),(0,-30),(0,30),(h+14,-26),(-h-14,-26),(h+14,26),(-h-14,26))) if free(q)),None)
            if q: b=q; dr.line([(min(max(x,q[0]),q[2]),min(max(y,q[1]),q[3])),(x,y)],fill=c8,width=2); dot(dr,x,y,c8,True,3); boxes.append((x-4,y-4,x+4,y+4)); break
        if b is None: continue
        dr.rectangle(b,fill=(255,255,255),outline=c8,width=2); dr.text((b[0]+3,b[1]+1),t,font=f3,fill=ink(c8)); boxes.append(b); put|=set(ids); done.setdefault(t,[]).append(((b[0]+b[2])/2,(b[1]+b[3])/2))
    rest=sorted({i for t in tags for i in t[4]}-put,key=lambda s:(int(re.sub(r'\D','',s)),s))
    dr.text((14,78),NOTE+(' Outside of this view: '+' '.join(away)+'.' if away else ''),font=F(16),fill=(70,70,70))
    if rest: dr.text((14,95),env.fit('Cables of this zone without a tag in this view (hidden or no free place): '+' '.join(rest),300),font=F(16),fill=(70,70,70))
    dr.text((14,14),title,font=FB(30),fill=(0,0,0)); dr.text((14,56),sub,font=F(20),fill=(70,70,70))
    lg=[('power +',EC['power positive']),('power -',EC['power negative']),('safety',EC['safety circuit']),('CAN',EC['CAN']),('USB',EC['USB']),('signal',EC['signal']),('bundle (several cables)',(0.45,0.45,0.48))]
    x0=14
    for t,c in lg:
        c8=tuple(int(255*v) for v in c); dr.rectangle([x0,H-34,x0+30,H-18],fill=c8); dr.text((x0+36,H-36),t,font=F(17),fill=(0,0,0)); x0+=60+dr.textlength(t,font=F(17))
    dr.text((x0+20,H-36),f'{env.STATUS} Chassis hidden. Parts coloured by subsystem, cables by class, routes of the model.',font=F(17),fill=(120,0,0))
    im.save(f'{OUT}/{fname}.jpg',quality=86); rw.RemoveRenderer(r)
CV={'Z1':[('front right, from above',(1,0.9,1)),('top',(0.001,1,0))],'Z2':[('front right, from above',(1,0.9,1)),('top',(0.001,1,0))],
 'Z3':[('from inside, rear left',(-1,0.4,-0.6)),('from inside, rear right',(-1,0.4,0.6))],'Z4':[('front right, from above',(1,0.9,1)),('top',(0.001,1,0))],
 'Z5':[('rear left, from above',(-1,0.8,-1)),('from the rear, low',(-1,0.25,0.15))],'Z6':[('from inside, front right',(1,0.4,0.6)),('from inside, front left',(1,0.4,-0.6))],
 'Z7':[('from the rear (lids off)',(-1,0.05,0.02)),('rear right',(-1,0.3,0.9))],'Z8':[('top',(0.001,1,0)),('rear left, from above',(-1,0.9,-1))]}
def main():
    for z,(zn,_) in [(k,v) for k,v in ZONES.items() if os.environ.get('OAMR_ONLYZ','') in ('',k)]:
        for k,(vn,vd) in enumerate(CV[z]):
            clean(z,vd,f'CL_{z}_{k}',f'Zone {z}: electronics and cables only',f'{zn}. View: {vn}. Labels: reference, designation, part; tags on the cables: cable IDs.'); env.tick(z,k)
if __name__=='__main__': main()
