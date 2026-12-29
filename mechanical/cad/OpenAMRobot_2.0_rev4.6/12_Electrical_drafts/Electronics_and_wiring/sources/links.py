"""Which device takes which connector and pin of a cable end. MIT.
An end cell of the wire list can name two devices ("wire 1: device -K1; wire 2: device -U1"), or carry the terminal in the device name
("K1 terminal 2"). links(row) gives one link for every pair of devices, each side as (device, connector, pin), in the words of the row:
its cells and, where a rule below names it, its note. Nothing is added: where the row names no landing, the link says so.
A changed row or a new cell with two devices stops the run, so no old text can stay in the books.
  links.py   lists every cable with an end cell that names two devices, and what is made of it"""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]; import env
import re,csv
TBC='to confirm by the electrical lead'
def cl(s): return re.sub(r'\s+',' ',(s or '').replace('\n',' ')).strip()
def wires(s):
    """'wire 1: a; wire 2: b' -> {'1':'a','2':'b'}; empty where the cell does not count wires"""
    p=re.split(r'(?:^|;\s*)wire (\d+):\s*',s); return {p[i]:p[i+1].strip(' ;') for i in range(1,len(p)-1,2)}
def by_wire(F,T):
    """both cells count the wires: one link per pair of devices, with the wires that run between them"""
    wf,wt=wires(F[0]),wires(T[0]); G={}
    def part(E,w,k): return (re.sub(r'^device ','',w[k]) if w else E[0],*[(wires(c).get(k,'') if wires(c) else c) for c in E[1:]])
    for k in sorted(set(wf)|set(wt),key=int):
        a,b=part(F,wf,k),part(T,wt,k); G.setdefault((a[0],b[0]),[]).append((k,a,b))
    j=lambda q,s,i:'; '.join(f'wire {v[0]}: {v[s][i]}' for v in q if v[s][i])
    return [((da,j(q,1,1),j(q,1,2)),(db,j(q,2,1),j(q,2,2))) for (da,db),q in G.items()]
FIND='Finder 38.91.7.024.9024 on rail R2'; H723='-A3 NUCLEO-H723ZG'; NODE='node N = terminal block PT 2,5-TG with the pull-up 2.2 kOhm to 3V3'; PCO='two terminal blocks PT 2,5-TG with P-CO (47 kOhm and 3.9 kOhm) on the breaker rail of the front bay'
# cable -> (what the row must say, the links made from it)
RULE={
 'C24':([('To device','CTL-017-CAN and -A10 NUCLEO-G491RE'),('To connector','CN7'),('To pin','6, 8'),('Note','*3-pin Phoenix MC 3.81 plug of the board, print CAN H, GND, CAN L'),('Note','*the mating plug is a separate purchase, article '+TBC),('Note','*the pair from the jacket of this cable to it has no body, '+TBC)],
  lambda F,T:[(F,('-A10 NUCLEO-G491RE','CN7','6, 8')),(F,('CTL-017-CAN','3-pin Phoenix MC 3.81 plug of the board (CAN H, GND, CAN L)','mating plug and the pair from the jacket of C24 to the board: '+TBC))]),
 'C68':([('To device','-T1 SD-50B-24 and -K10'),('To connector','+Vin; 13, 23'),('To pin','return core: from device -T1 SD-50B-24 / terminal -Vin (row S7-03); far end: '+TBC)],
  lambda F,T:[(F,('-T1 SD-50B-24','+Vin','return core: terminal -Vin, its far end: '+TBC+' (row S7-03)')),(F,('-K10','13, 23',''))]),
 'C70':([('From device','wire 1: device -K1; wire 2: device -U1 ZLAC8015D'),('From connector','wire 1: NO auxiliary; wire 2: J3'),('From pin','wire 1: x4; wire 2: BGND'),('To device',TBC),
   ('Note','*wire 1 from -K1 NO auxiliary x4 to -U1 J3 J3+ (row S1-44); wire 2 from -U1 J3 BGND to the net 0 V 24 (row S7-12), landing terminal not drawn: '+TBC)],
  lambda F,T:[(('-K1','wire 1: NO auxiliary','x4'),('-U1 ZLAC8015D','wire 1: J3','J3+')),(('-U1 ZLAC8015D','wire 2: J3','BGND'),('0 V 24','wire 2: landing terminal not drawn: '+TBC,''))]),
 'C99':([('From device','battery side of -QS1 between -F0 and -QS1, node P0'),('From connector','tap stud: '+TBC),('Note','*tap stud between -F0 and -QS1 not named (the two studs of C02: load stud of -F0')],
  lambda F,T:[((F[0],F[1]+' (load stud of -F0 or battery stud of -QS1, not named)',F[2]),T)]),
 'C100':([('From device',FIND),('From pin','wire 1: 13 (+); wire 2: 14'),('To device',f'wire 1: {NODE} and device {H723}; wire 2: device {H723}'),('To connector','wire 1: CN8-2; wire 2: GND'),('To pin','wire 1: PC8; wire 2: GND pin '+TBC),
   ('Note','*where the two wires of node N are joined (pull-up block, PC8) and whether the wires enter the control cartridge through J-IO: '+TBC+' (M-07)')],
  lambda F,T:[((F[0],F[1],'wire 1: 13 (+)'),(NODE,'wire 1: node N; where its two wires (pull-up block, PC8) are joined: '+TBC+' (M-07)','')),
   (F,(H723,'wire 1: CN8-2; wire 2: GND','wire 1: PC8, joined to node N, place of the joint open (M-07); wire 2: GND pin '+TBC))]),
 'C104':([('To device',f'{PCO}, then device {H723}'),('To connector','PA3 (ADC), GND'),('To pin','connector pin of PA3: '+TBC)],
  lambda F,T:[(F,(PCO,'terminals of the two blocks: not named in the wire list','')),((PCO,'terminals of the two blocks: not named in the wire list',''),(H723,T[1],T[2]))]),
 'C107':([('To device','SB50 plug that mates the charge inlet PWR-019 (key and colour as the inlet: '+TBC+')'),('To connector','two contacts Anderson 5915, crimped by this team')],
  lambda F,T:[(F,(T[0],'SB50 plug of the charger lead, mates the inlet: '+T[1],T[2]))]),
 'U13':([('From device','J-ARM-L, J-ARM-R')],lambda F,T:[(('J-ARM-L',F[1],F[2]),T),(('J-ARM-R',F[1],F[2]),T)]),
 'U29':([('To device','controller CAN2; cells')],lambda F,T:[(F,('controller CAN2',T[1],T[2])),(F,('cells',T[1],T[2]))]),
 'U30':([('To device','ZLAC driver, control cartridge')],lambda F,T:[(F,('ZLAC driver',T[1],T[2])),(F,('control cartridge',T[1],T[2]))])}
