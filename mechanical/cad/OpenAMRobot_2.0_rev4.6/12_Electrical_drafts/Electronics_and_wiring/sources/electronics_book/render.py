"""Pictures of the electronics by zone, one card per device, zone map. MIT.
  render.py zones|cards|overview|all (also zones,cards)      OAMR_ONLYZ=Z2 for one zone (zones and cards), OAMR_ONLYV=0,2 for single views"""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]; import env
import re,pickle,collections,numpy as np,vtk
from reg import ZONES,SUBC,SUBN
from spots import Spots,dot,ink,frame,NOTE
SEE={'E501','E404','E405','E708'}   # drawn see-through
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
from PIL import Image,ImageDraw,ImageFont
F=lambda s:ImageFont.truetype(env.COND,s)
FB=lambda s:ImageFont.truetype(env.CONDB,s)
B=pickle.load(open(env.REND+'/A1.pkl','rb')); DD=pickle.load(open(env.EL+'/data.pkl','rb')); R=DD['R']
OUT=env.EL+'/img'; os.makedirs(OUT,exist_ok=True)
def poly(parts):
    Vs=[];Fs=[];o=0
    for V,Fc in parts: Vs.append(V);Fs.append(Fc+o);o+=len(V)
    V=np.concatenate(Vs);Fc=np.concatenate(Fs)
    p=vtk.vtkPolyData(); pts=vtk.vtkPoints(); pts.SetData(numpy_to_vtk(V.astype(np.float32),deep=1)); p.SetPoints(pts)
    cells=np.hstack([np.full((len(Fc),1),3),Fc]).astype(np.int64).ravel()
    ca=vtk.vtkCellArray(); ca.ImportLegacyFormat(numpy_to_vtkIdTypeArray(cells,deep=1)); p.SetPolys(ca)
    nf=vtk.vtkPolyDataNormals(); nf.SetInputData(p); nf.SetFeatureAngle(40); nf.Update(); return nf.GetOutput()
def clip(pd,lo,hi):
    b=vtk.vtkBox(); b.SetBounds(lo[0],hi[0],lo[1],hi[1],lo[2],hi[2]); c=vtk.vtkClipPolyData(); c.SetInputData(pd); c.SetClipFunction(b); c.InsideOutOn(); c.Update(); return c.GetOutput()
def actor(pd,col,op=1.0,spec=0.25):
    m=vtk.vtkPolyDataMapper(); m.SetInputData(pd); m.ScalarVisibilityOff(); a=vtk.vtkActor(); a.SetMapper(m)
    a.GetProperty().SetColor(*col); a.GetProperty().SetOpacity(op); a.GetProperty().SetSpecular(spec); return a
hexc=lambda h:tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
DEVP={d['ref']:poly([(B[i][1],B[i][2]) for i in d['idx']]) for d in R if d['idx']}
elec={i for d in R for i in d['idx']}
SKIPG=r'^(Cable|Harness|OpenArm|OAMR2-COV|MMP\.01|MMP\.00\.00\.00\.003|Blickle|Screw|Nut|Washer|Rivet|Heat-set|Spring|Hex standoff|Round spacer|T-slot|Nord-Lock|Wire thread|igus)'
STRUCT=[i for i,(n,V,Fc) in enumerate(B) if i not in elec and not re.match(SKIPG,n)]
SLO=np.array([B[i][1].min(0) for i in STRUCT]); SHI=np.array([B[i][1].max(0) for i in STRUCT])
_gc={}
def ghost(lo,hi):
    k=tuple(np.round(np.r_[lo,hi]).astype(int))
    if k in _gc: return _gc[k]
    if len(_gc)>1: _gc.clear()   # keeps the memory low
    sel=[STRUCT[j] for j in range(len(STRUCT)) if np.all(SHI[j]>=lo) and np.all(SLO[j]<=hi)]
    pd=clip(poly([(B[i][1],B[i][2]) for i in sel]),lo,hi) if sel else None; _gc[k]=pd; return pd
