"""Electronics layout and connection book as PDF. MIT.   book.py OUT.pdf   (run it twice: the second run takes the page numbers of the contents from the first)"""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]; import env
import re,pickle,csv,collections,math,json
from reg import ZONES,SUBC,SUBN,NOT_MODELLED
import diag
import links
from reportlab.lib.pagesizes import A3, landscape
from reportlab.platypus import BaseDocTemplate,PageTemplate,Frame,Paragraph,Spacer,Table,TableStyle,Image as RLImage,PageBreak,KeepTogether,CondPageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('DV',env.SANS)); pdfmetrics.registerFont(TTFont('DVB',env.SANSB))
from reportlab.lib.fonts import addMapping; addMapping('DV',0,0,'DV'); addMapping('DV',1,0,'DVB')
def S(n,sz,ld=None,**k): return ParagraphStyle(n,fontName='DV',fontSize=sz,leading=ld or sz*1.25,**k)
H1=S('h1',20,25,spaceAfter=7); H2=S('h2',13.5,17,spaceAfter=4,spaceBefore=6); H3=S('h3',10.5,13.5,spaceBefore=3); B=S('b',9.3,12.3); SM=S('sm',7.6,9.6); XS=S('xs',6.5,8.0)
def P(t,st=B):
    t=str(t).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    t=re.sub(r'&lt;(/?(?:b|br/|font(?: color="[^"]*")?))&gt;',r'<\1>',t); return Paragraph(t,st)
W,Hh=landscape(A3); CW=W-24*mm; FH=Hh-26*mm
def tbl(data,cw,fs=SM,hdr='#37474f',colcol=None):
    head=ParagraphStyle(fs.name+'_head',parent=fs,textColor=colors.white)   # the text of the dark head row is white
    d=[[P(c,fs if n else head) if not hasattr(c,'wrap') else c for c in r] for n,r in enumerate(data)]
    t=Table(d,colWidths=cw,repeatRows=1)
    st=[('GRID',(0,0),(-1,-1),0.3,colors.grey),('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor(hdr)),('TEXTCOLOR',(0,0),(-1,0),colors.white),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f3f5f7')])]
    for (r,c,h) in (colcol or []): st.append(('BACKGROUND',(c,r),(c,r),colors.HexColor(h)))
    t.setStyle(TableStyle(st)); return t
def img(p,wm,hm):
    from PIL import Image as PI
    p=env.pic(p); w,h=PI.open(p).size; s=min(wm/w,hm/h); return RLImage(p,w*s,h*s)
DD=pickle.load(open(env.EL+'/data.pkl','rb')); R=DD['R']; BY={d['ref']:d for d in R}
IMG=env.EL+'/img'; REVIEW=open(os.path.dirname(os.path.abspath(__file__))+'/review.md',encoding='utf-8').read()
# joints of the soldered build, counted from the table of the solder audit of this edition
SA={}
for r in csv.DictReader(open(env.WLD+'/solder_audit.csv',encoding='utf-8-sig')):
    m=re.search(r'Joints counted: (\d+)',r['operation']); q=re.search(r'supplier or a contract shop: (\d+)',r['operation']); SA[int(r['ID'][3:])]=(int(m.group(1)),int(q.group(1)) if q else 0)
def J(*ids): return sum(SA[i][0] for i in ids)
JT=sum(v[0] for v in SA.values()); JR=sum(1 for v in SA.values() if v[0]); JO=J(35); JS=sum(v[1] for v in SA.values()); JSR=sum(1 for v in SA.values() if v[1])
GJ=dict(box=J(*range(1,7)),cart=J(*range(21,29)),y32=J(15),rail=J(*range(17,21)),pa3=J(16),arm=J(*range(45,49)),sw=J(12),son=J(40),can1=JO); assert sum(GJ.values())==JT and SA[56][1]==28 and SA[49][1]==2
def cutpos(ink,n,lap=40):
    """n pieces of a picture along one side: the cut lies on a blank line next to the even division, so no block is cut in two; where every line has ink, on the line with the least and with an overlap"""
    L=len(ink); c=[]
    for i in range(1,n):
        m=i*L//n; r=int(0.16*L/n); a,b=max(1,m-r),min(L-1,m+r); k=min(range(a,b),key=lambda y:(max(ink[max(0,y-6):y+7]),abs(y-m))); c.append((k,0 if max(ink[max(0,k-6):k+7])==0 else lap))
    e=[(0,0)]+c+[(L,0)]; return [(e[i][0]-e[i][1],e[i+1][0]+e[i+1][1]) for i in range(n)]
def cutids(q,path,x0,x1,y0,y1,w):
    """part of a picture: a line that comes in over the left or right cut, and whose label is on the other part, gets its cable ID at the cut"""
    from PIL import ImageDraw,ImageFont
    q=q.convert('RGB'); g=ImageDraw.Draw(q); f=ImageFont.truetype(env.SANSB,14); used=[]
    for i,col,lx,P in json.load(open(path[:-4]+'.lines.json')):
        if x0<=lx<x1 or not re.match(r'[CU]\d',i): continue
        for cut,left in ((x0,True),(x1,False)):
            if cut in (0,w) or (max(P[0][0],P[-1][0])<x0+80 if left else min(P[0][0],P[-1][0])>x1-80): continue   # a line that only touches the lap at the cut does not go on
            for (xa,ya),(xb,yb) in zip(P,P[1:]):
                if min(xa,xb)<=cut<max(xa,xb) and y0<=ya<y1:
                    b=g.textbbox((0,0),i,font=f); tw,th=b[2]-b[0],b[3]-b[1]; x=4 if left else q.width-tw-6; y=ya-y0-th-6
                    while any(abs(y-v)<th+3 and l==left for v,l in used): y+=th+3
                    used.append((y,left)); g.rectangle((x-2,y-2,x+tw+2,y+th+2),fill='white'); g.text((x-b[0],y-b[1]),i,font=f,fill=col[:7]); break
    return q
def wimgs(path,title,note):
    from PIL import Image as PI
    im=PI.open(path); w,h=im.size; s=0.108
    nx=max(1,math.ceil(w*s/(CW/mm))); ny=max(1,math.ceil(h*s/((FH-36*mm)/mm)))
    out=[]; k=0
    if nx*ny>1:
        import numpy as np
        d=np.asarray(im.convert('L'))<250; X=cutpos(d.sum(0).tolist(),nx); Y=cutpos(d.sum(1).tolist(),ny)
    else: X,Y=[(0,w)],[(0,h)]
    for y0,y1 in Y:
        for x0,x1 in X:
            k+=1
            p=path
            if nx*ny>1: p=f'{path[:-4]}_t{k}.png'; cutids(im.crop((x0,y0,x1,y1)),path,x0,x1,y0,y1,w).save(p)
            part=f' (part {k} of {nx*ny})' if nx*ny>1 else ''
            out+=[P(title+part,H1),P(note,SM),Spacer(1,2*mm),img(p,CW,FH-36*mm),PageBreak()]
    return out
