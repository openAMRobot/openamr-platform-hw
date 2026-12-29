"""Harness design proposal as PDF. MIT.   build2.py OUT.pdf"""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]; import env
import re,csv,io,glob,collections,math,textwrap
import proposal as PR
from reportlab.lib.pagesizes import A3, landscape
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, Image as RLImage, PageBreak, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Circle, Polygon
pdfmetrics.registerFont(TTFont('DV',env.SANS)); pdfmetrics.registerFont(TTFont('DVB',env.SANSB))
from reportlab.lib.fonts import addMapping; addMapping('DV',0,0,'DV'); addMapping('DV',1,0,'DVB')
def S(n,sz,ld=None,**k): return ParagraphStyle(n,fontName='DV',fontSize=sz,leading=ld or sz*1.25,**k)
H1=S('h1',21,26,spaceAfter=8); H2=S('h2',14,18,spaceAfter=5,spaceBefore=6); H3=S('h3',11,14,spaceBefore=4); B=S('b',9.5,12.5); SM=S('sm',7.8,9.8); XS=S('xs',6.6,8.2)

def P(t,st=B):
    t=str(t).replace('\u2013','-').replace('\u2014','-')
    t=t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    t=re.sub(r'&lt;(/?(?:b|br/|font(?: color="[^"]*")?))&gt;',r'<\1>',t); return Paragraph(t,st)
W,Hh=landscape(A3); CW=W-24*mm
def tbl(data,cw,fs=SM,hdr='#37474f'):
    head=ParagraphStyle(fs.name+'_head',parent=fs,textColor=colors.white)   # the text of the dark head row is white
    d=[[P(c,fs if n else head) if not hasattr(c,'wrap') else c for c in r] for n,r in enumerate(data)]
    t=Table(d,colWidths=cw,repeatRows=1)
    t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.3,colors.grey),('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor(hdr)),('TEXTCOLOR',(0,0),(-1,0),colors.white),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f3f5f7')])])); return t
def img(p,wm,hm):
    from PIL import Image as PI
    p=env.pic(p); w,h=PI.open(p).size; s=min(wm/w,hm/h); return RLImage(p,w*s,h*s)
def key(i): return (int(re.sub(r'\D','',i) or 0),i)
CLS={'power positive':'#d91a1a','power negative':'#262626','safety circuit':'#ff8000','CAN':'#d8b400','USB':'#1a59e6','signal':'#8033cc'}
rows=PR.rows; story=[]
REV=open(os.path.dirname(os.path.abspath(__file__))+'/review2.md',encoding='utf-8').read()
FC=PR.FC; NW=len(PR.WL); NID=len({x['ID'] for x in PR.WL}); NH=sum(1 for x in PR.WL if x['Harness'].strip())
BCH=sum(1 for r in PR.FAIL if r['check']=='bend radius' and re.search(r'\bC(07|09|19|53)\b',r['cable'])); BC0=sum(1 for r in PR.FAIL if r['check']=='bend radius' and re.search(r'\bC0[01]\b',r['cable']))
NOG=sorted({x['ID'] for x in PR.WL if re.search(r'gauge not printed|cross-section (not given|to confirm)|size to confirm|cores and size',x['Gauge or type'])},key=lambda i:(int(re.sub(r'\D','',i)),i))
TC='to confirm by the electrical lead'
COND='only in the dead state that the electrical lead has named in writing (OP-98)'
DEAD=COND+'. Treat these cables as live also with key switch -QS1 open and fuse F0 out: C00, C01, C02, C04a, C04b, C11, C13, C99 and the balance harness in U29 (its cell side stays live after any disconnect of the main path).'
BATT='The battery stays disconnected until the bench checks are signed by two people; its first connection is HOLD POINT 6-B of OAMR2-DOC-030.'
F13='not fitted by the input of 24 Dec 2026; two states, OP-478'
K2C=('C69','C78','C92','C94')
def k2note(ids):   # cables on the auxiliary contacts of -K2
    q=[i for i in K2C if i in ids]; return [P(f'<font color="#b71c1c"><b>{", ".join(q)} at -K2: do not wire from this picture.</b></font> The electrical lead designates which auxiliary block of -K2 {"it lands" if len(q)==1 else "each one lands"} on.',SM)] if q else []
def cutt(r): return r['cuttext']+(' '+COND if r['kind']=='measure' else '')   # the cut cell of the wire list; the condition for work on the robot stands in the cell, so that no page break parts them
def f13(t): return f'{t} ({F13})' if t.startswith('-F13') else t
def ends(r,s):
    """the parts of one end as (device, contacts); where an end of the row names two devices, each one with its own contacts"""
    if not r['links'][0]['full']: return [(f13(env.ends(r['frm'] if s=='a' else r['to'])),r['fcon'] if s=='a' else r['tcon'])]
    out=[]
    for l in r['links']:
        d,c,q=l[s]; e=(f13(env.ends(d)),', '.join(x for x in (c,q) if x))
        if e not in out: out.append(e)
    return out
def endcell(r,s):   # cell of the harness tables; the sentence stands in the row, so that no page break parts them
    if r['links'][0]['full']: return '<br/>'.join(d+(': '+c if c and not c.startswith('to confirm') else '') for d,c in ends(r,s))
    d=ends(r,s)[0][0]; return d+('<br/><font color="#b71c1c"><b>do not wire from this picture or this table</b></font>' if r['id'] in K2C and d.startswith('-K2') else '')
def blen(r,k):   # a cable that splits has one length in the wire list; it is printed where the note of the row puts it
    c=str(r['cut'] or '-')
    if c=='-' or not r['links'][0]['full']: return c
    return {'C68':[c+' (breaker to rail R2)']*2,'C24':[c,'- (no body)'],'C70':[c,'- (no route)']}[r['id']][k]
# ---------- cover
story+=[P(f'OpenAMRobot 2.0, hardware {env.ISSUE}, configuration {env.CONF}: harness design proposal',H1),P(f'<font color="#b71c1c"><b>{env.COVER}</b></font>',S('c3',13,17,spaceAfter=4)),P(env.DATE,B),Spacer(1,4),
 P(f'<b>A PROPOSAL of the design team for the electrical lead and the owner.</b> Based on the A1 assembly model of {env.ISSUE}, the wire list ({NW} rows, {NID} cable IDs), the cable route list and the harness failures list of the same issue. The BOM columns come from the electrical BOM 7.17-K v5.5.2 of the electrical lead (19 December 2026), as printed in the first edition; the workbook itself was not available for this edition. Nothing here changes a connection, a contact assignment or the logic of the safety circuit: those stay with the electrical lead. The harness is PRELIMINARY as a whole: no cable is released for cutting until the electrical lead confirms in writing.',B),Spacer(1,6),P(env.FACTS,B),Spacer(1,6),
 P('What this paper gives: harness assemblies H1 to H7 with their cables, a short list of cable types (5 power, 4 signal), connector and crimp rules, the PRELIMINARY cut lengths of the wire list, a drawing for every cable section, the layout of the energy chain, the fixing plan, cable skeleton pictures per subsystem and per harness, block diagrams with connectors, the risks with a proposed fix, the differences to BOM v5.5.2, and the build and test order.',B),Spacer(1,6)]