W,H=2400,1600
rw=vtk.vtkRenderWindow(); rw.SetOffScreenRendering(1); rw.SetSize(W,H); rw.SetMultiSamples(0); rw.SetNumberOfLayers(2)
BG=vtk.vtkRenderer(); BG.SetBackground(1,1,1); BG.SetLayer(0); rw.AddRenderer(BG)
def zbox(z,m=0):
    b=ZONES[z][1]; return np.array([b['x'][0],b['y'][0],b['z'][0]])-m,np.array([b['x'][1],b['y'][1],b['z'][1]])+m
def lab_of(d,full=True):
    ids=[]; [ids.append(e['id']) for e in d['ends'] if e['id'] not in ids]
    t1=f"{d['ref']}  {d['tag']}  {env.fit(re.sub(r' \(.*','',d['name']),46)}"
    t2=('cables: '+' '.join(ids[:9])+(' ...' if len(ids)>9 else '')) if ids else ('cables: '+env.fit(d['extra'][0][1],50) if d['extra'] else 'no cable row in the wire list')
    return t1,t2
def render(devs,others,view,fname,title,sub,box=None,zoomf=1.1,ghostbox=None,vp=(0.2,0.06,0.8,0.93),labels=True,fs=1.0,fill=None,foot='Coloured: parts of this view by subsystem; grey: other electronics; pale: structure. Cables hidden; cable IDs in the labels and tables.'):
    r=vtk.vtkRenderer(); r.SetLayer(1); r.SetBackground(1,1,1); r.SetUseDepthPeeling(1); r.SetMaximumNumberOfPeels(6); r.SetViewport(*vp); rw.AddRenderer(r)
    if ghostbox is not None:
        g=ghost(*ghostbox)
        if g is not None: r.AddActor(actor(g,(0.72,0.74,0.78),0.16,0))
    for d in others:
        if d['ref'] in DEVP: r.AddActor(actor(DEVP[d['ref']],(0.6,0.6,0.62),0.35,0))
    for d in devs:
        if d['ref'] in DEVP: r.AddActor(actor(DEVP[d['ref']],hexc(SUBC[d['sub']]),0.28 if (len(devs)>1 and d['ref'] in ('E501','E708')) else (0.55 if len(devs)>1 and d['ref'] in ('E404','E405') else 1.0)))
    if box is None:
        V=np.concatenate([np.array([d['lo'],d['hi']]) for d in devs if d['lo'] is not None]); lo,hi=V.min(0),V.max(0)
    else: lo,hi=box
    cc=(lo+hi)/2; dv=np.array(view,float); cam=r.GetActiveCamera(); cam.SetFocalPoint(*cc); cam.SetPosition(*(cc+3000*dv/np.linalg.norm(dv)))
    cam.SetViewUp(*((1,0,0) if abs(dv[1])>0.95 else (0,1,0))); cam.SetViewAngle(25)
    r.ResetCamera(lo[0],hi[0],lo[1],hi[1],lo[2],hi[2]); cam.Zoom(zoomf); r.ResetCameraClippingRange()
    if fill is not None: frame(r,W,H,fill)
    rw.Render()
    w=vtk.vtkWindowToImageFilter(); w.SetInput(rw); w.Update()
    img=vtk_to_numpy(w.GetOutput().GetPointData().GetScalars()).reshape(H,W,-1)[::-1,:,:3]; im=Image.fromarray(img.copy()); dr=ImageDraw.Draw(im)
    co=vtk.vtkCoordinate(); co.SetCoordinateSystemToWorld()
    lab=[]; vis=[d for d in devs if labels and d['lo'] is not None and d['ref'] in DEVP]; away=[]
    if vis: S=Spots(rw,r,{d['ref']:DEVP[d['ref']] for d in vis if d['ref'] not in SEE},soft={d['ref']:DEVP[d['ref']] for d in vis if d['ref'] in SEE})
    for d in vis:
        V=np.concatenate([B[i][1] for i in d['idx']]); c=np.median(V,0); p=V[np.argmin(((V-c)**2).sum(1))]
        co.SetValue(*map(float,p)); q=co.GetComputedDoubleDisplayValue(r); x,y,seen=S.at(d['ref'],q[0],H-q[1])
        if seen is None: away.append(d['ref'])
        else: lab.append((x,y,*lab_of(d),tuple(int(255*t) for t in hexc(SUBC[d['sub']])),seen))
    left=sorted([l for l in lab if l[0]<W/2],key=lambda t:t[1]); right=sorted([l for l in lab if l[0]>=W/2],key=lambda t:t[1])
    f1=FB(int(18*fs)); f2=F(int(16*fs))
    rows=[]
    def place(lst,xl,al):
        n=len(lst)
        if not n: return
        top,bot=int(118*fs),H-70; step=min(70*fs,(bot-top)/max(n,1)); ys=[top+(bot-top-step*n)/2+step*k for k in range(n)]
        for (x,y,t1,t2,c,seen),ly in zip(lst,ys):
            tw=max(dr.textlength(t1,font=f1),dr.textlength(t2,font=f2)); tx=xl if al=='l' else xl-tw
            ex=tx+tw+6 if al=='l' else tx-6
            rows.append((x,y,t1,t2,c,seen,tx,tw,ex,ly))
    place(left,14,'l'); place(right,W-14,'r')   # first all lines, then all points, then all texts: no line runs over a text
    for x,y,t1,t2,c,seen,tx,tw,ex,ly in rows: dr.line([(ex,ly+18*fs),(x,y)],fill=c,width=int(2*fs))
    for x,y,t1,t2,c,seen,*_ in rows: dot(dr,x,y,c,seen)
    for x,y,t1,t2,c,seen,tx,tw,ex,ly in rows: dr.rectangle([tx-3,ly-1,tx+tw+3,ly+41*fs],fill=(255,255,255),outline=c); dr.text((tx,ly),t1,font=f1,fill=(0,0,0)); dr.text((tx,ly+21*fs),t2,font=f2,fill=(60,60,60))
    dr.text((14,14),title,font=FB(int(30*fs)),fill=(0,0,0)); dr.text((14,int(56*fs)),sub,font=F(int(20*fs)),fill=(70,70,70))
    if vis: dr.text((14,84),NOTE+(' Outside of this view: '+' '.join(away)+'.' if away else ''),font=F(18),fill=(70,70,70))
    dr.text((14,H-32),f'{env.STATUS} Model {env.CONF}, lift BP000. {foot}',font=F(17),fill=(120,0,0))
    im.save(f'{OUT}/{fname}.jpg',quality=86); rw.RemoveRenderer(r)
