"""The two tables of the electronics book as CSV: devices, and connectors with every cable end. MIT.   tables.py OUTDIR
Rows of the connector table: every cable end of the wire list that lands on a part of the model (one row for each device where an end names two),
the leads named only in the package papers,
and at the end every cable of the wire list with no end on a part of the model. So every cable ID of the wire list stands in the table."""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]; import env
import csv,pickle
import diag
DD=diag.DD; R=diag.R; out=sys.argv[1]; os.makedirs(out,exist_ok=True)
def write(name,head,rows):
    p=f'{out}/{name}_{env.TAG}.csv'
    with open(p,'w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,lineterminator='\r\n'); w.writerow(head); w.writerows([[str(c).replace('\u2013','-').replace('\u2014','-') for c in r] for r in rows])
    print(os.path.basename(p),len(rows),'rows')
write('Electronics_devices',['ref','designation','name','zone','subsystem','part','function','mounting','supply','bus','soldering','status','warning'],
 [[d['ref'],d['tag'],d['name'],d['zone'],d['sub'],d['part'],d['func'],d['mount'],d['supply'],d['bus'],d['solder'],d['status'],d['warn']] for d in R])
rows=[]
for d in R:
    for e in d['ends']:
        q=e['raw']; warn=''
        if e['id'] in diag.K2C: warn='do not wire from this table: auxiliary block of K2 to designate by the electrical lead; '
        fr=diag.refs_of(e['farfull'],e['fconfull']); far=(fr[0]+' ' if fr else '')+diag.f13(q['far']); fcon=diag.farcon(e)
        rows.append([d['ref'],d['tag'],q['con'],q['pin'],e['cid'],q['typ'],q['term'],far,fcon,e['cls'],e['safe'],warn+q['st'],'wire list A1'])
    for c in d['extra']: rows.append([d['ref'],d['tag'],c[0],'',c[1],'','',c[2],'','','',c[3],'package papers'])
c=diag.cl
for r in diag.WL:
    if r['ID'] in DD['nol']:
        sec=c(r['Section']); cid=r['ID']+(f' ({sec})' if sec and sec!='1 of 1' else '')
        rows.append(['-','no part in the model: '+c(r['From device']),c(r['From connector']),c(r['From pin']),cid,c(r['Gauge or type']),c(r['Terminals / ferrules']),c(r['To device']),diag.conpin(c(r['To connector']),c(r['To pin'])),c(r['Class']),'yes' if c(r['Safety circuit mark']) else '',c(r['Status']),'wire list A1, no end on a part of the model'])
write('Electronics_connectors',['ref','designation','own connector or terminal','pin','cable','type','termination (wire list)','far end device','far end connector','class','safety circuit mark','state in the wire list','source'],rows)