story+=[P('Proposal in one page',H2)]
for t in ['Seven harness assemblies H1 to H7, each made and tested on the bench, removable at connectors or terminals for service, '+COND+'; H7 chain harness: SB50 at R-PWR for the arm power, J-STOP-R for C19, bought leads for USB and CAN, terminals for C31, C32, C53.',
 'Cable types: P1 25 mm2, P2 16 mm2 (only C61), P3 6 mm2, P4 igus CF300.UL.60.01.D (chosen), P5 small power family; S1 one shielded chain rated CAN cable, S2 one shielded chain rated control multicore family, S3 certified USB (part of C40: '+TC+'), S4 industrial Cat 6A Ethernet. Bought leads (Daly BMS leads, USB, SICK M12, kit leads) are not counted as types.',
 'Owner decisions applied (27 and 28 December 2026): host link Ethernet C106; USB hub in the lift-top enclosure with its uplink C40 as one cable through the chain; manual charging only, through the SB50 inlet; every field bus CAN, the BMS over its CAN port; four CAN boards KAmod CAN TJA1051 on carriers CBC-01; NUCLEO-G491RE; C07 loop 50 mm.',
 'Connectors: lugs only on studs; ferrules into every clamp (no collar above 0.5 mm2 in MC 1,5); SB50 with different housing colours for charge inlet, R-PWR-L and R-PWR-R; MC 1,5 with coding for signal disconnects; M12 A-coded proposed for J-STOP-F (10 cores plus shield: 12 pole or two connectors) and J-STOP-R, with codings used nowhere else; JST GH ports through bought pigtails; CAN never spliced.',
 'Energy chain: outer layer power, balanced (C07 pair at one side, C09 pair at the other, C31 and C32 between, 40 mm of 68 mm = 59 %); inner layer C19 alone in its own compartment, then C40, C45, C46, then C53 behind a separator (45 %). The cameras of the upper body plug into the hub in the lift-top enclosure.',
 'Cut rule (chosen by the owner for issue 7; the wire list carries its result, PRELIMINARY in every cell): cut = route of the model (loops of the model included) + per end the strip and trim allowance of the termination (lug 30, ferrule 20, MC 1,5 15, SB50 20, WAGO 20 mm; a termination not named: 30 mm with the mark "termination TBC") + 50 mm where the wire list sets BP050, rounded up to 10 mm. No multiplier. Bought leads get a minimum catalogue length; cables whose route is only partly in the model are measured on robot 1. Robot 1 is cut by this rule after the written confirmation, fitted, measured, and the cut table is frozen after the first article. Fitting and measuring on robot 1: '+COND+'.',
 'Nothing here changes a connection or the safety logic. The electrical lead decides the items of the decision page.']:
    story.append(P('• '+t,SM))
story+=[PageBreak(),P('Decision page',H1),P('Decided by the owner (27 and 28 December 2026): host link Ethernet C106; USB hub in the lift-top enclosure, C40 one cable through the chain; manual SB50 charging only; every field bus CAN; four CAN boards KAmod CAN TJA1051 on carriers CBC-01; NUCLEO-G491RE; C07 service loop 50 mm; cut lengths from the model routes by the rule of this paper, PRELIMINARY. Open and proposed here:',SM),Spacer(1,5)]
DEC=[('Wire list rows of issue 7 replace the SUPERSEDED rows of BOM v5.5.2 Harness as the cutting basis; the electrical lead gives a gauge for every row without one ('+', '.join(NOG)+')','cut list released harness by harness','C03, H5 and H6 stay uncuttable','electrical lead'),
 ('CAN boards KAmod CAN TJA1051: which boards terminate, SLNT level, supply and its source, mating bus plug, short leads to J-CAN1 and J-LIFT','CAN board questions closed; wiring waits for the written release of the electrical lead','the four boards stay unwired','electrical lead'),
 ('C40: part of the one USB 3 cable (2.6 to 3.0 m, through the chain, no coupler)','H7 complete','H7 is filled without C40','electrical lead'),
 ('F0 stays 110 A with P1 and the Daly leads rated above 110 A at bay ambient (maker data)','P1 part number before ordering','F0 100 A after a BMS and traction peak check (BMS version 40 to 100 A)','electrical lead'),
 ('C61 in P2 16 mm2 with a device of 63 A or less at the X1 output feeding pin busbar P1','H5 feeds close, bar protected','feed through the first breaker only if Siemens confirms the terminal current (L-44)','electrical lead'),
 ('Q18 not selective over Q19 / Q20 accepted for the lab robot and written in DOC-030 (zone 3 unchanged)','no change','electrical lead redesigns zone 3','electrical lead, owner'),
 ('Arm CAN on the Jetson native can0 / can1 (C45, C46 in the chain as S1); U11 USB-CAN adapters removed','one CAN path, no adapters','arm CAN through USB-CAN adapters at the hub: C45, C46 leave the chain','electrical lead, firmware'),
 ('M12 A-coded at J-STOP-F and J-STOP-R with codings used nowhere else; contact assignment unchanged; C19 continuous from the lid stop to J-STOP-R','new BOM lines, pin map from the electrical lead','coded MC 1,5 stays','electrical lead'),
 ('Daly 4 AWG leads land directly (B- 200 mm, P- 700 mm) with the P- slack fixed in a planned loop','C04a joint removed','C04a made in P1 and the joint defined','electrical lead'),
 ('Charge tap C99: stud, cross-section and protection named by the electrical lead; C11 and C13 one ID','H1 complete','charge inlet unwired, no charging','electrical lead'),
 ('XT30(2+2) arm leads: rating of the power contacts and of the 16 AWG lead behind 13 A confirmed by the kit supplier','Q15, Q19 stay','lower breakers','electrical lead'),
 ('Robot 1 built without C53 head light, U31 homing spare and U15 regen resistor leads (resistor on hold, OP-76)','open rows leave the critical path','each needs a source first','owner'),
 ('Bonding plan: negative bonded once or floating; 0 V of RSD-60G-5 and SD-50B-24; shields to chassis, CAN shields at one end or at both ends (section 1 names both papers); bonding of lift and arms through the chain','shield rules of section 1 apply, CAN as decided','shield rules wait','electrical lead'),
 ('Robot 1 cut by the rule of this paper, then fitted, measured and trimmed '+COND+'; the electrical lead signs each harness and the frozen cut table','cutting starts harness by harness after the written confirmation','every cut length stays PRELIMINARY','owner, electrical lead')]