VIEWS={
 'Z1':[('front right, from above',(1,0.9,1)),('rear left, from above',(-1,0.9,-1)),('top',(0.001,1,0)),('from the front, low',(1,0.15,0.05))],
 'Z2':[('front right, from above',(1,0.9,1)),('front left, from above',(1,0.9,-1)),('top',(0.001,1,0)),('rear right, from above',(-1,0.8,1))],
 'Z3':[('from the front',(1,0.12,0.02)),('front right',(1,0.5,0.9)),('front left',(1,0.5,-0.9)),('from inside, rear left',(-1,0.4,-0.6))],
 'Z4':[('front right, from above',(1,0.9,1)),('rear left, from above',(-1,0.9,-1)),('top',(0.001,1,0)),('right side',(0.05,0.15,1))],
 'Z5':[('rear left, from above',(-1,0.8,-1)),('rear right, from above',(-1,0.8,1)),('top',(0.001,1,0)),('front left, from above',(1,0.7,-1))],
 'Z6':[('from the rear',(-1,0.12,0.02)),('rear right',(-1,0.5,0.9)),('rear left',(-1,0.5,-0.9)),('from inside, front right',(1,0.4,0.6))],
 'Z7':[('from the rear (lids)',(-1,0.05,0.02)),('rear right',(-1,0.3,0.9)),('rear left',(-1,0.3,-0.9)),('right side',(0.02,0.05,1))],
 'Z8':[('top',(0.001,1,0)),('front right, from above',(1,0.9,1)),('rear left, from above',(-1,0.9,-1)),('right side',(0.05,0.15,1))]}