def far_label(e):
    rs=diag.refs_of(e['farfull'],e['fconfull'])
    return (rs[0]+' '+BY[rs[0]]['tag']+': ' if rs else '')+diag.f13(e['far'])
story=[]
# ---------- cover
story+=[Spacer(1,26*mm),P(f'OpenAMRobot 2.0, hardware {env.ISSUE}, configuration {env.CONF}',S('c0',15,19)),P('Electronics layout and connection book',S('c1',34,42)),Spacer(1,2*mm),P(f'<font color="#b71c1c"><b>{env.COVER}</b></font>',S('c3',15,20)),Spacer(1,4*mm),
P('Where every electronic and electrical part sits, how it is fixed, which connectors it has, which cable lands on each connector and where that cable goes. Soldering status of every part and the answer on custom PCBs.',S('c2',13,17)),Spacer(1,8*mm),
P(f'Basis: A1 assembly model of {env.ISSUE} (28 December 2026), wire list and label list A1 of the same issue, connector and riser table, lift box B wiring paper, host interface map, protection schedule, solder audit of the same issue, owner decisions of 27 and 28 December 2026. Lift position BP000. Cells named "BOM v5.5.2" were read from the electrical BOM 7.17-K v5.5.2 for the first edition of 27 December 2026; the workbook was not available for this edition.',B),Spacer(1,3*mm),
P('PRELIMINARY means: not released for building or wiring; cut lengths and the whole harness are preliminary. The safety chain is shown as the sources give it; nothing in it is designed or changed here. Every value that no source gives is written as "to confirm by the electrical lead" (TBC) or "to confirm on the delivered unit".',B),Spacer(1,3*mm),P(env.FACTS,B),Spacer(1,3*mm),
P('Made by the electronics documents engineer of the design team from the papers of the team: system architect, senior electronics engineer, cable harness engineer, hardware integration engineer, production engineer, quality assurance engineer. Decisions named "electrical lead" are open until the electrical lead gives them. The review chapter is a record: three boards of AI review roles reviewed the first edition of 27 December 2026; no person has reviewed it.',B),Spacer(1,3*mm),P(env.DATE,B),PageBreak()]
TOCK=[('Summary for the owner','Summary for the owner'),('How to read this book','How to read this book'),('Zone map','Zone map'),('CAN topology and terminations','CAN topology and terminations')]+[(f'Zone {z}: {zn}',f'Zone {z}: {zn}') for z,(zn,_) in ZONES.items()]+[('Device cards','Device cards'),('Soldering and custom PCB','Soldering and custom PCB: what we decided and what is left'),('What comes pre-terminated','What comes pre-terminated'),('Safety chain as the wire list','Safety chain as the wire list gives it (shown only)'),('Grounding, 0 V and shields','Grounding, 0 V and shields'),('Lift box B, pin by pin','Lift box B, pin by pin'),('Lift box B, terminal by terminal','Lift box B, terminal by terminal'),('Electronics that the sources name but the model','Electronics and cables not in the model'),('Quality checks','Quality checks'),('Review of the first edition (record)','Review of the first edition (record)'),('Sources','Sources')]
PG={}
if os.path.exists(sys.argv[1]):
    import pymupdf
    _d=pymupdf.open(sys.argv[1])
    for k,_ in TOCK:
        for i,p in enumerate(_d):
            if k in p.get_text() and i>1: PG[k]=i+1; break
    _off=0 if 'Contents' in _d[1].get_text() else 1
    PG={k:v+_off for k,v in PG.items()}
