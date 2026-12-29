"""Which part an end of the wire list lands on; CAN topology and lift box B drawing. MIT."""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]; import env
import re,pickle,collections
from reg import ZONES,SUBC
DD=pickle.load(open(env.EL+'/data.pkl','rb')); R=DD['R']; BYREF={d['ref']:d for d in R}
import csv
WL=list(csv.DictReader(open(env.WLD+'/A1.csv',encoding='utf-8-sig')))
def cl(s): return re.sub(r'\s+',' ',(s or '').replace('\n',' ')).strip()
def conpin(con,pin):   # connector and pins of a far end that is no part of the model; an open pin is not said twice
    return con if not pin or (pin.startswith('to confirm') and con.startswith('to confirm')) else (con+'; ' if con else '')+'pin: '+pin
def refs_of(dev,con):
    out=[]
    for d in R:
        for dr,cr in d['wl']:
            if re.search(dr,dev) and (cr is None or re.search(cr,con)): out.append(d['ref']); break
    return out
EC={'power positive':'#c62828','power negative':'#212121','safety circuit':'#ef6c00','CAN':'#b8860b','USB':'#1565c0','signal':'#6a1b9a'}
K2C=('C69','C78','C92','C94')   # cables on the auxiliary contacts of -K2
def f13(s): return s+' (not fitted by the input of 24 Dec 2026; two states, OP-478)' if s.startswith('-F13') else s
def farcon(e):   # connector of the far end; a far end that is no part of the model, or a cable that splits, is printed with its pins
    return e['raw']['fcon'] if refs_of(e['farfull'],e['fconfull']) and not e['full'] else conpin(e['raw']['fcon'],e['raw']['fpin'])
INTERNAL=[('E201','E203','short lead, FDCAN'),('E201','E204','short lead, FDCAN'),('E201','E205','short lead, FDCAN'),('E203','E214','bus plug CAN H, GND, CAN L'),('E205','E213','bus plug CAN H, GND, CAN L'),
('E216','E207','+5V, GND'),('E207','E201','CN11-6, CN11-8'),('E207','E203','supply (TBC)'),('E207','E204','supply (TBC)'),('E207','E205','supply (TBC)'),('E211','E201','sensor drops SNS-003'),('E210','E201','sensor drops SNS-003'),
('E211','E208','shield (proposal)'),('E210','E208','shield (proposal)'),('E214','E208','shield'),('E213','E208','shield'),('E212','E201','J-IO leads'),
('E307','E306','SNS-003 drop'),('E308','E306','SNS-003 drop'),('E309','E306','supplied lead'),('E310','E305','lead (open)'),('E606','E605','SNS-003 drop'),('E607','E605','SNS-003 drop'),('E608','E605','supplied lead'),
('E404','E401','motor lead (U30)'),('E405','E401','motor lead (U30)'),('E701','E704','LB-12: CN10-12, CN10-14'),('E704','E705','stacked headers'),('E705','E706','stacked headers'),('E705','E707','W1 to W5 feeds'),('E707','E705','parts back to pin terminals')]
CAN='''digraph C { rankdir=LR; label="@STATUS@"; labelloc=b; labeljust=l; fontname="DejaVu Sans"; fontsize=9; fontcolor="#b71c1c"; node [fontname="DejaVu Sans",fontsize=10,shape=box,style=filled,fillcolor="#fff8e1"]; edge [fontname="DejaVu Sans",fontsize=9,color="#b8860b",penwidth=2];
H [label="-A3 NUCLEO-H723ZG\\n(FDCAN x 3)",fillcolor="#ede7f6"]; J [label="-A1 computer\\nJetson Orin on the J401 carrier\\ncan0, can1\\n(termination switches under the cover)",fillcolor="#e3f2fd"];
B1 [label="CAN board CAN1\\nKAmod CAN TJA1051 on carrier CBC-01\\n120 Ohm by switch TERM ON/OFF: position TBC"]; Z [label="-U1 ZLAC8015D\\nCAN port\\nend termination: TBC on the unit"];
B2 [label="CAN board CAN2\\nKAmod CAN TJA1051 on carrier CBC-01\\n120 Ohm by switch TERM ON/OFF: position TBC"]; BMS [label="PWR-002 Daly BMS\\nCAN port (GH1.25 5-pin)\\nBMS internal 120 Ohm (schematic v2 sheet 3)\\nISO_GND reference TBC"];
B3 [label="CAN board CAN3 base end\\nKAmod CAN TJA1051 on carrier CBC-01\\n120 Ohm by switch TERM ON/OFF: position TBC"]; B4 [label="CAN board CAN3 lift end (lift box A)\\nKAmod CAN TJA1051 on carrier CBC-01\\n120 Ohm by switch TERM ON/OFF: position TBC"]; G [label="-A10 NUCLEO-G491RE\\nFDCAN1 PA11 / PA12",fillcolor="#ede7f6"];
AL [label="arm L (OpenArm kit), can0\\nfar end termination in the arms: open",fillcolor="#fce4ec"]; AR [label="arm R (OpenArm kit), can1\\nfar end termination in the arms: open",fillcolor="#fce4ec"]; RS [label="R-SIG riser\\n(OPEN, X-1)",shape=note,fillcolor="#ffffff"];
H -> B1 [label="short lead (SA-030)",color="#6a1b9a"]; B1 -> Z [label="CAN1 500 kbit/s: J-CAN1, C22 shielded"];
H -> B2 [label="short lead",color="#6a1b9a"]; B2 -> BMS [label="CAN2 250 kbit/s: C105 + joint + C71 (Daly lead)"];
H -> B3 [label="short lead",color="#6a1b9a"]; B3 -> B4 [label="CAN3 500 kbit/s: J-LIFT, C24 (carries the lift permit)"]; B4 -> G [label="LB-12 on CN10-12 / CN10-14 (landing open, SA-008)",color="#6a1b9a"];
J -> RS [label="C45 (XT30 pins 3, 4)"]; RS -> AL [label="U03 kit cable"]; J -> RS [label="C46 (GH1.25)"]; RS -> AR [label="U04 kit cable"];
lbl [shape=plaintext,style="",label="Which of the four CAN boards terminate: to confirm by the electrical lead. TBC = to confirm.\\nCheck per bus, dead state of OP-98: about 60 Ohm between CAN H and CAN L (two 120 Ohm ends).\\nCAN1: if the delivered motor driver has no termination, one 120 Ohm goes with ferrules into the bus terminal (SA-035), never soldered.\\nComputer: set the two termination switches under the bottom cover; the J401 transceivers stay in standby until a GPIO releases them.\\nArm CAN path: C45 / C46 direct from the computer (host interface map); row U11 (USB to CAN FD adapters on the hub) collides: electrical lead decides."]; }'''
def picture(name,text,dpi=130):
    p=f'{env.EL}/{name}.dot'; open(p,'w',encoding='utf-8',newline='\n').write(text.replace('@STATUS@',env.STATUS)); env.dot(p,f'{env.EL}/img/{name}.png',dpi)
if __name__=='__main__':
    picture('CAN',CAN); picture('LBB',open(os.path.dirname(os.path.abspath(__file__))+'/lbb.dot',encoding='utf-8').read()); print('ok')
