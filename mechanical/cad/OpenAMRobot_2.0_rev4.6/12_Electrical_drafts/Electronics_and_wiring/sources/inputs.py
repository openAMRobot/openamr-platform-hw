"""Copies the lists and papers of the edition into <base>/wl and the fonts into <base>/fonts. Reads only. MIT.
  OAMR_LISTS=<folder of the wire list and the label list>   OAMR_ROUTES=<cable route list csv>
  OAMR_PAPERS=<folder 12_Electrical_drafts of the package>  OAMR_SOLDER=<table of the solder audit, csv>
  OAMR_FAILURES=<harness failures list, csv>
  OAMR_FONTS=<folder with the DejaVu fonts: DejaVuSans, DejaVuSans-Bold, DejaVuSansCondensed, DejaVuSansCondensed-Bold>"""
import os, sys, shutil, hashlib, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import env
E = lambda k: os.environ[k].replace('\\', '/')
JOBS = [(E('OAMR_LISTS') + '/Wire_list_rev4.6_A1.csv', 'A1.csv'), (E('OAMR_LISTS') + '/Label_list_A1.csv', 'Label_list_A1.csv'),
        (E('OAMR_ROUTES'), 'Cable_route_list.csv'), (E('OAMR_SOLDER'), 'solder_audit.csv'), (E('OAMR_FAILURES'), 'Harness_check_failures.csv')]
JOBS += [(E('OAMR_PAPERS') + '/' + f, f) for f in ('Wiring_and_fixing_rev24_DRAFT.md', 'Harness_routing_findings_rev4.6_DRAFT.md', 'Protection_schedule_rev4.6_DRAFT.md', 'Harness_replacements_rev4.6.md',
         'Connector_and_riser_table_rev24_DRAFT.md', 'Electrical_open_points_rev24_DRAFT.md', 'Host_interface_map_rev24_DRAFT.md', 'Lift_box_B_wiring_and_analysis_rev4.6.md', 'Bonding_and_0V_question_rev24_DRAFT.md')]
rec = {}
for s, t in JOBS:
    d = open(s, 'rb').read(); open(f'{env.WLD}/{t}', 'wb').write(d); rec[t] = dict(sha256=hashlib.sha256(d).hexdigest(), bytes=len(d))
json.dump(rec, open(env.WLD + '/inputs.json', 'w'), indent=1)
# OAMR_DROP=<pattern>: a phrase that is left out of the cells of the wire list (record of a paper that is not public); nothing else in the cell changes
import re
p = env.WLD + '/A1.csv'; s = open(p, encoding='utf-8-sig', newline='').read()
s, n = re.subn(os.environ.get('OAMR_DROP') or r'(?!)', '', s); open(p, 'w', encoding='utf-8-sig', newline='').write(s); print('phrases left out:', n)
for a in ('DejaVuSans', 'DejaVuSans-Bold', 'DejaVuSansCondensed', 'DejaVuSansCondensed-Bold'): shutil.copyfile(f"{E('OAMR_FONTS')}/{a}.ttf", f'{env.FONTS}/{a}.ttf')
print('inputs', len(rec), 'fonts', sorted(os.listdir(env.FONTS)))
