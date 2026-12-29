"""Pictures for the web: views 1920 px wide as JPEG, wiring drawings as PNG, each file at most 1 MiB. MIT.   export.py OUTDIR"""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]; import env
import io,json,shutil
from PIL import Image,ImageDraw,ImageFont
out=sys.argv[1]; LIM=2**20; IMG=env.EL+'/img'; n=0
for d in ('views','wiring'): os.makedirs(f'{out}/{d}',exist_ok=True)
V=[f'OV_v{k}' for k in range(4)]+[f'Z{z}_v{k}' for z in range(1,9) for k in (0,2)]+[f'CL_Z{z}_{k}' for z in range(1,9) for k in (0,1)]
for v in V:
    im=Image.open(f'{IMG}/{v}.jpg').convert('RGB')
    if 'Z5_' in v: ImageDraw.Draw(im).text((14,im.height-60),env.K2LINE,font=ImageFont.truetype(env.CONDB,18),fill=(183,28,28))   # zone Z5 holds the contactor -K2; the book prints the line under the picture
    im=im.resize((1920,round(im.height*1920/im.width)),Image.LANCZOS)
    for q in (88,84,80,74,66):
        b=io.BytesIO(); im.save(b,'JPEG',quality=q,optimize=True)
        if len(b.getvalue())<=LIM: break
    assert len(b.getvalue())<=LIM,v
    open(f'{out}/views/{v}.jpg','wb').write(b.getvalue()); n+=1
S=json.load(open(env.EL+'/split.json'))
W=['CAN','LBB']+[f'W_Z{z}' for z in range(1,9)]+[f'W_{z}_{p}' for z,ps in S.items() for p in ps]
for w in W:
    b=open(f'{IMG}/{w}.png','rb').read()
    if len(b)>LIM:
        q=io.BytesIO(); Image.open(f'{IMG}/{w}.png').convert('RGB').quantize(128,dither=0).save(q,'PNG',optimize=True); b=q.getvalue()
    assert len(b)<=LIM,w
    open(f'{out}/wiring/{w}.png','wb').write(b); n+=1
print(len(V),'views',len(W),'wiring pictures',n)
