#!/usr/bin/env python3
"""Positive and negative controls for reset, edge, and phase oracles."""
import json
from pathlib import Path

def is_level9_reset(p, s):
    return (s['screen']==1 and s['bank']==p['bank'] and
            s['level']==9 and p['level']==9 and s['head']==0x23 and
            s['dest']==0x24 and s['phase']==0 and s['cargo']==0 and
            s['delivered']==0 and p['delivered']==2 and s['score']>=p['score'])

def edge_ok(a, b, graph):
    return graph['next'][a]==b or graph['alt'][a]==b

def phase_ok(previous, current):
    return current==(previous+1)%8

p={'screen':1,'bank':0,'level':9,'head':0x5D,'dest':0x5E,'phase':7,
   'cargo':3,'delivered':2,'score':9999}
s={'screen':1,'bank':0,'level':9,'head':0x23,'dest':0x24,'phase':0,
   'cargo':0,'delivered':0,'score':9999}
assert is_level9_reset(p,s), 'capped score must allow a legitimate same-bank reset'
for key,value in [('head',0x24),('phase',1),('bank',1),('level',8),
                  ('dest',0x25),('cargo',1),('delivered',1),('score',9998)]:
    bad=dict(s); bad[key]=value
    assert not is_level9_reset(p,bad), f'negative control failed for {key}={value}'

path=Path(__file__).parents[4]/'production/graphs.json'
graphs=json.loads(path.read_text())
g=graphs[0]
a=next(i for i,v in enumerate(g['next']) if v!=255 and g['alt'][i]==255)
b=g['next'][a]
c=next(i for i,v in enumerate(g['next']) if v!=255 and i!=b and v!=b)
assert edge_ok(a,b,g), 'valid map edge must pass'
assert not edge_ok(a,c,g), 'impossible route edge must fail'
assert phase_ok(7,0), 'phase wrap at cell entry must pass'
assert not phase_ok(4,4), 'stalled phase must fail'
assert not phase_ok(4,6), 'skipped phase must fail'
print('level-9 capped-score positive + 8 negative controls; valid/invalid edge and phase controls PASS')