story+=[P('Contents',H1),tbl([['Chapter','Page']]+[[t,str(PG.get(k,''))] for k,t in TOCK],[300*mm,30*mm],fs=B),PageBreak()]
# ---------- summary
nd=len(R); nb=sum(len(d['idx']) for d in R); ncab=len({e['id'] for d in R for e in d['ends']}); nwl=len({r['ID'] for r in diag.WL})
story+=[P('Summary for the owner',H1),
P('<b>Verdict.</b> All electronics of the model are placed and named: '+str(nd)+' devices in 8 zones ('+str(nb)+' model bodies), each with its connectors and the cable IDs that land on it ('+str(ncab)+' of the '+str(nwl)+' cable IDs of the wire list A1; the other '+str(nwl-ncab)+' have no end on a modelled part and stand in a table of their own). The robot can be checked part by part with this book. It is not a build release: pin-outs of most field connectors, the terminal schedule of Architecture E and several fixings are still open, and these are named on every page where they matter.'),Spacer(1,2*mm),
P(f'<b>Soldering.</b> In the soldered build of rev 4.5 our assemblers would make {JT} solder joints per robot (counted from the solder audit of {env.ISSUE}, {JR} rows). Rev 4.6 decides a solderless route for {JT-JO} of them: terminal shield DFR0131 with PTFIX blocks in lift box B ({GJ["box"]}), cable-to-cable connector pairs on the cartridge instead of PCB headers ({GJ["cart"]}), Finder 38.91 module for Y32 ({GJ["y32"]}), DDR-15G-3.3 module for the 3.3 V rail ({GJ["rail"]}), P-CO component plugs for the PA3 divider ({GJ["pa3"]}), factory leads for J-ARM and the arm CAN plug ({GJ["arm"]}), supplier route for the MB1240 sensors ({GJ["son"]}) and the screen switch ({GJ["sw"]}). The last {JO} (two loose 120 Ohm CAN1 ends, SA-035) are open and needed only if the delivered motor driver has no termination; then they go with ferrules into the bus terminal. A second list holds {JS} joints in {JSR} rows that the supplier or a contract shop makes and that are not in the number above: the loose 1 x 7 pin headers of the four CAN boards ({SA[56][1]}, SA-056) and the two lugs of the braking resistor ({SA[49][1]}, SA-049). The Hall pull-ups (SA-005) are fitted only if the Hall outputs are open collector. Target: zero joints made by our assemblers. Most routes are Prototype candidates, some have a status word per aspect (J-LIFT, J-CAN1, J-IO, screen switch); nothing is validated on hardware yet.'),Spacer(1,2*mm),
P('<b>Custom PCB.</b> Not needed for rev 4.6. Every custom board that the earlier design needed is replaced by a bought part: carrier PCBs of the cartridge (cable-to-cable pairs), LM3940 carrier (DDR-15G-3.3), Y32 opto board (Finder module), rework of the IFX007T shield (terminal shield and PTFIX). Two places still have no part and must not become a hand-made board: the junction in the front and rear sensor inserts J-FI / J-RI (SA-043) and the overvoltage cut-off of the PNOZ supply (SA-052: the electrical lead decides whether a part is needed at all; if one is used, it is bought). The team proposal for J-FI / J-RI is bought push-in distribution blocks of the PTFIX family already used in lift box B, part number and fit to be checked on the insert. The answer holds on two conditions: a 17-pole inverted plug exists for J-FS / J-RS (or the fallback of two smaller pairs is accepted), and SA-043 is closed with bought parts. Row SA-053 (custom interface board) belongs to the option B bench robot, not to A1. A small interface board for the NUCLEO-H723ZG headers is the one place where a custom PCB would add reliability later (29 friction-held contacts, SA-030); for rev 4.6 the proposal is latched crimp housings with a printed retainer, and a board is an owner decision for the next cycle.'),Spacer(1,2*mm),
P('<b>Owner rulings applied.</b> Ethernet C106 is the host link between the computer and the base controller (the wire list gives a Cat 5e patch lead, BOM line HOST-ETH on HOLD; the harness proposal proposes industrial Cat 6A). The USB hub sits in the lift-top enclosure; its uplink C40 is one cable whose part is to confirm by the electrical lead. Charging is manual, only through the SB50 inlet. All field buses are CAN, the BMS is read over its CAN port. The four CAN boards are KAmod CAN TJA1051, each on its own carrier CBC-01: three side by side on the cartridge ELP-R, one in lift box A. Compute: Jetson Orin on the J401 carrier (Seeed reComputer Robotics J4011 in the model; D-01 named the Orin NX 8 GB); module and carrier SKU to be confirmed.'),Spacer(1,2*mm),
P('<b>Open points that block wiring, with who decides</b>',H2),
tbl([['Point','Where','Who decides'],
['Terminal schedule of Architecture E and the landing of L-, 0 V 24, C87 to C96','Z5 rear tower, TB1 to TB6','electrical lead'],
['Pin-outs of J-FS, J-RS, J-FI, J-RI, J-IO, J-LIFT, J-CAN1, J-LID, J-5V and the sensor harness SNS-003','Z2, Z3, Z6','electrical lead with the cable harness engineer'],
['Retention of the plug-in leads on the H723 headers (29 contacts) and on the G491 morpho pins CN7-6, CN7-8, CN10-12, CN10-14','Z2, Z7 (SA-030, SA-008)','electronics engineer; measurement of the delivered DFR0131'],
['CAN boards KAmod CAN TJA1051: which boards terminate, SLNT level, supply voltage and its source (at least 100 mA), mating bus plug, short leads to J-CAN1 and J-LIFT','Z2, Z7 (SA-011, SA-032 to SA-034)','electrical lead'],
['Four carriers CBC-01: not printed before the delivered board is measured; the design team then confirms the files or issues a new revision (OP-502); fixing of the IMU board, the WAGO carriers and the SH block (no screw in the model)','Z2, Z7 (SA-011, SA-032 to SA-038)','hardware integration engineer'],
['Junction parts in the sensor inserts J-FI / J-RI, pin 5 link of the TF-Luna','Z3, Z6 (SA-042, SA-043)','cable harness engineer'],
['LED modules: fitted or not, type, supply, connector J-FP','Z3, Z6 (SA-044)','owner'],
['24 V source of the DDR-15G-3.3 (C102) and of the PNOZ overvoltage cut-off F13','Z1, Z5','electrical lead'],
['CAN end termination at the motor driver (BMS: internal 120 Ohm per schematic v2)','Z4','electrical lead, on the delivered unit'],
['USB 3 uplink C40: one cable without a coupler, part not named','Z1 to Z8','electrical lead'],
['Which CA4-10 block of K2 takes C69 / C78 and C92 / C94','Z5','electrical lead (safety, flag only)'],
['PNOZ supply: F13 PNOZ-OV (schematic v2) or PNOZ-CF fuse 6 A gG (input of 24 Dec), OP-478','Z5','electrical lead (safety, flag only)'],
['Charge inlet live with QS1 off: intended or not (OP-227), label text (OP-481); charge path HOLD','Z6, Z1','electrical lead and owner'],
['Grounding: battery negative bond, 0 V star point, converter 0 V ties, shield ends (bonding paper, ten decisions)','all zones','electrical lead'],
 ['CAN shields: at the compute end only (bonding paper, AI review role) or at both ends where a chassis clamp is within 50 mm (harness design proposal, first edition); no choice made','Z1, Z2, Z4, Z5, Z7','electrical lead'],
['RESET contact C39 to J-IO (not in schematic v2); arm CAN path C45 / C46 against U11 on the hub','Z3, Z8','electrical lead'],
['C68 feed of -T1 "not for build"; precharge of K1 / K2 not designed; riser connectors X-1; fan C33 route','Z1, Z4, Z5','electrical lead'],
['Splice list of the harness (SA-051), WAGO 221-612 arm feed splices (SA-046), H723 pin register page','harness, Z2','cable harness engineer, electronics engineer']],[170*mm,70*mm,156*mm]),PageBreak()]
# ---------- legend
story+=[P('How to read this book',H1),P('Every part has a book reference E### (first digit = zone). The second field is the schematic designation or connector name where one exists (for example -Q16, -K1, J-FS). Pictures label each part with its reference and, on the second line, the cable IDs that land on it. Cables are not drawn; their routes are in the harness design proposal. Each zone has two clean views (electronics and cables only, chassis hidden, cable IDs on the cables), two views in the chassis, a device table, a connector table and a wiring diagram terminal by terminal; every part then has a detail card.'),Spacer(1,3*mm)]
story.append(tbl([['Colour','Subsystem']]+[[f'<font color="{c}"><b>{"■"*6}</b></font>',SUBN[k]] for k,c in SUBC.items()],[40*mm,200*mm]))
story+=[Spacer(1,3*mm),P('Status words (the only ones used): Verified design, Implemented change, Prototype candidate, Awaiting physical validation, Production-approved. Nothing in this book is Production-approved. Terms of the sources also used: "open (SA-0xx)" = no decided route, row of the solder audit; "word per aspect" = the audit gives a status per aspect; "HOLD", "OPEN X-1" = items of the open points register. "no status word in the sources" = no paper gives this part a status.'),Spacer(1,3*mm),
P('Cable classes in the diagrams: power positive red, power negative black, safety circuit orange, CAN dark yellow, USB blue, signal purple. A dashed box in a zone diagram is a part of another zone; a note shape is a far end that is not a modelled part.'),Spacer(1,3*mm)]
zrows=[['Zone','Name','Devices','Model bodies','Cable IDs']]
for z,(zn,_) in ZONES.items():
    ds=[d for d in R if d['zone']==z]; zrows.append([z,zn,str(len(ds)),str(sum(len(d['idx']) for d in ds)),str(len({e['id'] for d in ds for e in d['ends']}))])
