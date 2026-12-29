"""Model of the edition -> rend/A1.pkl: list of (name, vertices float32 [n,3], faces int32 [m,3]), one entry per body. MIT.

Reads the dump of the assembly STEP (index.json and b/<i>.brep) and the meshes that exist already (<i>.npy, triangles [m,3,3]).
  python model_to_pkl.py tess      meshes of the bodies that have none yet (needs OCP), one body after the other
  python model_to_pkl.py names     writes A1_names.json: name and box of every body, no mesh is read (input of prep.py)
  python model_to_pkl.py pack      writes A1.pkl, same order of the bodies (input of the pictures)
  OAMR_MODEL_DUMP=<folder with index.json and b/>   OAMR_MODEL_MESH=<folder with <i>.npy>
"""
import os, sys, re, json, time, pickle, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import env
DUMP = os.environ['OAMR_MODEL_DUMP'].replace('\\', '/'); MESH = os.environ['OAMR_MODEL_MESH'].replace('\\', '/')
OWN = env.REND + '/tess'
# bought units of many bodies: every body carries the name of the unit
UNITS = [r'^NUCLEO-H723ZG', r'^NUCLEO-G491RE', r'^SLAMTEC RPLIDAR S3', r'^Orbbec Gemini 336L', r'^ZLLG80ASM250', r'^OpenArm 2\.0', r'^Blickle', r'^CAN board KAmod CAN TJA1051, CAN3 lift end']

def body_name(path):
    leaf = path[-1]
    for p in path[1:-1]:
        if any(re.search(u, p) for u in UNITS): return f'{p} / {leaf}'
    if re.match(r'cell\d', leaf): return f'LiFePO4 {leaf}' + ('' if 'tray' in leaf else ' (left tray)')
    return leaf

def index():
    """all records with a body; a record without a box is an empty place (a body that left the model)"""
    return [r for r in json.load(open(DUMP + '/index.json', encoding='utf-8')) if r.get('bb')]

def fresh(f):
    """a mesh counts only when it is younger than the dump: in a new dump the numbers of the bodies can move"""
    return os.path.exists(f) and os.path.getmtime(f) > os.path.getmtime(DUMP + '/index.json')

def wanted(r):
    """a mesh is needed for every body except the arms (never drawn) and the solder balls (never visible)"""
    n = body_name(r['path']); return not n.startswith('OpenArm') and 'solder ball' not in n

def tess():
    from OCP.BRepTools import BRepTools
    from OCP.BRep import BRep_Builder, BRep_Tool
    from OCP.TopoDS import TopoDS_Shape, TopoDS
    from OCP.BRepMesh import BRepMesh_IncrementalMesh
    from OCP.TopExp import TopExp_Explorer
    from OCP.TopAbs import TopAbs_FACE, TopAbs_REVERSED
    from OCP.TopLoc import TopLoc_Location
    os.makedirs(OWN, exist_ok=True); J = index(); t0 = time.time(); n = 0
    for r in J:
        i = r['i']; f = f'{OWN}/{i}.npy'
        if not wanted(r) or fresh(f'{MESH}/{i}.npy') or fresh(f): continue
        s = TopoDS_Shape(); BRepTools.Read_s(s, f'{DUMP}/b/{i}.brep', BRep_Builder())
        size = max(r['bb'][k + 3] - r['bb'][k] for k in range(3))
        BRepMesh_IncrementalMesh(s, 0.05 if size < 10 else (0.2 if size < 100 else 0.5), False, 0.5, False)
        T = []; e = TopExp_Explorer(s, TopAbs_FACE)
        while e.More():
            fc = TopoDS.Face(e.Current()) if hasattr(TopoDS, 'Face') else TopoDS.Face_s(e.Current()); loc = TopLoc_Location(); tr = BRep_Tool.Triangulation_s(fc, loc)
            if tr is not None:
                m = loc.Transformation(); P = [tr.Node(k).Transformed(m) for k in range(1, tr.NbNodes() + 1)]; P = [(p.X(), p.Y(), p.Z()) for p in P]
                rev = fc.Orientation() == TopAbs_REVERSED
                for k in range(1, tr.NbTriangles() + 1):
                    a, b, c = tr.Triangle(k).Get(); T.append((P[a - 1], P[c - 1], P[b - 1]) if rev else (P[a - 1], P[b - 1], P[c - 1]))
            e.Next()
        np.save(f + '.part.npy', np.array(T, np.float32).reshape(-1, 3, 3)); os.replace(f + '.part.npy', f); n += 1   # a stopped run leaves no half file
        if n % 250 == 0: print(n, 'bodies', round(time.time() - t0), 's', flush=True)
    print(f'tess: {n} bodies in {time.time() - t0:.0f} s')

def names():
    J = index(); json.dump([[body_name(r['path'])] + [round(v, 3) for v in r['bb']] for r in J], open(env.REND + '/A1_names.json', 'w', encoding='utf-8'), ensure_ascii=False); print('names', len(J))
    json.dump(dict(bodies=len(J), index_sha256=hashlib.sha256(open(DUMP + '/index.json', 'rb').read()).hexdigest(), assembly=J[0]['path'][0]), open(env.REND + '/A1.json', 'w'), indent=1)

def pack():
    J = index(); B = []; tri = 0; box = 0; bad = []; none = []
    for r in J:
        i = r['i']; T = None
        for d in (MESH, OWN):
            if fresh(f'{d}/{i}.npy'): T = np.load(f'{d}/{i}.npy'); break
        if T is None and wanted(r): none.append((i, r['path'][-1][:60]))
        if T is None or not len(T):       # no mesh needed: the box of the body, no faces
            b = np.array(r['bb'], np.float32); V, F = np.array([b[:3], b[3:]], np.float32), np.zeros((0, 3), np.int32); box += 1
        else:
            V, inv = np.unique(np.round(T.reshape(-1, 3), 3), axis=0, return_inverse=True); F = inv.reshape(-1, 3).astype(np.int32)
            F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]; tri += len(F)
            b = np.array(r['bb']); d = max((b[:3] - V.min(0)).max(), (V.max(0) - b[3:]).max())   # the box can be looser than the mesh, never smaller
            if d > 1.5: bad.append((round(float(d), 2), i, r['path'][-1][:60]))
        B.append((body_name(r['path']), V.astype(np.float32), F))
    pickle.dump(B, open(env.REND + '/A1.pkl', 'wb'), protocol=4)
    src = dict(bodies=len(J), with_mesh=len(J) - box, box_only=box, triangles=tri, index_sha256=hashlib.sha256(open(DUMP + '/index.json', 'rb').read()).hexdigest(), assembly=J[0]['path'][0])
    print(src); print('meshes outside of the box of their body by more than 1.5 mm:', len(bad), sorted(bad, reverse=True)[:6]); print('bodies without a mesh that need one:', len(none), none[:6])
    if bad or none: sys.exit('the meshes do not belong to this dump: run tess again')

if __name__ == '__main__':
    {'names': names, 'tess': tess, 'pack': pack}[sys.argv[1]]()