GB={'Z1':60,'Z2':60,'Z3':40,'Z4':40,'Z5':40,'Z6':30,'Z7':30,'Z8':30}
def main(which):
    which=which.split(','); env.tick('model loaded')
    if {'all','zones'}&set(which):
        for z,(zn,_) in [(k,v) for k,v in ZONES.items() if os.environ.get('OAMR_ONLYZ','') in ('',k)]:
            dz=[d for d in R if d['zone']==z]; lo,hi=zbox(z,GB[z])
            oth=[d for d in R if d['zone']!=z and d['lo'] is not None and np.all(d['hi']>=lo) and np.all(d['lo']<=hi)]
            for k,(vn,vd) in enumerate(VIEWS[z]):
                if os.environ.get('OAMR_ONLYV') and str(k) not in os.environ['OAMR_ONLYV'].split(','): continue
                render(dz,oth,vd,f'{z}_v{k}',f'Zone {z}: {zn}',f'View: {vn}. Labels: book reference, designation, part; second line: cable IDs that land on the part.',ghostbox=(lo,hi),box=(zbox(z,10) if z=='Z7' else None)); env.tick(z,k)
    if {'all','cards'}&set(which):
        for d in R:
            if d['lo'] is None or os.environ.get('OAMR_ONLYZ','') not in ('',d['zone']): continue
            z=d['zone']; lo,hi=zbox(z,GB[z]); m=np.maximum((d['hi']-d['lo'])*0.6,25)
            bl,bh=d['lo']-m,d['hi']+m
            oth=[o for o in R if o is not d and o['lo'] is not None and np.all(o['hi']>=bl) and np.all(o['lo']<=bh)]
            vd=VIEWS[z][0][1] if z not in ('Z1','Z2','Z4','Z5','Z8') else VIEWS[z][0][1]
            render([d],oth,vd,f'card_{d["ref"]}',env.fit(f"{d['ref']}  {d['tag']}: {d['name']}",66),f"view: {VIEWS[z][0][0]}; neighbours grey",box=(bl,bh),ghostbox=(np.maximum(bl-40,lo-200),np.minimum(bh+40,hi+200)),vp=(0.03,0.1,0.97,0.9),zoomf=1.25,fs=1.9,labels=False); env.tick(d['ref'])
    if {'all','overview'}&set(which):
        ZC={'Z1':'#1565c0','Z2':'#6a1b9a','Z3':'#00838f','Z4':'#6d4c41','Z5':'#c62828','Z6':'#ef6c00','Z7':'#2e7d32','Z8':'#ad1457'}
        from reg import SUBC as _S
        for k,(vn,vd) in enumerate([('front right, from above',(1,0.8,1)),('rear left, from above',(-1,0.8,-1)),('left side',(0.02,0.1,-1)),('top',(0.001,1,0))]):
            for d in R: d['_sub']=d['sub']
            Rz=[dict(d,sub='z'+d['zone']) for d in R]
            for z,c in ZC.items(): SUBC['z'+z]=c
            lo=np.array([-420,0,-320]); hi=np.array([420,960,320]); fill=np.concatenate([vtk_to_numpy(ghost(lo,hi).GetPoints().GetData())[::10]]+[np.array([d['lo'],d['hi']]) for d in R if d['lo'] is not None])
            render(Rz,[],vd,f'OV_v{k}','Zone map: all electronics, coloured by zone',f'View: {vn}. Z1 blue, Z2 purple, Z3 teal, Z4 brown, Z5 red, Z6 orange, Z7 green, Z8 magenta.',box=(lo,hi),ghostbox=(lo,hi),labels=False,vp=(0.02,0.04,0.98,0.94),fill=fill,foot='Coloured: electronics by zone; pale: structure. Cables hidden.'); env.tick('ov',k)
if __name__=='__main__': main(sys.argv[1] if len(sys.argv)>1 else 'all')