story+=[tbl(zrows,[20*mm,180*mm,30*mm,30*mm,30*mm]),PageBreak()]
for k in range(0,4,2):
    story+=[P('Zone map' if k==0 else 'Zone map (continued)',H2),Table([[img(f'{IMG}/OV_v{k}.jpg',CW/2-3*mm,FH-20*mm),img(f'{IMG}/OV_v{k+1}.jpg',CW/2-3*mm,FH-20*mm)]],colWidths=[CW/2,CW/2]),PageBreak()]
story+=[P('CAN topology and terminations',H1),P('The check of the termination per bus is done only in the dead state that the electrical lead has named in writing (OP-98).'),Spacer(1,2*mm),img(f'{IMG}/CAN.png',CW,120*mm),Spacer(1,4*mm),
P('Host link: Ethernet C106 from RJ45 no. 1 of the computer to RJ45 CN14 of the NUCLEO-H723ZG (owner ruling; wire list: Cat 5e patch lead, BOM HOST-ETH on HOLD). USB: C26 base camera, C42 LiDAR adapter, C40 uplink to the hub in the lift-top enclosure; on the hub: head camera (U08), chest camera (U02), wrist cameras (U09, U10). Row U11 (arm USB to CAN FD adapters on the hub) collides with the direct arm CAN C45 / C46: the electrical lead decides. CAN boards: KAmod CAN TJA1051 (maker page: https://wiki.kamamilabs.com/index.php?title=KAmod_CAN_TJA1051), 120 Ohm by the switch "TERM ON/OFF" of the board; which of the four boards terminate is to confirm by the electrical lead.'),PageBreak()]
# ---------- zones
def dev_table(ds):
    rows=[['Ref','Designation, part','Function','Mounting','Supply and bus','Soldering','Status']]
    for d in ds:
        rows.append([f'<b>{d["ref"]}</b>',f'<b>{d["tag"]}</b> {d["name"]}<br/>{d["part"]}',d['func'],d['mount'],(d['supply']+('<br/>' if d['supply'] and d['bus'] else '')+d['bus']) or '-',d['solder'],d['status']+(f'<br/><font color="#b71c1c"><b>{d["warn"]}</b></font>' if d.get('warn') else '')])
    return tbl(rows,[16*mm,78*mm,72*mm,56*mm,66*mm,60*mm,48*mm],fs=XS)
tbc=lambda s:s.replace('to confirm by the electrical lead','TBC (electrical lead)').replace('to confirm on the delivered unit','TBC (delivered unit)')
def k2w(c): return '<br/><font color="#b71c1c"><b>do not wire from this table</b></font>' if (re.sub('<.*?>','',c).split() or [''])[0] in diag.K2C else ''   # cables on the auxiliary contacts of -K2
def con_rows(d):
    out=[]
    for e in d['ends']:

        st=e['st']+(' (same conductor as the C11 positive, X-5)' if e['id']=='C13' else '')
        if e['id'] in diag.K2C: st='<font color="#b71c1c"><b>do not wire from this table: K2 aux block to designate</b></font> '+st
        out.append([e['con'] or '-',e['pin'] or '-',f'<b>{e["cid"]}</b>',e['typ'],e.get('term','') or '-',far_label(e)+(lambda f:' / '+f if f else '')(tbc(diag.farcon(e))),e['cls']+(' / SAFETY' if e.get('safe') else ''),st])
    for c in d['extra']: out.append([c[0],'-','<b>'+c[1]+'</b>','-','-',c[2],'',c[3] or ''])
    return out
def con_table(ds):
    rows=[['Ref','Own connector or terminal','Pin','Cable','Type','Termination (wire list)','Far end: part and connector','Class','State in the wire list']]
    for d in ds:
        cr=con_rows(d)
        if not cr: rows.append([f'<b>{d["ref"]} {d["tag"]}</b>','no cable row in the wire list A1','','','','','','',''])
        for k,r in enumerate(cr): rows.append([f'<b>{d["ref"]} {d["tag"]}</b>' if k==0 else '']+r)
    return tbl(rows,[24*mm,46*mm,34*mm,28*mm,36*mm,70*mm,78*mm,28*mm,52*mm],fs=XS)
from reportlab.platypus.flowables import Flowable
SPL=json.load(open(env.EL+'/split.json'))
for z,(zn,_) in ZONES.items():
    ds=[d for d in R if d['zone']==z]
    story.append(P(f'Zone {z}: {zn}',H2))
    for f in (f'CL_{z}_0',f'CL_{z}_1',f'{z}_v0',f'{z}_v2'):
        story+=[img(f'{IMG}/{f}.jpg',CW,FH-(20 if z=='Z5' else 14)*mm)]+([P('<font color="#b71c1c"><b>'+env.K2LINE.replace('. The','.</b></font> The'),SM)] if z=='Z5' else [])+[PageBreak()]   # zone Z5 holds the contactor -K2
    story+=[P(f'Zone {z}: {zn}. Devices',H1),dev_table(ds),PageBreak(),P(f'Zone {z}: connector table',H1),P('One row per cable end that lands on the part (wire list A1, sections shown as C09 (2 of 3)); a cable whose end names two devices has one row for each, with the contacts of that device only. Rows whose pin column shows "-" and whose last column names a paper or an audit row come from the package papers, not from the wire list.',SM),Spacer(1,2*mm)]+[P('<font color="#b71c1c"><b>'+d['ref']+' '+d['tag']+': '+d['warn']+'</b></font>',SM) for d in ds if d.get('warn')]+[Spacer(1,2*mm),con_table(ds),PageBreak(),
           ]
    WN='Each part is a block with its connectors and terminals as rows; each line runs from terminal to terminal with the cable ID, its type and the termination at both ends (wire list A1). Bold line: safety circuit mark of the wire list (build only after written confirmation of the electrical lead). Dashed grey: short internal leads named in the package papers. Pale block: part of another zone. Grey note: far end that is not a modelled part.'
    if SPL.get(z):
        NM={'P':'power','S':'safety, CAN, USB and signal','S1':'CAN and USB','S2':'safety and signal'}
        for suf in SPL[z]: story+=wimgs(f'{IMG}/W_{z}_{suf}.png',f'Zone {z}: wiring diagram, {NM[suf]} (terminal by terminal)',WN)
    else: story+=wimgs(f'{IMG}/W_{z}.png',f'Zone {z}: wiring diagram, terminal by terminal',WN)