story.append(tbl([['No.','Decision','If yes','If no','Who']]+[[str(k+1)]+list(d) for k,d in enumerate(DEC)],[10*mm,150*mm,70*mm,90*mm,CW-320*mm],SM))
# ---------- principles
story+=[PageBreak(),P('1. Rules for the whole harness',H1)]
rules=[('Routing','Every run parallel to a structure edge or at 45 degrees, lying on structure and fixed to it. Free length only as a pigtail of at most 150 mm before a device port (owner rule, Wiring and fixing section 1).'),
 ('Fixing','A fixing point at least every 150 mm: tie through slot pairs in sheet metal, printed tie eyes, cable saddles CS-01, screw mounted tie bases on M4 rivet nuts where no other point exists. Ties: 3.6 x 200 at the deck slot pairs, 2.5 x 100 at the tie eyes and saddles, UV and heat stabilised polyamide 6.6. Never tie a cable to another moving cable or to a hot part.'),
 ('Segregation','Three lanes: power (P1 to P5), safety (S2 of the stop loop) and data (S1, S3, S4, other S2). Power to data 30 mm or a separator wall. The emergency stop cables run in their own compartment of the energy chain and do not share a tie with arm power.'),
 ('Bend radius','Chosen types: data sheet values, fixed use outside the chain, moving use inside it (C07, C09: 28 / 52.5 mm; C19: 22.5 / 37.5 mm; C53: 23 / 46 mm). Other types until chosen: 4 x OD power and Ethernet, 6 x OD CAN and control, 10 x OD USB 3, 10 x OD for any cable in the chain.'),
 ('Edge protection',f'Every pass through sheet metal gets an edge strip or grommet. Open rows of the kind "sharp edge" for A1 in the failures list of issue 7: {FC["sharp edge"]}. The strip lengths were counted only once, in the study of rev 4.4 (Harness routing findings H-13, H-14, a record): 26 places, about 875 mm, of one strip type, 10 places of three more types, and 10 hole places with grommets; to count again on the routes of issue 7. Panduit GEE62F-C is rated 50 C and was rejected at 55 C on TW-02 (H-16): choose an edge strip rated for the bay temperature and the coated sheet thickness (H-15). Abrasion sleeve at the chain breakouts, in the lift box channel and at gaps under 0.5 mm (C00, C04b). A BOM row is still missing.'),
 ('Shields and bonding','Shields go to chassis, never to 0 V. CAN shields at one end or at both ends: open question for the electrical lead, no choice is made here. The bonding paper (Bonding_and_0V_question_rev24_DRAFT.md, section 4, recommendation of its AI review role) names the compute end only; the first edition of this proposal named both ends where a chassis clamp is within 50 mm, otherwise the base end only. Stop cables and sensor inserts: shield at the PNOZ or cartridge end only; the stop cable shields are the decision of the electrical lead. USB and Ethernet as bought. Applies once the bonding plan is decided (decision 13).'),
 ('Drawing content','Every cable drawing carries: ID, section, harness, revision, status, IPC/WHMA-A-620 class 2; type, cross-section, colour, maximum OD; length L from terminal end face to terminal end face with tolerance (loose cables +10/-0 mm up to 1 m, +1 %/-0 above; chain harness comb to comb +/-5 mm); per end the termination, strip length, tool and die, ferrule size with or without collar, heat shrink; pin-out; twist kept up to the contact; shield end; label text, sleeve and position; tests. Part numbers and strip lengths come from the electrical lead or the maker data; where open, the drawing says open.'),
 ('Test values','CAN: about 60 Ohm between CAN_H and CAN_L with power off (two 120 Ohm ends). Insulation test voltage and pass value: electrical lead to set, electronics disconnected. Continuity below the value the electrical lead sets per cross-section. Measured on the robot '+COND+'.'),
 ('Energy chain','Only chain rated types inside the chain. Two layers with separators and a shelf, at most 60 % of the inner width per layer including separators; inner height of igus 1500.068.075.0 to check for 7 mm + 7.5 mm + shelf (needs data). Heavy cores split to both sides. Strain relief combs at both ends; no cable fixed inside the chain itself; moulded plugs must pass the links and combs.'),
 ('Labels','Every cable gets a printed heat shrink sleeve at both ends, 20 mm from the termination, with the text of the label list (example C07/1 -K2 > R-PWR-L). Each harness gets a tag with its H number and revision.'),
 ('Crimping','Only crimp, no solder (owner rule). Lugs: hex crimp with the die of the lug maker, adhesive lined heat shrink. Ferrules: square or trapezoid crimp, length of the ferrule matched to the clamp depth. Connector contacts: the tool and die named by the connector maker. First article of every tool, die and terminal pair gets a pull test and a cut section check; workmanship to IPC/WHMA-A-620 class 2.'),
 ('Testing','Each harness on the bench before fitting: continuity and pin to pin check against the wire list, polarity of every power pair, shield continuity, insulation check between cores and to shield with the electronics disconnected, label check. After fitting, only in the dead state that the electrical lead has named in writing (OP-98): a second continuity check through the connectors; then the safety chain test signed by two people (commissioning document DOC-030).')]
story.append(tbl([['Topic','Rule (proposal)']]+[[a,b] for a,b in rules],[45*mm,CW-45*mm],SM))
# ---------- harness architecture
story+=[PageBreak(),P('2. Harness assemblies H1 to H7',H1),P(f'The wire list of issue 7 has harness fields H1, H2, H3, H5, H6, H7 on {NH} rows and no field on {NW-NH} rows; H4 is unused and no source defines the groups. This proposal defines them and assigns every row. A cable with sections in two places belongs to two harnesses joined by a connector (example C07: H5 to R-PWR-L, then H7 through the chain). Fitting and removing on the robot: {COND}.',SM),Spacer(1,5)]
G=collections.defaultdict(list)
for r in rows: G[r['grp']].append(r)
story.append(tbl([['Harness','Content','Sections','With a model route','Built as']]+[[g,PR.GROUPS[g],len(G[g]),sum(1 for r in G[g] if r['route']),
 {'H1':'loose cables with lugs, fitted one by one in the rear tower','H2':'one loom on a formboard, branches to each device','H3':'one shielded loom, fitted before the power distribution is closed','H4':'short leads made at the lift top','H5':'cables made on the bench, fitted on the DIN rails','H6':'short pairs and the OEM motor leads','H7':'one pre-made chain harness, filled into the chain on the bench; removable at SB50 (R-PWR), J-STOP-R, bought USB and CAN leads and the terminals of C31, C32, C53'}[g]] for g in sorted(G)],[18*mm,120*mm,22*mm,30*mm,CW-190*mm],SM))
for g in sorted(G):
    story+=[PageBreak(),P(f'Harness {g}: {PR.GROUPS[g]}',H2)]+k2note([r['id'] for r in G[g]])+([P('<font color="#b71c1c"><b>Work on these cables '+DEAD+'</b></font>',SM)] if g=='H1' else [])
    ims=[img(f'{env.HR}/ss/HARN_{g}__{v}.jpg',130*mm,88*mm) for v in ('front_right','rear_left','top') if os.path.exists(f'{env.HR}/ss/HARN_{g}__{v}.jpg')]
    if ims: story.append(Table([ims],colWidths=[134*mm]*len(ims)))
    story.append(tbl([['Cable','Sec.','Function','From','To','Type now','Proposed','Route mm','Cut mm, PRELIMINARY (wire list)','Cut mm BOM v5.5.2']]+[[f'<b>{r["id"]}</b>',r['sec'],env.fit(r['fn'],120),env.fit(endcell(r,'a'),420),env.fit(endcell(r,'b'),420),env.fit(r['gauge_now'],100),r['ptype'],f"{r['route']:.0f}" if r['route'] else '-',(f'<b>{r["cut"]}</b>'+(' (termination TBC)' if 'TBC' in r['cuttext'] else '') if r['cut'] else cutt(r)),'other cable' if PR.other552(r) else r['ev_cut'] or '-'] for r in sorted(G[g],key=lambda r:key(r['id']))],[16*mm,14*mm,78*mm,64*mm,64*mm,54*mm,25*mm,15*mm,44*mm,CW-374*mm],XS))
# ---------- types
story+=[PageBreak(),P('3. Cable types: 5 power and 4 signal',H1),P('Owner rule: at most 5 power and 4 signal types. Each type below has one purchase line (core counts or sizes of one family count as one type). Makers are examples until the electrical lead chooses; chosen types are marked.',SM),Spacer(1,5)]
cnt=collections.defaultdict(list)
for r in rows: cnt[r['ptype']].append(r['id'])
story.append(tbl([['Code','Type','Used for (cables)','Why']]+[[k,v,', '.join(sorted(set(cnt.get(k,[])),key=key)),{
 'P1':'Battery string, F0, QS1 and feed of X1. 105 C or higher insulation so that the maker rating in free air is above F0 110 A (the 77 to 88 A of E-15 is a 70 C PVC value).',
 'P2':'Output of X1 to the pin busbar: C61 (feed terminal 5ST3768 takes 4 to 16 mm2, the 25 mm2 drawing does not fit). One size below P1 keeps the clamp ranges. C77 to Q18 is type P3.',
 'P3':'Traction pair 32 A, charge path 32 A, zone feeds of K1/K2. Same size as the arm cores, one lug and ferrule size.',
 'P4':'Arm power through the chain, chosen by the electrical lead.',
 'P5':'All small loads (compute 10 A, lift 16 A in 2 x 2.5, screen, hub, fan, 5 V, brakes, control supply). Chain rated so that the same cable serves C31, C32, C16 in the chain and outside it. Fits Phoenix MC 1,5 at 1.5 mm2.',
 'S1':'One CAN cable for CAN1 (motor driver), CAN2 (BMS), CAN3 (lift) and both arm buses; chain rated because C45 and C46 run in the chain. 120 Ohm characteristic.',
 'S2':'Emergency stop, RESET, sensor inserts, Y32 status, lift box signals. Chain rated family so the stop cable C19 and the lift signals use the same type. C19 igus CF10.UL.05.04 is chosen.',
 'S3':'USB rule of the owner: USB 2.0 up to 5 m passive, 5 Gbit/s up to 3 m passive with a certified cable, faster ports active. C40 runs in the chain; the search of 28 December 2026 found no maker that lists a chain rated certified USB 3 cable in one piece of 2.6 to 3.0 m: part to confirm by the electrical lead.',
 'S4':'Host link C106. Board ports with JST GH 1.25 or SH (arm CAN at the computer and on OpenArm, sensor boards) take 26 to 30 AWG only; 0.34 mm2 does not fit GH contacts (H-08). Bought pigtails, mated through MC 1,5.'}.get(k,'')] for k,v in PR.PT.items()],[14*mm,90*mm,80*mm,CW-184*mm],SM))
