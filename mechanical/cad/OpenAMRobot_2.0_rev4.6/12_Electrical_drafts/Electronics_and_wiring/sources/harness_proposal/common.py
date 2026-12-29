"""Model, wire list and route list for the pictures of the harness proposal. MIT."""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]; import env
import pickle,re,csv,io,numpy as np,vtk
from vtk.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray
B=pickle.load(open(env.REND+'/A1.pkl','rb'))
WL={}
for x in csv.DictReader(open(env.WLD+'/A1.csv',encoding='utf-8-sig')): WL.setdefault(x['ID'],[]).append(x)
L=open(env.WLD+'/Cable_route_list.csv',encoding='utf-8-sig').read().split('\n')
RL={x['Cable']:x for x in csv.DictReader(io.StringIO('\n'.join(L[2:])),delimiter=';')}
def cls_of(i):
    b=re.sub(r'[a-z]$','',i)
    if b in WL: return WL[b][0]['Class']
    if i in RL: return RL[i]['Class']
    return ''
pri=['safety circuit','power positive','power negative','CAN','USB','signal']
COL={'power positive':(0.85,0.1,0.1),'power negative':(0.15,0.15,0.15),'safety circuit':(1.0,0.5,0.0),'CAN':(0.93,0.78,0.0),'USB':(0.1,0.35,0.9),'signal':(0.5,0.2,0.8)}
cables=[];struct=[];ties=[]
for n,V,F in B:
    if re.match(r'^(Cable [CU]\d|Harness bundle)',n):
        ids=re.findall(r'\b([CU]\d{2,3}[a-z]?)\b',n)
        cables.append(dict(name=n,V=V,F=F,ids=ids,cls={cls_of(i) for i in ids}-{''},bundle=n.startswith('Harness')))
    else:
        struct.append((V,F))
        if re.search(r'tie mount|cable saddle|CS-01|tie bar|tie bridge',n,re.I): ties.append((n,V))
def poly(parts):
    Vs=[];Fs=[];o=0
    for V,F in parts: Vs.append(V);Fs.append(F+o);o+=len(V)
    V=np.concatenate(Vs);F=np.concatenate(Fs)
    p=vtk.vtkPolyData(); pts=vtk.vtkPoints(); pts.SetData(numpy_to_vtk(V.astype(np.float32),deep=1)); p.SetPoints(pts)
    cells=np.hstack([np.full((len(F),1),3),F]).astype(np.int64).ravel()
    ca=vtk.vtkCellArray(); ca.ImportLegacyFormat(numpy_to_vtkIdTypeArray(cells,deep=1)); p.SetPolys(ca)
    nf=vtk.vtkPolyDataNormals(); nf.SetInputData(p); nf.SetFeatureAngle(40); nf.Update(); return nf.GetOutput()
def actor(pd,color,op=1.0,spec=0.3):
    m=vtk.vtkPolyDataMapper(); m.SetInputData(pd); m.ScalarVisibilityOff(); a=vtk.vtkActor(); a.SetMapper(m)
    a.GetProperty().SetColor(*color); a.GetProperty().SetOpacity(op); a.GetProperty().SetSpecular(spec); return a
def anchor(V):
    c=np.median(V,0); return V[np.argmin(((V-c)**2).sum(1))]
