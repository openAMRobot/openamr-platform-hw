"""Rows of the harness proposal: assembly, cable type, terminations and cut length of every wire list row. MIT.
The cut length is the cell of the wire list (computed there by the cut rule of this proposal, PRELIMINARY); nothing is computed again here."""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]; import env
import csv,re,io,math,collections
from links import links,STUD
WL=list(csv.DictReader(open(env.WLD+'/A1.csv',encoding='utf-8-sig')))
L=open(env.WLD+'/Cable_route_list.csv',encoding='utf-8-sig').read().split('\n')
RL={x['Cable']:x for x in csv.DictReader(io.StringIO('\n'.join(L[2:])),delimiter=';')}
# type, status and cut of the electrical BOM v5.5.2, sheet Harness, as the first edition of this proposal prints them (bom_cells.py); no other cell of the BOM is read
EV={(r['Cable'],r['Section']):r for r in csv.DictReader(open(env.EV+'/bom552_harness.csv',encoding='utf-8'))}
# open rows of the harness failures list of this issue that hold for configuration A1
FAIL=[r for r in csv.DictReader(open(env.WLD+'/Harness_check_failures.csv',encoding='utf-8-sig'),delimiter=';') if r['configuration'] in ('A1','both') and not r['fixed in this issue'].lower().startswith('yes')]
FC=collections.Counter(r['check'] for r in FAIL)
# harness groups (proposal)
GROUPS={'H1':'Battery and main power (trays, BMS, F0, QS1, charge inlet, feed to X1)',
 'H2':'Data and signal, base (compute, host link, sensors, CAN of the base, LiDAR, cameras of the base)',
 'H3':'Safety loop (emergency stops, RESET, PNOZ s3, K1/K2 coils and mirror contacts)',
 'H4':'Lift box and lift-top enclosure, local (hub ports, screen, cameras, head light, arm CAN above R-SIG)',
 'H5':'Power distribution, front bay and rear tower (X1, pin busbars, breakers, K1/K2 main poles, power supplies)',
 'H6':'Traction and brakes (ZLAC8015D supply, brake supply, regen resistor, hub motor leads)',
 'H7':'Riser and energy chain to the lift (one pre-made chain harness with breakouts at both ends)'}
def group(x):
    i=x['ID']; h=x['Harness']; f=(x['Function']+' '+x['From device']+' '+x['To device']).lower(); cl=x['Class']
    if x.get('In chain','').lower().startswith('yes'): return 'H7'
    if i in ('C13','C99','C00','C01','C02','C03','C04a','C04b','C11'): return 'H1'
    if i in ('C36a','C36b','C05','C06') or 'brake' in f or 'zlac' in f and cl.startswith('power') or 'hub motor' in f or 'regen' in f: return 'H6'
    if cl=='safety circuit' or i in ('C39','C86') or re.match(r'C(8[7-9]|9\d)$',i) or 'stop loop' in f: return 'H3'
    if i.startswith('U0') or i=='C72' or 'lift-top' in f or 'head camera' in f or 'wrist' in f: return 'H4'
    if cl in ('power positive','power negative'): return 'H5'
    if h: return h.split(',')[0].strip()
    return 'H2'
# type standard
PT={'P1':'25 mm2 single core, fine stranded (class 5 or 6), insulation 105 C or higher, red / black',
 'P2':'16 mm2 single core, fine stranded, 105 C or higher (C61 feed of pin busbar P1, top of the 5ST3768 range 4 to 16 mm2, behind a 63 A device)',
 'P3':'6 mm2 single core, fine stranded, 105 C or higher with a maker rating of at least 32 A at bay ambient (traction, charge path, zone feeds, C77 to Q18, K1/K2 pole links C65 to C67, returns U16, U17, U19)',
 'P4':'igus chainflex CF300.UL.60.01.D, 6 mm2 single core, chain rated (arm power C07, C09; chosen)',
 'P5':'small power family, 90 C or higher: chain rated twin 2 x 1.5 mm2 (loads behind 6 and 10 A), 2 x 2.5 mm2 (C16 lift 16 A, C14/C14a compute as 12 AWG closed by the electrical lead), 4 x 1.5 mm2 proposed for C37 (two cores per polarity), open (M-30, X-4; the wire list has 2 x 1.5 mm2), and panel single cores 1.5 / 0.75 mm2 on the DIN rails',
 'S1':'CAN: 2 x 2 x 0.25 to 0.34 mm2 twisted pairs, shielded, chain rated, 120 Ohm (example igus CFBUS.LB.020); pair 1 CAN_H/CAN_L, pair 2 CAN_GND and spare; twist kept up to the contact',
 'S2':'Control multicore, shielded, chain rated, 4 / 7 / 14 cores x 0.25 to 0.5 mm2 (family of igus CF10.UL; C19 chosen 4 x 0.5)',
 'S3':'USB: certified USB 3.x leads, screw locking where the port allows; C40 (uplink of the hub in the lift-top enclosure, through the energy chain) is one cable without a coupler, part to confirm by the electrical lead',
 'S4':'Ethernet: industrial Cat 6A S/FTP patch lead, RJ45 both ends (C106 host link, computer to NUCLEO-H723ZG CN14; the wire list names Cat 5e). Board ports with JST GH / SH use bought pigtails mated through MC 1,5: accessories, not a cable type'}