# ---------- connectors
story+=[PageBreak(),P('4. Connectors, terminations and crimping',H1),P('Landing and unplugging on the robot: '+COND+'.',SM),Spacer(1,4)]
CONN=[('Battery studs, F0, QS1, BMS, X1 25 mm2 clamps','tinned copper tube lug for 25 mm2 on the stud size of the device (M6 at F0, M8 at the trays, M10 at QS1 per BOM v5.5.2 notes; BMS M6 or M8 open with Daly); 25 mm2 into the WPD 100 clamp with a ferrule','hex crimp tool and die of the lug maker; adhesive lined heat shrink over barrel and 10 mm of insulation; torque per device data sheet','Lug and stud sizes open (OP-342): electrical lead'),
 ('Breakers 5SY4, K1/K2 main poles, PNOZ s3, power supplies, terminal blocks','insulated ferrule DIN 46228-4, length to the clamp depth; twin ferrule where two wires share a clamp','square crimp tool for 0.25 to 16 mm2; K1/K2 main terminals M4 at 2.5 Nm (connector table section 5); breakers and PNOZ per maker','Ferrule sizes proposed in Wiring and fixing section 5'),
 ('Arm power disconnect R-PWR-L / R-PWR-R, charge inlet','Anderson SB50 (housings 992, 992G1, 992G4), contact for the wire size (6 mm2 = contact for 10 AWG, 5915 for 4 to 6 mm2 named in the C11 note)','Anderson hand crimp tool with the die of the contact; pull test on the first article','Contact part numbers for 1.5 mm2 pairs (C16, C31, C32 if they use SB50): open'),
 ('Arm plugs J-ARM-L / J-ARM-R','factory lead with Amass XT30(2+2)-F.G.B from the arm kit, joined to the 6 mm2 cores with WAGO 221-612 (owner solderless decision)','WAGO joint inside the lift-top enclosure, on a carrier, strain relieved','Rating of XT30(2+2) power contacts and of the 16 AWG lead behind 13 A: maker document missing'),
 ('Signal disconnects in the base (J-RS, J-FS, J-LIFT, J-CAN1, J-IO, J-LID, J-5V)','Phoenix COMBICON MC 1,5 cable to cable pairs with coding profiles (Harness replacements section 1.2: 1827758, 1803620, 1857935, 1848481, 1778030, coding 1734634, housing KGG 1834398)','crimp contacts of the family or screw version at 0.22 to 0.25 Nm, strip 7 mm; coding so that look-alike pairs cannot be swapped','IMC STGF order numbers unverified'),
 ('Emergency stops J-STOP-F, J-STOP-R','proposal: M12 A-coded 5 or 8 pole panel feed-through and pre-assembled cable, shielded, chain rated for C19; same family as the SICK DOL lead of the head light','pre-assembled cordsets avoid field crimping in the safety loop','Connector type is open in the package: electrical lead to choose'),
 ('CAN boards KAmod CAN TJA1051 (four)','bus side: 3-pin Phoenix MC 3.81 connector on the board (CAN H, GND, CAN L); controller side: 1 x 7 pin header 2.54 mm, supplied loose','header fitted by the supplier or a contract shop, never by our assemblers; short leads on the cartridge at most 150 mm; 120 Ohm by the switch "TERM ON/OFF" of the board, position recorded','Mating bus plug, lead types, SLNT level, supply and which boards terminate: electrical lead'),
 ('Board ports JST GH 1.25 / SH (arm CAN at the computer, sensor boards)','bought pre-crimped pigtail of the board family, 100 to 150 mm, mating through an inline MC 1,5 pair to the field cable','never crimp field wire into GH; secure the pigtail at the board with a tie or clip','C46 0.34 mm2 into GH (H-08) is removed by this rule'),
 ('USB','bought certified leads; screw locking plugs where the device has them (hub uplink); strain relief within 50 mm of every USB port','no cut, no field termination','C40, one cable without a coupler: part to confirm by the electrical lead'),
 ('Lift motor and Hall leads (DOLD column)','plug of the column (Mini-Fit Jr. per BOM v5.5.2 note) into the IFX007T shield terminals with ferrules; Hall pull-ups as terminal block parts (C76 note)','ferrules 1.5 mm2 into the shield terminals','Plug and pin out to verify on the delivered column')]
story.append(tbl([['Interface','Termination (proposal)','Tool and method','Open']]+[list(c) for c in CONN],[60*mm,130*mm,110*mm,CW-300*mm],SM))
# ---------- drawings per cable
story+=[PageBreak(),P('5. Cable drawings (one per section with a model route)',H1),P('Drawn not to scale. L = PRELIMINARY cut length of the wire list of issue 7, computed there by the cut rule of this paper; sections joined without a cut are one piece. Cut lengths come only from the wire list: the lengths on the sheet Cables of the mechanical BOM are for purchasing, not for cutting. Bought leads get a minimum catalogue length. Planned service loops that the model does not show are not in these lengths: '+PR.LOOPT+' (cable route list); to confirm by the electrical lead before cutting or buying. Each end: device, connector, termination proposed here, label sleeve 20 mm from the end. Values from the wire list; "open" and TBC mean the electrical lead decides. Strip lengths, part numbers and pin-outs come with the terminal schedule of the electrical lead.',SM)]
# printed names of the termination classes of proposal.py
TERMN={'lug':'lug','ferrule':'ferrule','moulded':'bought plug','blug':'bought lug','xt30sig':'XT30 signal pins','sb50':'SB50 contact','pigtail':'JST GH pigtail','mc15':'MC 1,5 contact','wago':'WAGO 221','mc381':'MC 3.81 plug','m12':'M12 / M8 cordset end','through':'no cut','open':'open'}
def odt(s):   # outer diameter with its unit at the number
    m=re.match(r'([\d.]+)(.*)$',s.strip()); return f'OD {m.group(1)} mm{m.group(2)}' if m else 'OD: '+(s or '-')