# ---------- cards
story+=[P('Device cards',H1),P('One card per part: the part on its own with its neighbours in grey, its data, its connectors and what to check on the robot. Order: zone, then reference.'),
P('Rule for every line "Check on the robot": work on screws, terminals, plugs and covers is done only in the dead state that the electrical lead has named in writing (OP-98). Treat these cables as live also with key switch -QS1 open and fuse F0 out: C00, C01, C02, C04a, C04b, C11, C13, C99 and the balance harness in U29 (its cell side stays live after any disconnect of the main path). A check that needs supply is done only by the steps of OAMR2-DOC-030, after the hold points before them are met.'),Spacer(1,3*mm)]
cards=[d for d in R if d['lo'] is not None]
nobody=[d for d in R if d['lo'] is None]
for d in cards:
    cr=con_rows(d)
    rows=[['Connector or terminal','Cable, termination','Far end']]+[[r[0]+(' / '+r[1] if r[1] not in ('-','') else ''),r[2]+' '+r[3]+('<br/>'+r[4] if r[4] not in ('-','') else ''),r[5]+k2w(r[2])] for r in cr][:14]
    if len(cr)>14: rows.append(['...',f'{len(cr)-14} more rows','see the zone connector table'])
    info=[P(f'<b>{d["ref"]}  {d["tag"]}</b>  {d["name"]}',H3)]+([P(f'<font color="#b71c1c"><b>{d["warn"]}</b></font>',SM)] if d.get('warn') else [])+[P(f'<b>Part:</b> {d["part"]}',SM),P(f'<b>Function:</b> {d["func"]}',SM),P(f'<b>Mounting:</b> {d["mount"]}',SM),
          P(f'<b>Supply / bus:</b> {(d["supply"]+" "+d["bus"]).strip() or "-"}',SM),P(f'<b>Soldering:</b> {d["solder"]}',SM),P(f'<b>Status:</b> {d["status"]}',SM),
          P(f'<b>Check on the robot (rule on the first page of the device cards):</b> {d["check"] or "seat, fixing, label, every conductor under its clamp and labelled (labelling standard rev 4.6)"}',SM),Spacer(1,1.5*mm),
          tbl(rows if len(rows)>1 else [['Connector or terminal','Cable','Far end'],['no cable row in the wire list A1','','']],[52*mm,40*mm,98*mm],fs=XS)]
    t=Table([[img(f'{IMG}/card_{d["ref"]}.jpg',200*mm,128*mm),info]],colWidths=[204*mm,192*mm])
    t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),0.5,colors.HexColor('#90a4ae'))]))
    story+=[CondPageBreak(134*mm),t,Spacer(1,3*mm)]
for d in nobody:
    cr=con_rows(d)
    rows=[['Connector or terminal','Cable, termination','Far end']]+[[r[0],r[2]+' '+r[3]+('<br/>'+r[4] if r[4] not in ('-','') else ''),r[5]+k2w(r[2])] for r in cr]
    story+=[CondPageBreak(60*mm),P(f'<b>{d["ref"]}  {d["tag"]}</b>  {d["name"]} (no body in the model)',H3),P(f'<b>Part:</b> {d["part"]}. <b>Function:</b> {d["func"]}. <b>Mounting:</b> {d["mount"]}. <b>Soldering:</b> {d["solder"]}. <b>Status:</b> {d["status"]}',SM),tbl(rows,[90*mm,120*mm,186*mm],fs=XS),Spacer(1,3*mm)]