ALSO={'C99':'-F0 class T fuse 110 A'}   # a second part that the open landing of the From end can be on
# the cell names two devices, but the cable lands on one of them, or on none that has a name
ONE={('C64','To'):'lands on the pin busbar; -Q19 and -Q20 say which busbar',('C105','To'):'lands on the fourth CAN board; -A3 and the cartridge say where it sits',
 ('C103','To'):'one rail; the two sensor inserts say what it feeds; landing at the control cartridge open',('C102','From'):'source and protective device: neither is named',('C104','From'):'source and protective device: neither is named'}
# the wire list says "stud" at both ends on -QS1; one shared word would read as a bridged key switch. Harness_replacements: C02 "stud of -QS1 on the -F0 side", C03 "-QS1 stud on the load side"
STUD={('C02','To'):'stud on the -F0 side',('C03','From'):'stud on the load side'}
def stud(i,s,E):
    if (i,s) not in STUD: return E
    assert E[:2]==('-QS1 disconnect','stud'),f'links.py: {i} {s} no longer says "stud" of -QS1: {E}'; return (E[0],STUD[i,s],E[2])
KTERM=re.compile(r'^(?:K[12] (terminal \d)|ZLAC (RES terminals|GND-L, GND-R)|HS100 (lugs)|negative stud bar (stud \d))$')   # terminal printed inside the device cell
def names_two(d):   # a node name behind the comma is no second device
    d=re.sub(r', node \w+$','',d); return bool(wires(d) or re.search(r';| and |, | then |\bbetween\b| at device ',d)) and not d.startswith('replaced by') and not KTERM.match(d)
def term(E):
    m=KTERM.match(E[0])
    if not m or not E[1].startswith('to confirm'): return E
    t=next(g for g in m.groups() if g); return (E[0],t,E[2] if t=='RES terminals' else '')
def links(r):
    i=r['ID']; F,T=[stud(i,s,tuple(cl(r[f'{s} {k}']) for k in ('device','connector','pin'))) for s in ('From','To')]
    if i in RULE:
        need,make=RULE[i]
        for c,t in need: assert (t[1:] in cl(r[c]) if t[0]=='*' else t==cl(r[c])),f'links.py: row {i} has changed in "{c}": {cl(r[c])[:160]}'
        L=make(F,T); full=True
    elif wires(F[0]) and wires(T[0]): L=by_wire(F,T); full=True
    else:
        for s,E in (('From',F),('To',T)): assert not names_two(E[0]) or (i,s) in ONE,f'links.py: {i} {s} names two devices and has no rule: {E[0][:160]}'
        L=[(F,T)]; full=False
    return [dict(a=term(a),b=term(b),full=full,also=ALSO.get(i)) for a,b in L]
def show(E): return E[0]+': '+(', '.join(x for x in E[1:] if x) or '-')
if __name__=='__main__':
    WL=list(csv.DictReader(open(env.WLD+'/A1.csv',encoding='utf-8-sig'))); n=set()
    for r in WL:
        for s in ('From','To'):
            d=cl(r[s+' device'])
            if names_two(d): n.add(r['ID']); print(r['ID'],s,'|',d[:230],'|',ONE.get((r['ID'],s),'split by device'))
    print(len(n),'cables with an end cell that names two devices:',' '.join(sorted(n,key=lambda x:(x[0],int(re.sub(r'\D','',x))))))
    for r in WL:
        if r['ID'] in n or any(KTERM.match(cl(r[s+' device'])) for s in ('From','To')):
            for l in links(r): print('  ',r['ID'],'|',show(l['a']),' ->  ',show(l['b']))