def cabdraw(r):
    d=Drawing(CW,62*mm); x0,x1,y=52*mm,CW-52*mm,34*mm
    col=colors.HexColor(CLS.get(r['cls'],'#555555'))
    d.add(Line(x0,y,x1,y,strokeColor=col,strokeWidth=4))
    for xe,e,s in ((x0,r['e1'],'a'),(x1,r['e2'],'b')):
        d.add(Rect(xe-6*mm if xe==x0 else xe,y-5*mm,6*mm,10*mm,fillColor=colors.HexColor('#cfd8dc'),strokeColor=colors.black,strokeWidth=0.6))
        lines=[t for dev,con in ends(r,s) for t in textwrap.wrap(dev,34,max_lines=3,placeholder=' ...')+(textwrap.wrap(con,34,max_lines=6 if r['links'][0]['full'] else 3,placeholder=' ...') if con!=dev else [])]+textwrap.wrap(TERMN[e[0]]+': '+e[1],34)
        lx=1*mm if xe==x0 else xe+8*mm
        for k,t in enumerate(lines):
            d.add(String(lx,y+17*mm-k*3.2*mm,t,fontName='DV',fontSize=6.3))
        sx=xe+20*mm if xe==x0 else xe-26*mm
        d.add(Rect(sx,y-2.6*mm,6*mm,5.2*mm,fillColor=colors.white,strokeColor=colors.black,strokeWidth=0.5))
    d.add(String((x0+x1)/2-60*mm,y+5*mm,f"{r['id']} {r['sec']}   {env.fit(r['fn'],80)}",fontName='DVB',fontSize=8))
    if r['id'] in K2C: d.add(String((x0+x1)/2-60*mm,y+10*mm,f"{r['id']} at -K2: do not wire from this picture. The electrical lead designates which auxiliary block of -K2 it lands on.",fontName='DVB',fontSize=7.5,fillColor=colors.HexColor('#b71c1c')))
    d.add(String((x0+x1)/2-60*mm,y-9*mm,f"Type now: {env.fit(r['gauge_now'],70)}   Proposed: {r['ptype']}   {odt(r['od'])}",fontName='DV',fontSize=7))
    Ltxt={'cut':f"Cut PRELIMINARY {r['cuttext']}",'bought':'Bought lead: '+r['cuttext'],'piece':'Cut: '+r['cuttext']}.get(r['kind'],'No cut: route only partly in the model')
    bom=f"BOM v5.5.2: its {r['id']} is another cable" if PR.other552(r) else f"BOM v5.5.2 cut {r['ev_cut']+' mm' if r['ev_cut'] else '-'}"
    d.add(String((x0+x1)/2-60*mm,y-13.5*mm,f"Route {r['route']:.0f} mm (loops of the model included)   {env.fit(Ltxt,135)}   {bom}",fontName='DV',fontSize=7))
    extra=('Shield: one end or both ends is open (decision 13); pair 1 CAN_H/CAN_L twisted to the contact; 120 Ohm ends per bus' if r['ptype']=='S1' else ('Shield: at the PNOZ or cartridge end only; pin-out from the electrical lead' if r['ptype']=='S2' else ((f"Service loops: {env.fit(r['loops'],60)}; {r['loopadd']} mm of them only planned, not in the model route" if r['loopadd'] else 'Service loops in the model: '+env.fit(r['loops'],90)))))
    d.add(String((x0+x1)/2-60*mm,y-22.5*mm,extra,fontName='DV',fontSize=7))
    d.add(String((x0+x1)/2-60*mm,y-18*mm,f"Label: {env.fit(r['label'],90)}   Protection: {env.fit(r['prot'],40) or '-'}   {'SAFETY CIRCUIT' if r['safety'] else ''}   {'IN ENERGY CHAIN' if r['chain'] else ''}   Harness {r['grp']}",fontName='DV',fontSize=7))
    d.add(Line(x0,y-26*mm,x1,y-26*mm,strokeColor=colors.grey,strokeWidth=0.4)); d.add(String((x0+x1)/2-12*mm,y-30*mm,(f"L = {r['cut']} mm, PRELIMINARY"+(f"; {r['loopadd']} mm of planned service loop not in it" if r['loopadd'] else '') if r['cut'] else {'bought':'bought lead'+(f"; {r['loopadd']} mm of planned service loops not in its least length" if r['loopadd'] else ''),'piece':'one piece, see last section'}.get(r['kind'],'measure on robot 1 '+COND)),fontName='DVB',fontSize=7.5))
    return d
for r in sorted([r for r in rows if r['route']],key=lambda r:(r['grp'],key(r['id']))):
    story.append(cabdraw(r))
story+=[P('Strip and trim allowance per termination in the cut rule (proposal; the maker data of the chosen part overrides): lug 30 mm, ferrule 20 mm, MC 1,5 contact 15 mm, SB50 contact 20 mm, WAGO splice 20 mm, XT30 signal pin 15 mm, bought ends 0 mm; a termination that is not named: 30 mm, marked "termination TBC" in the wire list.',SM)]
# ---------- chain
story+=[PageBreak(),P('6. Energy chain layout (proposal)',H1)]
ch=Drawing(CW,150*mm); sc=3.0*mm/1.0  # 1 mm = 3 mm on paper? scale 3
X0,Y0=60*mm,14*mm; WI=68*3*mm/1.0/1.0
ch.add(Rect(X0,Y0,68*3*mm,120*mm,strokeColor=colors.black,fillColor=None,strokeWidth=1.2))
def lay(items,yb,hgt,label):
    tot=sum(od*3*mm for _,od,_ in items); gap=(68*3*mm-tot)/(len(items)+1); x=X0+gap
    for n,od,cl in items:
        if n=='C53': ch.add(Line(x-gap/2,yb,x-gap/2,yb+hgt,strokeColor=colors.black,strokeWidth=1.5))
        ch.add(Circle(x+od*1.5*mm,yb+hgt/2,od*1.5*mm,fillColor=colors.HexColor(CLS.get(cl,'#888')),strokeColor=colors.black,strokeWidth=0.4))
        ch.add(String(x+od*1.5*mm-5*mm,yb+hgt/2-od*1.5*mm-4*mm,n,fontName='DV',fontSize=7)); x+=od*3*mm+gap
        if n=='C19': ch.add(Line(x-gap/2,yb,x-gap/2,yb+hgt,strokeColor=colors.black,strokeWidth=1.5))
    ch.add(String(X0+68*3*mm+6*mm,yb+hgt/2,label,fontName='DV',fontSize=8))
lay([('C07a',7,'power positive'),('C07b',7,'power positive'),('C31',6,'power positive'),('C32',6,'power positive'),('C09a',7,'power positive'),('C09b',7,'power positive')],Y0+62*mm,55*mm,'outer layer: power, balanced (40 mm of 68 = 59 %)')
lay([('C19',7.5,'safety circuit'),('C40',5.5,'USB'),('C45',6.5,'CAN'),('C46',6.5,'CAN'),('C53',4.6,'power positive')],Y0+3*mm,55*mm,'inner layer: C19 alone | data | C53 (30.6 mm = 45 %)')
ch.add(Line(X0,Y0+60*mm,X0+68*3*mm,Y0+60*mm,strokeColor=colors.black,strokeWidth=1.5))
ch.add(String(X0,Y0-8*mm,'igus 1500.068.075.0, inner width 68 mm (read from the part number, to check on the igus sheet). Drawn at 3:1, ODs from the wire list. Thick lines: separators and shelf (igus 21.1 type, open OP-159).',fontName='DV',fontSize=8))
story+=[ch,Spacer(1,4),P('Outer layer 40 mm of OD (59 %) with the arm cores split to both sides; inner layer 30.6 mm (45 %): C19 alone in the first compartment, then the data cables, then C53 behind a separator. The percentages leave out the separators: the maker clearance and the inner height of igus 1500.068.075.0 are to check (needs data). The cameras of the upper body plug into the hub in the lift-top enclosure. Strain relief combs at the fixed end (MEC-013, h 752) and the moving end (UPR-J02, h 849); no tie inside the chain; moulded plugs must pass the links and combs.',SM)]
# ---------- fixing plan
story+=[PageBreak(),P('7. Fixing plan',H1),P('Spans over 150 mm from Wiring and fixing 4.2 (a record, state of rev 4.3, not computed again since) and the number of extra fixing points this proposal adds so that no span exceeds 150 mm. Places: on structure along the route; where no slot or tie eye exists, a screw mounted tie base on an M4 rivet nut or a printed tie bar.',SM)]
wf=open(env.WLD+'/Wiring_and_fixing_rev24_DRAFT.md',encoding='utf-8').read().split('\n')
i0=[k for k,l in enumerate(wf) if l.startswith('### 4.2')][0]; j=i0
while not wf[j].startswith('|'): j+=1
j+=2; sp=[]
while wf[j].startswith('|'):
    c=[x.strip() for x in wf[j].strip('|').split('|')]; j+=1
    c[5]=re.sub(r'^A1:\s*','',re.split(r'[.;,]?\s*B1\b',c[5])[0].strip())   # this paper is for A1: the B1 part of the cell is left out and not counted
    if 'OVER' in c[-1] and c[5] and c[0] in {r['id'] for r in rows if r['route']}:
        spans=[float(v) for v in re.findall(r'(\d+(?:\.\d+)?) \(',c[5])]
        add=sum(max(0,math.ceil(s/150)-1) for s in spans)
        sp.append([c[0],c[1],c[2],c[5],str(add)])
