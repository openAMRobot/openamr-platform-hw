"""Places of the label points. The camera of a picture looks once more, in flat colours, one colour for each labelled part;
the point of a label is then set on a pixel where its part can be seen. A part that cannot be seen gets an open ring. MIT.
  S = Spots(rw, r, {key: polydata}, block=[polydata], soft={key: polydata}); S.at(key or [keys], x, y) gives x, y, seen (None: outside of the picture)
  frame() fits the picture to the parts that matter, spread() sets the rows of the labels near their points."""
import math, numpy as np, vtk
from vtk.util.numpy_support import vtk_to_numpy, numpy_to_vtk, numpy_to_vtkIdTypeArray
LEAST = 40      # a part with fewer visible pixels counts as hidden
BLOCK = 60000   # colour number of the parts without a label
NOTE = 'Dot: the part can be seen there; open ring: the part is hidden in this view.'


def flat(parts):
    """polydata of several meshes (points, triangles) without normals"""
    at = np.cumsum([0] + [len(V) for V, _ in parts])
    V = np.concatenate([V for V, _ in parts]).astype(np.float32)
    F = np.concatenate([np.asarray(F, np.int64) + o for (_, F), o in zip(parts, at)]).ravel()
    p = vtk.vtkPolyData(); q = vtk.vtkPoints(); q.SetData(numpy_to_vtk(V, deep=1)); p.SetPoints(q); c = vtk.vtkCellArray()
    c.SetData(numpy_to_vtkIdTypeArray(np.arange(0, len(F) + 1, 3, dtype=np.int64), deep=1), numpy_to_vtkIdTypeArray(F, deep=1)); p.SetPolys(c); return p


def inner(m, k):
    """centres of all k x k windows that lie wholly in the mask m, as rows and columns"""
    if min(m.shape) < k: return np.empty((0, 2), int)
    s = np.pad(m.astype(np.int32), ((1, 0), (1, 0))).cumsum(0).cumsum(1)
    return np.argwhere(s[k:, k:] - s[:-k, k:] - s[k:, :-k] + s[:-k, :-k] == k * k) + k // 2


def pick(m, x, y):
    """pixel of the mask near (x, y), as far inside the part as the part allows"""
    r, c = np.nonzero(m); r0, c0 = r.min(), c.min(); m = m[r0:r.max() + 1, c0:c.max() + 1]
    for k in (25, 15, 9, 5, 3, 1):
        p = inner(m, k)
        if len(p): break
    q = p[np.argmin((p[:, 0] + r0 - y) ** 2 + (p[:, 1] + c0 - x) ** 2)]; return float(q[1] + c0), float(q[0] + r0)