def ptype(x):
    i=x['ID']; g=x['Gauge or type'].lower(); cl=x['Class']; f=x['Function'].lower()
    if i=='C106': return 'S4'
    if 'cf300' in g: return 'P4'
    if 'usb' in g or cl=='USB': return 'S3'
    if cl=='CAN': return 'S1'
    if cl in ('signal','safety circuit'): return 'S2'
    if i in ('C04a','C04b'): return 'bought (Daly 4 AWG lead, lugs fitted)'
    if i in ('C106',): return 'S4'
    if '25 mm2' in g or i in ('C00','C01','C02','C03'): return 'P1'
    if i in ('C61',): return 'P2'
    if i in ('C77','C65','C66','C67','U16','U17','U19'): return 'P3'
    if '6 mm2' in g or i in ('C05','C06','C11','C13','C99','C62','C63','C64'): return 'P3'
    if cl.startswith('power'): return 'P5'
    return 'S2'
def endterm(t,part):
    p=(part or '').lower(); t=(t or '').lower()
    if 'no cut here' in t: return 'through','same wire continues, no cut'
    if re.search(r'\blug\b.*fitted on the bought lead',t): return 'blug','ring lug for 4 AWG, fitted on the bought lead; stud size: wire list'
    if 'as supplied' in t or 'bought lead' in t or 'moulded' in t or 'fitted on the bought lead' in t: return 'moulded','moulded or fitted end of the bought lead'
    if ('xt30' in p or 'amass' in p) and 'can' in t+p: return 'xt30sig','XT30(2+2) signal pins of the arm lead; CAN pair twisted up to the contact, no splice'
    if 'xt30' in p or 'amass' in p: return 'wago','6 mm2 core joined to the factory XT30(2+2) lead of the arm kit with WAGO 221-612 (power cores only)'
    if 'sb50' in p or 'anderson' in p: return 'sb50','Anderson SB50 contact for the wire size, maker crimp die'
    if 'gh1.25' in p or 'gh 1.25' in p or 'jst' in p: return 'pigtail','bought JST GH pigtail through an inline Phoenix MC 1,5 pair'
    if re.search(r'\bm12\b|\bm8\b',p): return 'm12','M12/M8 cordset end (bought)'
    if 'usb' in p or 'rj45' in p or 'displayport' in p: return 'moulded','plug of the bought lead'
    if 'mc 3.81' in p: return 'mc381','3-pin Phoenix MC 3.81 plug of the CAN board; the mating plug is to confirm by the electrical lead'
    if re.search(r'mc 1,5|combicon|pluggable terminal|mc1,5',p) or re.match(r'^j-(rs|fs|lift|can1|io|lid|5v)',p): return 'mc15','Phoenix COMBICON MC 1,5 pair, crimp or screw contact, strip 7 mm'
    if re.search(r'\blug\b',t) or 'stud' in p: return 'lug','tinned Cu tube lug, hex crimp, adhesive heat shrink; stud size per device'
    if 'ferrule' in t or 'screw terminal' in t or not t.startswith('to confirm') and ('terminal' in p or 'clamp' in p or 'pole' in p): return 'ferrule','insulated ferrule (DIN 46228-4); MC 1,5 above 0.5 mm2: ferrule without collar; twin ferrule where two wires share a clamp'
    if 'contact of the plug' in t or 'in-line connector' in t: return 'mc15','inline connector contact (family per electrical lead; MC 1,5 proposed for signal, SB50 for power)'
    return 'open','to decide with the electrical lead'
# what BOM v5.5.2 writes at the same cable ID, where its words differ from the wire list (read for the first edition)
NOTE552={
 'C02':'same cable, other words in BOM v5.5.2: F0 to key switch QS1',
 'C03':'BOM v5.5.2: QS1 to the safety hub input; the end is now the feed block -X1',
 'C04a':'same cable, other words in BOM v5.5.2: right tray minus to BMS B-',
 'C05':'BOM v5.5.2: from the BAT+ stud FB-A to contactor K1; the start is now breaker -Q16',
 'C06':'BOM v5.5.2: K2 to the BAT+ stud FB-B; the end is now the motor driver -U1',
 'C14a':'same cable, other words in BOM v5.5.2: J-CMP to J-PWR-L',
 'C37':'same cable, other words in BOM v5.5.2: 5 V converter output to J-5V',
 'C40':'BOM v5.5.2: computer to the USB hub in lift box B; the hub is now in the lift-top enclosure',
 'C41':'same cable, other words in BOM v5.5.2: supplied S3 pigtail into the adapter NAV-003',
 'C45':'ID COLLISION: C45 of BOM v5.5.2 is another cable (node M, K1 to K2)',
 'C46':'ID COLLISION: C46 of BOM v5.5.2 is another cable (precharge set at node M)'}