story.append(PageBreak())
# ---------- solderless
G=[['Group','Joints in the soldered build','Solderless route of rev 4.6','Audit rows','Status'],
['Lift box B network: dividers, six pull-downs, A4 node, two BAT85, Hall pull-ups (SA-005 only if the Hall outputs are open collector)',GJ['box'],'DFRobot DFR0131 terminal shield between G491 and IFX007T; parts on PTFIX 6X1,5 blocks BK, RD, GY; proto area never used','SA-001 to SA-006','Prototype candidate'],
['Cartridge connectors J-PWR-L, J-RS, J-FS, J-LIFT, J-CAN1, J-IO, J-LID, J-5V (PCB headers)',GJ['cart'],'cable-to-cable pairs with screw termination (Phoenix MC / MSTB with inverted plug); carrier PCBs fall away (SA-029); 17-pole inverted plug for J-FS / J-RS not confirmed','SA-021 to SA-028','Prototype candidate (J-PWR-L, J-RS, J-FS, J-LID, J-5V); word per aspect (J-LIFT, J-CAN1, J-IO); holding points open'],
['Y32 status opto board',GJ['y32'],'Finder 38.91.7.024.9024 module, 2.2 kOhm pull-up in P-CO on PT 2,5-TG','SA-015','Prototype candidate'],
['3.3 V rail LM3940, two capacitors, carrier PCB',GJ['rail'],'Mean Well DDR-15G-3.3 DIN module','SA-017 to SA-020','Prototype candidate; 24 V source open'],
['PA3 divider',GJ['pa3'],'two resistors in P-CO on PT 2,5-TG','SA-016','Prototype candidate'],
['J-ARM XT30(2+2) plugs and arm L CAN plug at the computer',GJ['arm'],'factory-terminated leads','SA-045 to SA-048','Prototype candidate'],
['Screen switch Pololu 2812',GJ['sw'],'terminals soldered by a contract shop, or the DFR0457 sample','SA-012','word per aspect; seat open'],
['Ultrasonic MB1240, four sensors',GJ['son'],'factory cable option or supplier soldering','SA-040','Prototype candidate'],
['CAN1 loose 120 Ohm ends (only if the delivered motor driver has no termination)',GJ['can1'],'with ferrules into the bus terminal or a component plug (no decided route yet)','SA-035','open'],
['<b>Total</b>',f'<b>{JT}</b>',f'<b>{JT-JO} with a decided route, {JO} open (SA-035)</b>; the audit counts 8 joints in 2 conditional rows (SA-005, SA-035)',f'{JR} rows',''],
['Second list, not in the total: joints made by the supplier or a contract shop',JS,f'1 x 7 pin headers of the four CAN boards KAmod CAN TJA1051, supplied loose: {SA[56][1]} (7 per board); two lugs of the braking resistor HS100: {SA[49][1]}','SA-056, SA-049','SA-056 open: another route may be named by the electrical lead; SA-049 Implemented change'],]
G=[[str(c) for c in r] for r in G]
story+=[P('Soldering and custom PCB: what we decided and what is left',H1),
P(f'Joint numbers of this edition: {env.ISSUE}, configuration {env.CONF}, counted by the script from the table of the solder audit of the same issue (11_QA/Solder_audit_rev4.6.md, {len(SA)} rows). Rule of the owner (20 December 2026): nobody solders in assembly or service. A part with no solderless option is bought pre-terminated or soldered by the supplier or a contract shop.'),Spacer(1,2*mm),
tbl(G,[110*mm,30*mm,150*mm,34*mm,72*mm],fs=SM),Spacer(1,4*mm),
P('Where soldering could come back (open rows that the build must close before wiring)',H2),
tbl([['Row','Item','Risk','Proposal of this book (Prototype candidate unless stated)'],
['SA-008, SA-009','G491 morpho pins CN7-6, CN7-8 (logic supply of C24), CN10-12, CN10-14 (CAN of LB-12), Hall inputs','friction-held leads; a pin one off puts 5 V on a signal','latched crimp housings 1 x 2 (landing M1 of the lift box B paper), decided after the delivered DFR0131 is measured (does it cover the four pins)'],
['SA-011, SA-032 to SA-034','fixing of the four CAN boards KAmod CAN TJA1051 on the carriers CBC-01','board loose on its wires; a carrier printed before the board is measured','CBC-01 is not printed before the delivered board is measured; the design team then confirms the files or issues a new revision (OP-502)'],
['SA-056','1 x 7 pin header of the four CAN boards (supplied loose)',f'soldering of 7 pins per board, {SA[56][1]} per robot','fitted by the supplier or a contract shop, or another route named by the electrical lead; the bus side is a pluggable Phoenix MC 3.81 plug'],
['SA-030, SA-031','NUCLEO-H723ZG: 29 contacts on 2.54 mm headers, solder bridges list','lost CAN, IMU or sensor after service','latched crimp housings with a printed retainer over the headers; list of solder bridges as shipped from the ST user manual (no change). Custom interface board: owner decision for the next cycle'],
['SA-037','IMU SPI lead CTL-012','pin list not released','crimp housing lead, pin list by the electronics engineer'],
['SA-039','LiDAR adapter aux 5 V input (C38)','solder pads possible on the kit board','check the delivered kit; if no connector, the supplier fits one'],
['SA-041, SA-042, SA-043','sensor harness SNS-003, TF-Luna pin 5 link, insert junctions J-FI / J-RI','hand-made split board or splices in the insert','bought push-in distribution blocks in the insert (PTFIX family), pin 5 link on a block pole; part number and fit to check on SNS-F01 / SNS-R01'],
['SA-044','LED modules','unknown type','owner: fitted or not; if fitted, a module with a bought lead and connector'],
['SA-050','brake lead in-line joint, only if a lead is too short','undefined joint in a brake lead','listed only (brake circuit): electrical lead decides on delivery'],
['SA-052','overvoltage cut-off of the PNOZ supply','hand-built Zener and SCR board','listed only (safety circuit): the electrical lead decides whether a part is needed (input of 24 Dec: PNOZ-OV not fitted, OP-478); if a part is used, it is bought'],
['SA-053','B-IO interface of option B','custom board','option B bench robot only, not A1'],
],[36*mm,104*mm,90*mm,166*mm],fs=SM),Spacer(1,3*mm),
P(f'<b>Answer.</b> Yes, rev 4.6 removes soldering from our own assembly by design: of {JT} joints, {JT-JO} have a decided solderless or supplier route and {JO} (SA-035) are needed only if the motor driver has no termination, with a ferrule route proposed. It is not proven yet: the routes are Prototype candidates or carry a word per aspect until the bench gates pass, and the open rows above can bring a joint back if they are closed badly. No custom PCB is needed for rev 4.6, on the two conditions named in the summary (17-pole inverted plug or its fallback; SA-043 closed with bought parts).'),Spacer(1,4*mm),
P('What comes pre-terminated (bought with its connector fitted)',H2),
tbl([['Lead','Comes with','Other end made by'],['C04a, C04b BMS leads','Daly BMS (4 AWG)','team: lug at the tray and the stud bar (lug size open, OP-342)'],['C71 BMS CAN lead','Daly, GH1.25 5-pin, 26 AWG, 300 mm','team: joint to C105 (type open)'],['C73 computer lead','computer (XT30 to 5525)','team: 5525 end cut off, ferrules into J-PWR-L'],['C26, C42 USB','bought moulded leads','bought (both ends)'],['C40 USB 3 uplink of the hub','one bought cable without a coupler, part to confirm by the electrical lead','bought (both ends)'],['CAN boards KAmod CAN TJA1051','bus side: 3-pin Phoenix MC 3.81 connector on the board; logic header loose','supplier or contract shop fits the header (SA-056); mating bus plug: to confirm by the electrical lead'],['C41 LiDAR lead','RPLIDAR S3 kit','plugs into NAV-003'],['C106 Ethernet','bought patch lead','bought (both ends)'],['C53 head light','SICK DOL-0804-G02MRN (M8 4-pin)','team: ferrules at the IFX007T W terminal (not to wire yet)'],['J-ARM-L, J-ARM-R and the arm L CAN plug','factory-terminated XT30(2+2) leads','team: WAGO 221-612 joint to the 6 mm2 chain cores (place open)'],['Hub motor phase, Hall and brake leads','ZLTECH motor','plug into the ZLAC; brake lead joint only if too short (SA-050)'],['MB1240 sensor leads','factory cable option or supplier soldering','team: SNS-003 drop at the insert junction'],['TF-Luna lead','Benewake (delivered lead)','team: insert junction, pin 5 link (SA-042)']],[110*mm,130*mm,156*mm]),PageBreak()]
# ---------- safety chain
SR=[r for r in diag.WL if diag.cl(r['Safety circuit mark']) or diag.cl(r['Class'])=='safety circuit']
story+=[P('Safety chain as the wire list gives it (shown only)',H1),P('<font color="#b71c1c"><b>Shown as in the wire list A1 and schematic v2, decided by the electrical lead. Not a design and not a wiring instruction: no row is changed, interpreted or completed here. Do not wire from this page.</b></font> -F13 in the PNOZ supply (C88, C89): not fitted by the input of 24 Dec 2026; two states, OP-478.'),Spacer(1,2*mm),
tbl([['Cable','Function','From','To','Type','Mark in the wire list']]+[[f'<b>{r["ID"]}</b> {diag.cl(r["Section"])}'+k2w(r['ID']),diag.cl(r['Function'])+(' <font color="#b71c1c"><b>(-F13: not fitted by the input of 24 Dec 2026; two states, OP-478)</b></font>' if '-F13' in r['From device']+r['To device'] else ''),' / '.join(x for x in (diag.cl(r['From device']),diag.cl(r['From connector']),diag.cl(r['From pin'])) if x),' / '.join(x for x in (diag.cl(r['To device']),diag.cl(r['To connector']),diag.cl(r['To pin'])) if x),diag.cl(r['Gauge or type']),diag.cl(r['Safety circuit mark']) or diag.cl(r['Class'])] for r in SR],[20*mm,82*mm,96*mm,96*mm,40*mm,62*mm],fs=XS),PageBreak()]
# ---------- grounding
story+=[P('Grounding, 0 V and shields',H1),P('Nothing in this chapter is decided. The bonding paper of the package (12_Electrical_drafts/Bonding_and_0V_question_rev24_DRAFT.md) lists what is isolated today and the decisions of the electrical lead. The book shows them so that the open state is visible at the parts.'),Spacer(1,2*mm),
P('State today (bonding paper, section 1)',H2),tbl([['Item','State'],['Battery negative to chassis','not stated in any document: no bond, no bonding point, no FG wire'],['Arms','fed from the battery bus through K1, K2 and their breakers; arm 0 V is the battery negative'],['RSD-60G-5 and SD-50B-24','isolated converters (value not quoted): their output 0 V has no stated reference'],['Compute','reComputer on the printed carrier CAR-01 (PETG): no defined chassis contact'],['Sheet parts','powder coated; a masked rivet nut thread is not a bond'],['Upper body','no bonding conductor in the energy chain'],['Accidental reference paths','USB cable shields; the LiDAR adapter joins the compute ground to the 0 V of the 5 V rail through C38'],['DDR-15G-3.3','0 V bonded to logic GND at one point (wire list C103)'],['CAN boards KAmod CAN TJA1051','not isolated; reference to the Daly ISO_GND pin TBC']],[90*mm,306*mm]),Spacer(1,3*mm),
P('Decisions of the electrical lead (bonding paper, section 2), all open',H2),tbl([['No.','Decision']]+[[str(i+1),t] for i,t in enumerate(['Battery negative: floating, one bond to the chassis, or bond through an impedance','Where is the 0 V star point','For each converter (RSD-60G-5, SD-50B-24): is the output negative tied to the star point, with which conductor','Arm CAN reference (B1 only)','FG terminals of the converters: wired to which bond point','Which coated sheet parts get a bare bond spot or a stud','Bonding conductor to the upper body through the chain: yes or no, cross section','Shield ends: CAN, USB at panel couplers, sensor cables (stop cable shields: the electrical lead)','Bond resistance limit and where it is recorded (QA-EL-01)','Is the bond link removable for the insulation test QA-EL-01'])],[16*mm,380*mm]),Spacer(1,3*mm),
P('Recommendation of the AI review role in the bonding paper (section 4), not a decision',H2),P('One bolted, labelled and removable bond from the negative stud bar to the chassis; one 0 V star point at the negative stud bar with each converter output negative on its own conductor; bare bond spots or studs on the coated sheet parts that carry electrical parts; a green-yellow chain-rated bonding conductor of 4 to 6 mm2 to the upper body; FG terminals to the nearest bond point; shields: CAN at the compute end only, USB shields not cut, sensor cable shields C29f / C29r at the cartridge end only; acceptance at most 0.1 Ohm to the star stud (estimate of the AI review role).'),Spacer(1,3*mm),
 P('Open question for the electrical lead: CAN shields at one end or at both ends',H2),P('Two papers name different rules. Bonding_and_0V_question_rev24_DRAFT.md, section 4 (recommendation of its AI review role): the compute end only. Harness design proposal, first edition, section 1: both ends where a chassis clamp is within 50 mm, otherwise the base end only. This book makes no choice.'),PageBreak()]