class Spots:
    def __init__(self, rw, r, parts, block=(), soft=None):
        self.W, self.H = rw.GetSize(); self.vp = r.GetViewport(); self.no = {k: i + 1 for i, k in enumerate(parts)}
        q = vtk.vtkRenderer(); q.SetLayer(r.GetLayer()); q.SetViewport(*self.vp); q.SetActiveCamera(r.GetActiveCamera()); r.DrawOff(); rw.AddRenderer(q)
        self.ids = self.shot(rw, q, [(p, self.no[k]) for k, p in parts.items()] + [(p, BLOCK) for p in block]); self.soft = {}
        for k, p in (soft or {}).items():   # a see-through part covers nothing; its point goes where no other part covers it
            m = self.shot(rw, q, [(p, 1)]) == 1; free = m & (self.ids == 0); self.soft[k] = free if free.sum() >= LEAST else m
        q.RemoveAllViewProps(); rw.RemoveRenderer(q); r.DrawOn()

    def shot(self, rw, q, items):
        q.RemoveAllViewProps()
        for p, n in items:
            m = vtk.vtkPolyDataMapper(); m.SetInputData(p); m.ScalarVisibilityOff(); a = vtk.vtkActor(); a.SetMapper(m); s = a.GetProperty()
            s.LightingOff(); s.SetAmbient(0); s.SetDiffuse(1); s.SetSpecular(0); s.SetColor((n >> 8) / 255, (n & 255) / 255, 0); q.AddActor(a)
        rw.Render(); w = vtk.vtkWindowToImageFilter(); w.SetInput(rw); w.Update()
        a = vtk_to_numpy(w.GetOutput().GetPointData().GetScalars()).reshape(self.H, self.W, -1)[::-1]
        ids = a[:, :, 0].astype(np.uint16) * 256 + a[:, :, 1]; ids[a[:, :, 2] == 255] = 0
        odd = set(np.unique(ids).tolist()) - {0} - {n for _, n in items}
        if odd: raise SystemExit(f'flat pass: {len(odd)} colours that no part has, for example {sorted(odd)[:4]}')
        return ids

    def mask(self, keys):
        if not isinstance(keys, list): keys = [keys]
        if keys[0] in self.soft: return self.soft[keys[0]]
        return np.isin(self.ids, [self.no[k] for k in keys])

    def at(self, keys, x, y):
        m = self.mask(keys)
        if m.sum() >= LEAST: return (*pick(m, x, y), True)
        a, b, c, d = self.vp; return x, y, (False if a * self.W < x < c * self.W and (1 - d) * self.H < y < (1 - b) * self.H else None)

    def points(self, keys, most=240):
        """visible pixels of a part as x, y, thinned out"""
        r, c = np.nonzero(self.mask(keys))
        if len(r) < LEAST: return np.empty((0, 2))
        s = max(1, len(r) // most); return np.stack([c[::s], r[::s]], 1).astype(float)


def frame(r, W, H, P, keep=0.95, most=None):
    """the points P fill the viewport of r: same direction of view, picture centred and zoomed (most: limit of the zoom)"""
    cam = r.GetActiveCamera(); a, b, c, d = r.GetViewport(); cam.SetWindowCenter(0, 0)
    M = cam.GetCompositeProjectionTransformMatrix((c - a) * W / ((d - b) * H), 0, 1); m = np.array([[M.GetElement(i, j) for j in range(4)] for i in range(4)])
    q = np.c_[P, np.ones(len(P))] @ m.T; q = q[:, :2] / q[:, 3:]; lo, hi = q.min(0), q.max(0)
    f = 2 * keep / (hi - lo).max(); f = min(f, most) if most else f
    t = math.tan(math.radians(cam.GetViewAngle() / 2)); cam.SetViewAngle(math.degrees(2 * math.atan(t / f))); cam.SetWindowCenter(*((lo + hi) / 2 * f)); r.ResetCameraClippingRange()


def spread(y, h, top, bot, gap=6):
    """upper edges of label rows of the heights h, as near as possible to the points y (rising), without overlap"""
    s = np.r_[0, np.cumsum(np.array(h[:-1], float) + gap)]; z = []
    for v in np.array(y, float) - np.array(h) / 2 - s:   # rows that would overlap move together
        z.append([v, 1])
        while len(z) > 1 and z[-2][0] / z[-2][1] > z[-1][0] / z[-1][1]: v2, n2 = z.pop(); z[-1][0] += v2; z[-1][1] += n2
    last = bot - s[-1] - h[-1]
    if last < top: raise SystemExit(f'{len(h)} labels need {s[-1] + h[-1]:.0f} pixels, there are {bot - top}')
    return np.clip(np.concatenate([[v / n] * n for v, n in z]), top, last) + s


def ink(c):
    """light colours darker, for text on white"""
    return tuple(int(v * 0.72) for v in c) if sum(c) > 380 else tuple(c)


def dot(dr, x, y, c, seen, s=5):
    """point of a label: filled where the part can be seen, open ring where it is hidden"""
    if seen: dr.ellipse([x - s, y - s, x + s, y + s], fill=c, outline=(0, 0, 0))
    else: dr.ellipse([x - s - 3, y - s - 3, x + s + 3, y + s + 3], fill=(255, 255, 255), outline=c, width=3)