def num(v):
    try: return float(v)
    except: return None
CUT='Cut length, mm, PRELIMINARY'
def cutcell(t):
    """cut cell of the wire list -> (number or None, kind, text without the word PRELIMINARY)"""
    t=re.sub(r'\s+',' ',t or '').strip(); x=re.sub(r'^PRELIMINARY:? ?','',t); m=re.match(r'(\d+)\b',x)
    if m: return int(m.group(1)),'cut',x
    if 'bought lead' in x: return None,'bought',re.sub(r'^bought lead, ','',x)
    if 'measure on robot' in x: return None,'measure',x
    if 'last section' in x: return None,'piece',x
    return None,'none',x
def ev(x):
    s=re.sub(r'\s+',' ',x['Section']).strip(); return EV.get((x['ID'],s)) or EV.get((x['ID'],'')) or {}
def other552(r):
    """True where BOM v5.5.2 uses this cable ID for another cable: its cut length is then not a length of this cable"""
    return r['ev_note'].startswith('ID COLLISION')
def loopadd(i,route):
    """mm of planned service loops that the cable route list keeps as an allowance only (not in the modelled path); its total length must be the route plus this"""
    q=RL.get(i,{}); m=re.search(r'(\d+) as allowance only',q.get('Service loop (mm)','')); n=int(m.group(1)) if m else 0
    t=re.match(r'[\d.]+',q.get('Total length, A1 (mm)',''))
    if n: assert route and t and abs(float(t.group())-route-n)<1.5,(i,route,n,q.get('Total length, A1 (mm)'))
    return n
rows=[]
for x in WL:
    i=x['ID']; rl=num(x.get('Route length in the model, PRELIMINARY, not for making the cable'))
    ft=x.get('Terminals / ferrules','')
    m=re.match(r'from end: (.*?); to end: (.*)',ft)
    fa,ta=(m.group(1),m.group(2)) if m else (ft,ft)
    e1=endterm(fa,x.get('From connector','')); e2=endterm(ta,x.get('To connector',''))
    fix=lambda e:('xt30sig','XT30(2+2) signal pins of the arm lead; CAN pair twisted up to the contact, no splice') if x['Class']=='CAN' and e[0]=='wago' else e
    e1,e2=fix(e1),fix(e2)
    chain=x.get('In chain','').lower().startswith('yes')
    rows.append(dict(links=links(x),id=i,sec=x.get('Section',''),fn=x['Function'],cls=x['Class'],grp=group(x),ptype=ptype(x),frm=x['From device'],fcon=STUD.get((i,'From'),x['From connector']),to=x['To device'],tcon=STUD.get((i,'To'),x['To connector']),
        gauge_now=x['Gauge or type'],route=rl,e1=e1,e2=e2,cut=cutcell(x[CUT])[0],kind=cutcell(x[CUT])[1],cuttext=cutcell(x[CUT])[2],chain=chain,loops=x.get('Service loops, mm',''),loopadd=loopadd(i,rl),prot=x.get('Protection',''),safety=bool(x.get('Safety circuit mark')),
        label=x.get('Label text',''),od=x.get('OD, mm',''),bp050='BP050' in x['Note'],partial='covers a part' in (RL.get(i,{}).get('Status','')+x.get('Status','')).lower(),
        ev_cut=ev(x).get('Cut mm (prelim.)',''),ev_type=ev(x).get('Conductors / type',''),ev_status=ev(x).get('Status',''),ev_note=NOTE552.get(x['ID'],'') if ev(x) else ''))
# cables with a length to cut or to buy whose planned service loops are not in that length
LOOPS=[(r['id'],r['loopadd']) for r in rows if r['loopadd'] and r['kind'] in ('cut','bought')]
LOOPT=', '.join(f'{i} {n} mm' for i,n in LOOPS)
if __name__=='__main__':
    c=collections.Counter(r['grp'] for r in rows); print(c)
    print(collections.Counter(r['ptype'] for r in rows))
    for r in rows[:12]: print(r['id'],r['sec'],r['grp'],r['ptype'],r['route'],r['cut'],r['kind'],r['ev_cut'],r['e1'][0],r['e2'][0])
