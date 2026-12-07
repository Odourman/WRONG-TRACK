from independent_model import *
import csv,re
bounds=[]
for b,g in enumerate(G):
 coords=[]
 for x in range(192):
  for n in (g['next'][x],g['alt'][x]):
   if n==255:continue
   for p in range(8):
    xx,yy=coord({'h0':x,'dest':n,'phase':p},0);coords.append((xx,yy,n-x))
 ylo=min(y for x,y,d in coords);yhi=max(y for x,y,d in coords)
 sym={w[0]:int(w[1],16) for l in (D/f'build/production/romdev_v/build/bank{b}.sym').read_text().splitlines() if (w:=l.split()) and len(w)>1 and len(w[1])==4 and all(c in '0123456789abcdef' for c in w[1])}
 # conservative union of pointer lows over all valid graph edges/substeps, including nonrendered inactive pointers.
 pts={}
 for key,base in [('G0-horizontal',sym['Shape0']+48),('G0-vertical',sym['Shape0V']+48),('G1',sym['Shape1']+48),('M0/M1',sym['ShapeM']+48),('explosionA',sym['ExplosionA']),('explosionB',sym['ExplosionB'])]:
  lows=[(base&255)-y for x,y,d in coords];assert min(lows)>=0 and max(lows)+47<256
  pts[key]={'pointer_low_min':min(lows),'pointer_low_max':max(lows),'highest_indexed_address':hex((base&0xff00)+max(lows)+47),'crossing':False,'hotspot_overlap':(base&0xff00)+max(lows)+47>=0xfff6}
 assert not any(x['hotspot_overlap'] for x in pts.values())
 pf=[(n,hex(sym[n]),hex(sym[n]+47)) for n in ['Rail0','Rail1','Rail2','Rail3','Rail4','Rail5','RailColor','RailColorArmed','RailColorWarning','RailColorWarningArmed','RailColorClosed','RailColorClosedArmed','BaseColor','BaseColorArmed']];assert all((int(a,16)&255)+47<256 for _,a,z in pf)
 h=[]
 for label,idx in [('GraphPacked',95),('PackedDelta',5),('Q4Quota',9),('GateLimits',9),('Points',3),('RiskPoints',3),('RiskHundreds',3),('FontHigh',49),('FontLow',49),('FontRevLow',49),('FontRevHigh',49),('ColorOffsets',5),('ColorHigh',5),('SfxPitch',6),('SfxType',6)]:
  a=sym[label];h.append({'label':label,'start':hex(a),'max_index':idx,'page_crossing_possible':(a&255)+idx>=256})
 bounds.append(dict(bank=b,valid_edge_phase_combinations=len(coords),x_min=min(x for x,y,d in coords),x_max=max(x for x,y,d in coords),y_min=ylo,y_max=yhi,sprite_pointer_bounds=pts,pf_ranges=pf,indexed_tables=h))
cfg=json.load(open(D/'build_cfg.json'));out={'banks':bounds,'static_branch_page_crossings':len(cfg['page_crossing_branches_reachable']),'crossing_branches':cfg['page_crossing_branches_reachable'],'scope':'Valid graph nodes and substeps; font page crossings in nonvisible HUD included by interpreter; no proof for arbitrary RAM corruption or every possible pointer state.'};(D/'resource_bounds.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2)[:5000])