# ---------- lift box B pins
LB=[['Signal','Arduino pin','G491 pin','DFR0131 terminal','Part','Other end'],
['INH U','D6 (CN9-7)','PB10','JP4-7 D6','RP1 4.7 kOhm','GND JP5-7'],['INH V','D5 (CN9-6)','PB4','JP4-6 D5','RP2 4.7 kOhm','GND JP2-4'],['INH W','D3 (CN9-4)','PB3','JP4-4 D3','RP3 4.7 kOhm','GND JP2-5'],
['IN U','D11 (CN5-4)','PA7','JP5-4 D11','RP4 4.7 kOhm','GND terminal or BK3 / BK2 (alternatives A, B, C)'],['IN V','D10 (CN5-3)','PB6','JP5-3 D10','RP5 4.7 kOhm','as IN U'],['IN W','D9 (CN5-2)','PC7','JP5-2 D9','RP6 4.7 kOhm','as IN U'],
['A0 supply sense','A0 (CN8-1)','PA0','JP1-1','RT0 6.49 kOhm 1 %','BK1 pole 2'],['A1 phase W','A1 (CN8-2)','PA1','JP1-2','RT1 6.49 kOhm','BK1 pole 3'],['A2 phase V','A2 (CN8-3)','PA4','JP1-3','RT2 6.49 kOhm','BK1 pole 4'],['A3 phase U','A3 (CN8-4)','PB0','JP1-4','RT3 6.49 kOhm','BK1 pole 5'],
['A4 current sense','A4 (CN8-5)','PC1 (SB35 on, PB9 off as shipped)','JP1-5','W2 wire','GY pole 1; GY: RS4 1 kOhm to BK1-6, DC1 BAT85 to RD-2, DC2 BAT85 to BK2-2'],['A5 filtered','A5 (CN8-6)','PC0','JP1-6','none','empty'],
['3.3 V block RD','-','-','JP2-2 3V3','W1 wire','RD pole 1; RH1, RH2 10 kOhm Hall pull-ups (conditional)'],['Lift supply C16','-','-','IFX007T J3 VBAT and GND','2 x 2.5 mm2','-Q20 load side'],['Motor C75','-','-','IFX007T U, V','actuator lead','DOLD Hexalift'],['Head light C53','-','-','IFX007T W','SICK DOL-0804-G02MRN','AUX-001 M8 4-pin'],
['CAN3 and logic supply','-','PA11, PA12; E5V, GND','morpho CN10-14, CN10-12; CN7-6, CN7-8','LB-12, C24','landing open (SA-008)']]
story+=[P('Lift box B, pin by pin (from the lift box B wiring paper, section 1)',H1),tbl(LB,[42*mm,32*mm,58*mm,56*mm,48*mm,160*mm],fs=SM),Spacer(1,3*mm),
PageBreak(),P('Lift box B, terminal by terminal',H1),img(f'{IMG}/LBB.png',CW,FH-20*mm),Spacer(1,2*mm),P('Bench gates of the lift box B paper apply before any power: DFR0131 fit and stacking, continuity of every pin to its block, all six bridge inputs low through reset and debug halt, A4 / A5 transients on the scope, solder bridges as shipped, controlled lift test.',SM),PageBreak()]
# ---------- not modelled + QA
story+=[P('Electronics that the sources name but the model does not show',H1),tbl([['Item','Cables','Note']]+[list(x) for x in NOT_MODELLED],[110*mm,120*mm,166*mm]),Spacer(1,5*mm)]
NOL=[r for r in diag.WL if r['ID'] in DD['nol']]
story+=[P('Cables of the wire list with no end on a modelled part',H2),tbl([['Cable','Function','From','To','Type','State in the wire list']]+[[f'<b>{r["ID"]}</b>',diag.cl(r['Function']),diag.cl(r['From device'])+' / '+(diag.cl(r['From connector']) or '-'),diag.cl(r['To device'])+' / '+(diag.cl(r['To connector']) or '-'),diag.cl(r['Gauge or type']) or '-',diag.cl(r['Status']) or '-'] for r in NOL],[20*mm,96*mm,90*mm,90*mm,50*mm,50*mm],fs=XS),Spacer(1,5*mm)]
TWO=sorted({r['ID'] for r in diag.WL for s in ('From device','To device') if links.names_two(diag.cl(r[s]))},key=lambda x:(x[0],int(re.sub(r'\D','',x)))); nol=DD['nol']; left=DD['left']; allid={r['ID'] for r in diag.WL}; land={e['id'] for d in R for e in d['ends']}
qa=[['Check','Result'],
['1. Every electronic body of the model in exactly one device (keyword search on the body names, script)','%d devices, %d bodies; bodies in two devices: %d; electronic bodies in no device: %s'%(nd,nb,len(DD['dup']),', '.join(k for k in left if not re.search('Axle|End clamp|bracket',k)) or 'none (only axle nuts, washers and one end clamp, which are mechanical)')],
['2. Every cable ID of the wire list A1 is in a table of this book, and no other cable ID','%d rows, %d cable IDs in the wire list; %d land on modelled parts and stand in the zone tables, %d stand in the table "no end on a modelled part" (%s); cable IDs in the tables that the wire list does not hold: %s'%(len(diag.WL),len(allid),len(land),len(nol),', '.join(nol),', '.join(sorted((land|set(nol))-allid)) or 'none')],
['3. Labels in the pictures match the connector tables','method only: labels and tables come from the same registry and wire list; not checked separately'],
['4. Part names against BOM v5.5.2','not checked line by line; the workbook was not available for this edition. Differences found for the first edition: cable IDs C45 / C46; LM3940 (v5.5.2) against DDR-15G-3.3 (solderless decision; solderless parts exist only in the eBOM v5.6 proposal); lift actuator -MFF24 (v5.5.2) against -OFF24 (v5.6); C37 4 x 1.5 (BOM) against 2 x 1.5 (wire list); C106 on the Not to buy sheet'],
['5. Owner rulings','host link Ethernet C106; every field bus CAN; manual charging only; USB hub in Z8; four CAN boards KAmod CAN TJA1051 on carriers CBC-01'],
['6. Visual check','zone pages, wiring pictures and the first page looked at as pictures by the AI role that made this edition (no person has reviewed it); the check by a second role is not part of this document'],['7. Wire and connector types','the wire list holds more than 5 power and 4 signal types; the limit is applied in the harness design proposal (P1 to P5, S1 to S4)'],['8. Cable ends that name two devices',f'{len(TWO)} cables of the wire list ({", ".join(TWO)}): every device is printed with its own contacts only, in the words of the row and of its note']]
story+=[P('Quality checks',H2),tbl(qa,[110*mm,286*mm]),PageBreak()]
if REVIEW:
    story.append(P('Review of the first edition (record)',H1))
    for ln in REVIEW.split('\n'):
        if ln.startswith('## '): story.append(P(ln[3:],H2))
        elif ln.startswith('- '): story.append(P('• '+ln[2:],B))
        elif ln.strip(): story.append(P(ln,B))
    story.append(PageBreak())