story.append(tbl([['Cable','Largest span mm','Where','All spans over 150 mm','Extra fixing points (proposal)']]+sp,[16*mm,24*mm,95*mm,CW-170*mm,35*mm],XS))
story.append(P(f'Sum over cables: {sum(int(x[4]) for x in sp)}. Counted per cable, so one point on spine S that holds ten cables is counted ten times; the real number of new mount places is smaller. The table is a record of rev 4.3 and leaves out the cables that came later (C05, C61 to C64, C68 to C70, C77). The harness failures list of issue 7 holds {FC['fixing point']} open rows of the kind "fixing point" for A1 (tie points without a mount part). Mount types: screw mounted tie base on an M4 rivet nut, printed tie bar, cushioned clamp on the 25 mm2 runs (C00 has a 355 mm span with no support).',SM))
# ---------- subsystem views
story+=[PageBreak(),P('8. Cable skeleton per subsystem',H1),P('Chassis hidden. Electronics of the subsystem in colour, other electronics and cables grey. Every routed cable of the subsystem is labelled with ID, function, wire type today and total length. The total length is that of the cable route list: route in the model plus the planned service loops that the model does not show ('+PR.LOOPT+'). Where the body covers only a part of the route, the label gives the length of the body.',SM)]
for f in ['ALL__front_right','ALL__rear_left','ALL__top','ALL__right_side','ALL__rear']:
    story+=[img(f'{env.HR}/ss/{f}.jpg',CW,Hh-40*mm),PageBreak()]
for f in sorted(glob.glob(env.HR+'/ss/*__front_right.jpg')):
    b=os.path.basename(f)
    if b.startswith(('ALL','HARN')): continue
    base=f.replace('\\','/')[:-len('front_right.jpg')]
    for v in ('front_right','rear_left','top'):
        story+=[img(base+v+'.jpg',CW,Hh-40*mm)]+k2note({'Power_dist':('C69','C78'),'Motors_mot':('C69',),'Power_supp':('C69',)}.get(b[:10],()))+[PageBreak()]
# ---------- block diagrams per harness
story+=[P('9. Block diagrams per harness, with connectors',H1),P('Generated from the wire list. Box: device. Arrow: one cable section with ID, proposed type, termination at each end and L = PRELIMINARY cut length of the wire list in mm (- = no cut length).',SM)]
def nz(t,cid):
    if t.startswith('to confirm'): return f'end of {cid}: {t}'   # an end that no source names is its own box, never shared by two cables
    m=re.match(r'^-?((?:QS|Q|K|F|X|A|S|T|J)\d{1,2}[a-z]?)\b',t.strip())
    if m: return '-'+m.group(1)
    return '\\n'.join(textwrap.wrap(env.fit(env.ends(t),240),44))
for g in sorted(G):
    dot=['digraph G { rankdir=LR; nodesep=0.2; ranksep=0.6; node [shape=box,fontname="DejaVu Sans",fontsize=10,style=filled,fillcolor="#eceff1"]; edge [fontname="DejaVu Sans",fontsize=7.5];']
    for r in G[g]:
        for k,l in enumerate(r['links']):   # a cable whose end names two devices is drawn to each of them
            a,b=[nz(l[s][0],r['id']).replace('"',"'") for s in ('a','b')]
            if not a or not b or a.startswith('replaced'): continue
            c=CLS.get(r['cls'],'#555555'); w=re.findall(r'wire (\d)',l['a'][1]+' '+l['a'][2]) or re.findall(r'wire (\d)',l['b'][1]+' '+l['b'][2])
            lab=f"{(r['id']+' '+r['sec']).strip()}{(', wire ' if len(set(w))==1 else ', wires ')+', '.join(sorted(set(w))) if w and l['full'] else ''}\\n{r['ptype']}  L {blen(r,k)}\\n{TERMN[r['e1'][0]]} / {TERMN[r['e2'][0]]}"
            dot.append(f'"{a}" -> "{b}" [label="{lab}",color="{c}",fontcolor="{c}"];')
    if any('"-F13"' in x for x in dot): dot.append('"-F13" [label="-F13\\n'+F13.replace('; ','\\n')+'"];')
    dot.append('}'); open(f'{env.HR}/bd_{g}.dot','w',encoding='utf-8',newline='\n').write('\n'.join(dot)); env.dot(f'{env.HR}/bd_{g}.dot',f'{env.HR}/bd_{g}.png',110)
    story+=[P(f'Harness {g}: {PR.GROUPS[g]}',H2)]+k2note([r['id'] for r in G[g]])+[img(f'{env.HR}/bd_{g}.png',CW,Hh-55*mm),PageBreak()]
