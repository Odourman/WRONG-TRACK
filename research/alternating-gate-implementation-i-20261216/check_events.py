import json,glob
from run_native import E,analyze
from targeted import G
out=[]; specs={}
for f in glob.glob(str(E/'AG1-M_*spec.json')):
 if 'guard' not in f:specs.update(json.load(open(f)))
for n,m in specs.items():
 d=E/'runs/AG1-M'/n
 g={x['blank'][1][0x45]:x['blank'][1] for x in analyze.epochs(d)[2] if x['blank']}
 x,y=g.get(11),g.get(12);a=m['owner'];hit=m['closed'] and m['node'] in G[m['side']];load=m['loaded'];other=1-a
 if not x or not y:out.append({'name':n,'match':False,'reason':'missing phase'});continue
 before=(x[0x43+a]>>3)&3;after=(y[0x43+a]>>3)&3;life=(x[0x4b]>>(2*a))&3;life2=(y[0x4b]>>(2*a))&3
 # Empty hit may decrement score (16-bit), life, set wait; loaded hit decrements attached.
 ok=after==before-int(bool(hit and load)) and life2==life-int(bool(hit and not load)) and (x[0x43+other]&127)==(y[0x43+other]&127) and (x[0x4b]>>(2*other)&3)==(y[0x4b]>>(2*other)&3)
 out.append({'name':n,'match':ok,'hit':bool(hit),'load':load,'attached':[before,after],'lives':[life,life2],'score_before':x[0x4d:0x51].hex(),'score_after':y[0x4d:0x51].hex()})
(E/'AG1-M_event_results.json').write_text(json.dumps(out,indent=2));print(len(out),sum(x['match'] for x in out));print([x for x in out if not x['match']][:10])