story+=[P('Sources',H1)]+[P('• '+t,B) for t in [f'A1 assembly model of {env.ISSUE} (STEP of the package), read through its dump of {len(json.load(open(env.REND+"/A1.json"))) and json.load(open(env.REND+"/A1.json"))["bodies"]} bodies, tessellated; SHA-256 of the body index starts {json.load(open(env.REND+"/A1.json"))["index_sha256"][:16]}',
f'Wire list and label list A1 of {env.ISSUE} ({len(diag.WL)} rows, {len(allid)} cable IDs)','12_Electrical_drafts of the package: Connector_and_riser_table_rev24_DRAFT, Host_interface_map_rev24_DRAFT, Lift_box_B_wiring_and_analysis_rev4.6, Lift_box_B_mechanics_rev4.6, Harness_replacements_rev4.6, Protection_schedule_rev4.6_DRAFT, Electrical_open_points_rev24_DRAFT, Bonding_and_0V_question_rev24_DRAFT',f'11_QA: solder audit of {env.ISSUE}','06_BOM: mechanical BOM (fasteners) and eBOM v5.6 proposal','Electrical BOM 7.17-K v5.5.2 of the electrical lead (19 December 2026), as read for the first edition; the workbook was not available for this edition','Owner decisions of 20, 27 and 28 December 2026','CAN boards: maker page https://wiki.kamamilabs.com/index.php?title=KAmod_CAN_TJA1051, read on 28 December 2026',f'Harness design proposal {env.ISSUE} {env.CONF}','The scripts that make this book are published with it (folder sources, MIT license)']]
def deco(cv,doc):
    cv.saveState(); cv.setFont('DV',7.5); cv.setFillColor(colors.HexColor('#b71c1c'))
    cv.setFont('DVB',8); cv.drawString(12*mm,Hh-7.5*mm,env.STATUS); cv.setFont('DV',7.5)
    cv.drawRightString(W-12*mm,Hh-7.5*mm,'Safety chain shown as in the sources, decided by the electrical lead.')
    cv.setFillColor(colors.black); cv.drawString(12*mm,8*mm,f'OpenAMRobot 2.0, electronics layout and connection book, {env.ISSUE}, {env.CONF}, {env.DATE}'); cv.drawRightString(W-12*mm,8*mm,f'page {doc.page}'); cv.restoreState()
doc=BaseDocTemplate(sys.argv[1],pagesize=landscape(A3),leftMargin=12*mm,rightMargin=12*mm,topMargin=10*mm,bottomMargin=14*mm,title=f'OpenAMRobot 2.0 {env.ISSUE} {env.CONF}: electronics layout and connection book, PRELIMINARY',author=env.AUTHOR,subject=env.STATUS)
doc.addPageTemplates([PageTemplate(frames=[Frame(12*mm,14*mm,W-24*mm,Hh-24*mm,id='f')],onPage=deco)])
doc.build(story); print('ok')