story+=[P('Power single line (from the wire list and the protection schedule; topology owned by the electrical lead)',H2)]
pl='''digraph P { rankdir=TB; ranksep=0.45; nodesep=0.3; node [shape=box,fontname="DejaVu Sans",fontsize=10,style=filled,fillcolor="#fff3e0"]; edge [fontname="DejaVu Sans",fontsize=8,color="#c62828",fontcolor="#c62828"];
BAT [label="Battery 8S LiFePO4\\n2 x 4S trays, C00 link\\nDaly BMS on minus side",fillcolor="#e8f5e9"];
F0 [label="-F0 Class T 110 A"]; QS1 [label="-QS1 key switch"]; X1 [label="-X1 WPD 100 feed block"];
P1 [label="pin busbar node P1\\n5ST3730 (63 A)"]; Q11 [label="-Q11 C6 control supply, K1/K2 coil circuit\\nalways on"]; Q12 [label="-Q12 C6 5 V supply and USB hub\\nalways on"]; Q13 [label="-Q13 C6 screen, head light, fan\\nalways on"]; Q14 [label="-Q14 C10 computer\\nalways on"]; Q15 [label="-Q15 C13 arm L\\nbefore K1"]; Q16 [label="-Q16 C32 traction\\nbefore K1"];
Q18 [label="-Q18 5SY4125-7 C25\\narm R + lift, before K1"]; K [label="-K1 / -K2 ABB AF26\\npole 1 traction, pole 2 arm L,\\npole 3 arm R + lift",fillcolor="#ffebee"];
P2 [label="pin busbar node P2"]; Q19 [label="-Q19 C13 arm R"]; Q20 [label="-Q20 C16 lift"];
ZLAC [label="ZLAC8015D traction",fillcolor="#efebe9"]; ARML [label="arm L (J-ARM-L)",fillcolor="#fce4ec"]; ARMR [label="arm R (J-ARM-R)",fillcolor="#fce4ec"]; LIFT [label="lift box B IFX007T, DOLD column",fillcolor="#fce4ec"];
SB50 [label="SB50 charge inlet and -Q17\\ncan be live with key switch -QS1 off",fillcolor="#e8f5e9"]; Q17 [label="-Q17 C32 charge"];
BAT -> F0 [label="C01 P1"]; F0 -> QS1 [label="C02 P1"]; QS1 -> X1 [label="C03 P1"]; X1 -> P1 [label="C61 P2 16 mm2 (63 A device proposed)    "]; X1 -> Q18 [label="C77 P3"];
P1 -> Q11; P1 -> Q12; P1 -> Q13; P1 -> Q14; P1 -> Q15; P1 -> Q16;
Q16 -> K [label="C05 to K1 pole 1"]; Q15 -> K [label="C62 to K1 pole 2    "]; Q18 -> K [label="C63 to K1 pole 3"]; K -> K [label="C65 to C67 K1 to K2 (no body)"]; K -> ZLAC [label="C06 P3"]; K -> ARML [label="C07 P4 from K2 terminal 4 via R-PWR-L"]; K -> P2 [label="C64 P3"]; P2 -> Q19; P2 -> Q20; Q19 -> ARMR [label="C09 P4 via R-PWR-R"]; Q20 -> LIFT [label="C16 P5 2 x 2.5"];
SB50 -> Q17 [label="C11 (= C13) P3"]; Q17 -> QS1 [label="C99 tap on the battery side of QS1 (open, electrical lead)",style=dashed];
}'''
open(env.HR+'/pl.dot','w',encoding='utf-8',newline='\n').write(pl); env.dot(env.HR+'/pl.dot',env.HR+'/pl.png',110)
story+=[img(env.HR+'/pl.png',CW,Hh-70*mm),P('Feed lines between K1/K2 poles and breakers as named in the wire list; the exact pole links C65 to C67 have no body in the model. Returns run to the negative stud bar (not defined yet, U19, U20). Nothing in this diagram is a design change.',XS),PageBreak()]
cn='''digraph C { rankdir=LR; node [shape=box,fontname="DejaVu Sans",fontsize=10,style=filled,fillcolor="#fffde7"]; edge [fontname="DejaVu Sans",fontsize=8,color="#b8860b",fontcolor="#8d6e00"];
H723 [label="NUCLEO-H723ZG\\n(base controller, cartridge ELP-R)",fillcolor="#ede7f6"]; T1 [label="CAN1: KAmod CAN TJA1051 on CBC-01\\n120 Ohm by switch TERM ON/OFF, position TBC"]; ZL [label="ZLAC8015D\\nend termination: to confirm on the delivered unit",fillcolor="#efebe9"];
T2 [label="CAN2: KAmod CAN TJA1051 on CBC-01\\n120 Ohm by switch TERM ON/OFF, position TBC"]; BMS [label="Daly BMS, CAN port\\nBMS internal 120 Ohm (schematic v2 sheet 3)",fillcolor="#e8f5e9"]; T3 [label="CAN3 base end: KAmod CAN TJA1051 on CBC-01\\n120 Ohm by switch TERM ON/OFF, position TBC"]; T4 [label="CAN3 lift end, lift box A: KAmod CAN TJA1051 on CBC-01\\n120 Ohm by switch TERM ON/OFF, position TBC"]; G491 [label="NUCLEO-G491RE lift",fillcolor="#ede7f6"];
J [label="Computer\\nJetson Orin on the J401 carrier\\ncan0 / can1",fillcolor="#e3f2fd"]; AL [label="arm L motors\\nfar end termination in the arms: open",fillcolor="#fce4ec"]; AR [label="arm R motors\\nfar end termination in the arms: open",fillcolor="#fce4ec"];
H723 -> T1; T1 -> ZL [label="CAN1 C22 S1, 500 kbit/s"]; H723 -> T2; T2 -> BMS [label="CAN2 C71 + C105 (no body), 250 kbit/s"]; H723 -> T3; T3 -> T4 [label="CAN3 C24 S1 via J-LIFT, 500 kbit/s"]; T4 -> G491;
J -> AL [label="C45 S1 through the chain"]; J -> AR [label="C46 S1 through the chain"];
H723 -> J [label="Ethernet C106 S4 (host link)",color="#6a1b9a",fontcolor="#6a1b9a"];
}'''
open(env.HR+'/cn.dot','w',encoding='utf-8',newline='\n').write(cn); env.dot(env.HR+'/cn.dot',env.HR+'/cn.png',110)
story+=[P('CAN topology and host link',H2),img(env.HR+'/cn.png',CW,Hh-80*mm),P('Each bus is point to point with exactly two 120 Ohm ends (check: 60 Ohm between CAN_H and CAN_L with power off, '+COND+'). Which of the four CAN boards terminate: to confirm by the electrical lead. Bit rates: CAN1 and CAN3 500 kbit/s, CAN2 250 kbit/s (package papers); arm buses: to confirm by the electrical lead. Stop loop: copy of schematic v2 sheet 7 to be added by the electrical lead; the generated H3 diagram shows -F13 in the PNOZ feed, not fitted by the input of 24 Dec 2026 (two states, OP-478), and leaves out PNOZ-CF.',XS),PageBreak()]
# ---------- risks
story+=[P('10. Risks found and proposed fixes',H1)]
RK=[('F0 110 A above the rating of the 25 mm2 cable on record (77 to 88 A, 70 C PVC, E-15)','P1 with 105 C or higher insulation and a maker rating above 110 A in free air; or F0 of 100 A if the BMS and traction peaks allow','electrical lead'),
 ('Pin busbar 5ST3730 up to 63 A under breakers of 73 A in sum, only F0 110 A upstream; feed terminal needs 16.8 mm, 15.0 mm free','feed P1 with P2 16 mm2 from X1 through a fuse or breaker of 63 A or less, or split P1 in two bars; give the feed terminal its 16.8 mm or feed through the first breaker (L-44)','electrical lead'),
 ('C61, C77, C99 have only F0 110 A upstream; C00 has no fuse','C61 in P2 16 mm2 behind a device of 63 A or less, C77 in P3; questions to the electrical lead for the charge tap C99 (stud, size, protection); C00 as short as possible, double insulated, held at both ends','electrical lead'),
 ('No selectivity Q18 25 A over Q19 13 A and Q20 16 A, all C curve','accept for the lab robot and write it in the commissioning document (zone 3 stays behind K1/K2; feeding Q19/Q20 directly from X1 is rejected because it would take arm R and the lift out of the stop circuit)','electrical lead, owner'),
 (f'Separation of power and signal is not kept in {FC["separation of power and signal"]} listed sections of A1 (failures list of issue 7): C19 of the upper emergency stop runs beside arm power in the riser, at both ends of the energy chain and in the lift-top enclosure. One more place, behind the moving end of the chain, where the routes of C19 and of C07 and C09 overlap in the model, is not accepted and not passed (Wiring and fixing). The separators of the chain are not confirmed (OP-159)','own compartment in the chain (section 6), own lane in the riser, M12 shielded chain rated cordset, ties never shared with power','design team, electrical lead'),
 (f'{FC["bend radius"]} open rows of the kind "bend radius" in A1 (failures list of issue 7), {BCH} of them on the chosen types C07, C09, C19 and C53, {BC0} on the short legs of C00 and C01','re-route at the riser top, chain exit and lift-top enclosure with 45 degree runs; move the R-PWR window 10 mm; lug angle variants (45 or 90 degree lugs) at the tray terminals','design team'),
 ('Chain cables not chain rated (C40, C45, C46, C31, C32; C53 no chain value)','S1 and P5 chain rated; C40: part to confirm by the electrical lead; ask SICK for the chain value of DOL-0804-G02MRN or take an M12 cordset with a chain rating','electrical lead'),
 (f'{FC["fastener"]} places closer than 5 mm to a fastener in A1 (failures list of issue 7; {FC["clearance to a part"]} open rows for other parts)','these places cannot be cured by a route alone: a low screw head, another terminal place or a part change; minimum 5 mm to any screw head or thread end','design team'),
 ('Free spans over 150 mm in 29 of 39 cables of A1 (Wiring and fixing 4.2, a record of rev 4.3)','extra fixing points as in section 7','design team'),
 ('Contact ratings missing: XT30(2+2) power contacts and 16 AWG lead behind 13 A','ask the arm kit supplier and Amass for the rating; if below 13 A, lower Q15/Q19 or use the arm makers lead rating','electrical lead'),
 ('JST GH 1.25 with 0.34 mm2 (C46) and the unshielded can0 pair in C14a (H-08)','bought GH pigtails through MC 1,5; CAN of the computer on its own S1 cable, not in the power plug','electrical lead, firmware'),
 ('ID collisions: BOM v5.5.2 C45 = node M link, C46 = precharge set; package C45, C46 = arm CAN','one ID map before labels are printed (section 11)','design team, electrical lead'),
 ('Placeholder bodies give no cut (C11 13 mm, C70 one wire, C45/C46 end at R-SIG, C53 partial)','measure on robot 1 '+COND+'; no cut in the cut list','design team'),
 ('Uplink C40 of the USB hub: no chain rated certified USB 3 cable in one piece of 2.6 to 3.0 m found (search of 28 December 2026); two ZED Mini and two wrist cameras share one 5 Gbit/s uplink','one cable without a coupler stays the rule; the nearest catalogue parts stand on the open-questions sheet of the package; bandwidth budget to check','electrical lead'),
 ('CAN boards KAmod CAN TJA1051: the short leads to J-CAN1 and J-LIFT, the pair in lift box A and the mating plugs are in no row of the wire list','the electrical lead names lead, plug and termination; then the rows are added','electrical lead'),

 ('Planned service loops that the model does not show: '+PR.LOOPT+' (cable route list). The cut and catalogue lengths of the wire list start from the route in the model and leave them out','confirm these loops; if they stay, the three lengths grow by them before cutting or buying','electrical lead'),
 ('Cut lengths of BOM v5.5.2 come from rev 3.0 routes','use the PRELIMINARY cut column of the wire list of issue 7; cut only after the first article check','electrical lead')]
story.append(tbl([['Finding (numbers from the sources)','Proposed fix','Decides']]+[list(x) for x in RK],[130*mm,CW-180*mm,50*mm],SM))
# ---------- BOM differences
story+=[PageBreak(),P('11. Differences between BOM v5.5.2 Harness sheet, the issue 7 model and this proposal',H1),P('The workbook of BOM v5.5.2 was not available for this edition: the BOM cells are those printed in the first edition of 27 December 2026. Rows of the wire list of issue 7 only.',SM),Spacer(1,5)]
dd=[]
for r in sorted(rows,key=lambda r:key(r['id'])):
    if r['ev_type'] or r['ev_cut']:
        diff=''
        if r['cut'] and r['ev_cut'] and abs(r['cut']-float(r['ev_cut']))>100: diff=f"cut differs by {r['cut']-float(r['ev_cut']):+.0f} mm"
        if r['ev_note']: diff='. '.join(q for q in (r['ev_note'],diff) if q)
        dd.append([f"<b>{r['id']}</b> {r['sec']}",env.fit(str(r['ev_type']),120),env.fit(str(r['ev_status'] or ''),120),env.fit(r['gauge_now'],100),r['ptype'],str(r['ev_cut'] or '-'),str(r['cut'] or cutt(r)),diff])
story.append(tbl([['Cable','BOM v5.5.2 type','BOM v5.5.2 status','Model type now','Proposed','Cut v5.5.2','Cut, PRELIMINARY','Note']]+dd,[22*mm,64*mm,64*mm,58*mm,22*mm,20*mm,42*mm,CW-292*mm],XS))
# ---------- build order
story+=[PageBreak(),P('12. Build and test order (proposal)',H1)]
for t in ['1. Bench: make H7 chain harness complete with both breakouts and labels; fill the chain on the bench with separators; continuity test.',
 '2. Bench: make H2 and H3 looms on formboards from the cut list; make H5 and H1 cables; test every cable (continuity, polarity, shield, insulation, labels).',
 '3. Robot, base: fit H1 battery and main power, then H5 on the DIN rails, then H6 traction and brakes, '+DEAD+' '+BATT,
 '4. Robot, base, '+COND+': fit H3 safety loop, then H2 data and signal; tie every 150 mm; check 5 mm to fasteners and bend radii with a gauge.',
 '5. Robot, lift, '+COND+': fit the chain with H7, strain relief at both ends; then H4 at the lift box and the lift-top enclosure.',
 '6. Checks before power, only in the dead state that the electrical lead has named in writing (OP-98): continuity through all connectors against the wire list; insulation check with electronics disconnected; label check; photos of every zone for the record.',
 '7. Power-on steps of the commissioning document DOC-030, the hardwired safety chain test signed by two people, then the rest of commissioning.']:
    story.append(P(t,B))
story+=[P('Order of the steps from proposal to the first harness',H2)]
for t in ['Step 1: decision call owner and electrical lead on the decision page; answers written into the wire list.','Step 2: corrected wire list and terminal schedule from the electrical lead; cut list re-run.','Step 3: order what is missing after a lead time check; first article per tool, die and terminal pair (pull test, cut section).','Step 4: cut and bench test H1, H3, H5, H6.','Step 5: fit on robot 1, check fixing, bends and clearances, and measure H2 and H7 as built, '+DEAD+' '+BATT,'Step 6: cut H2 and H7, fill the chain on the bench; fit on robot 1 '+COND+'.','Step 7: pre-power checks, only in the dead state that the electrical lead has named in writing (OP-98); the electrical lead signs the as-built cut list; then DOC-030.']:
    story.append(P('• '+t,SM))
story+=[P('What the safety chain test must cover for the harness (test content for the electrical lead; no logic is changed)',H2),P('No test of this list is started before HOLD POINT 5-A of OAMR2-DOC-030 is met.',SM)]
for t in ['Each stop opens both channels; each channel opened on its own.','Unplug and re-plug each J-STOP: no restart without RESET.','Shorts between channels and to 24 V or 0 V at each connector, with the result the PNOZ mode requires.','A simulated welded K1 or K2 blocks reset.','After a stop: 0 V at the ZLAC input, J-ARM-L, J-ARM-R and the IFX007T; both brakes applied; always-on loads still live.','Repeat at the lift bottom and top, and after chain cycling with the loop monitored.','Insulation test from the stop loop to the power cables, '+COND+'. The Y32 readout is not evidence.','Signed by two people; repeated after any harness change.']:
    story.append(P('• '+t,SM))
# ---------- review
story+=[PageBreak(),P('13. Review of the first edition (record)',H1)]
for line in REV.split('\n'):
    if line.startswith('## '): story.append(P(line[3:],H2))
    elif line.startswith(('- ','* ')): story.append(P('• '+line[2:],SM))
    elif line.strip(): story.append(P(line,B))
def deco(cv,doc):
    cv.saveState(); cv.setFillColor(colors.HexColor('#b71c1c')); cv.setFont('DVB',8); cv.drawString(12*mm,Hh-7.5*mm,env.STATUS); cv.setFont('DV',7.5)
    cv.drawRightString(W-12*mm,Hh-7.5*mm,'PROPOSAL. Not released for cutting. Safety circuit topology unchanged, decided by the electrical lead.')
    cv.setFillColor(colors.black); cv.drawString(12*mm,8*mm,f'OpenAMRobot 2.0, harness design proposal, {env.ISSUE}, {env.CONF}, {env.DATE}'); cv.drawRightString(W-12*mm,8*mm,f'page {doc.page}'); cv.restoreState()
doc=BaseDocTemplate(sys.argv[1],pagesize=landscape(A3),leftMargin=12*mm,rightMargin=12*mm,topMargin=10*mm,bottomMargin=14*mm,title=f'OpenAMRobot 2.0 {env.ISSUE} {env.CONF}: harness design proposal, PRELIMINARY',author=env.AUTHOR,subject=env.STATUS)
doc.addPageTemplates([PageTemplate(frames=[Frame(12*mm,14*mm,W-24*mm,Hh-24*mm,id='f')],onPage=deco)])
doc.build(story); print('ok')
