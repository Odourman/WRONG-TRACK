from pathlib import Path
import hashlib, json,re,collections
R=Path(__file__).parent
p=R/'native_results.json';r=json.loads(p.read_text());r['extended']['phase']={}; guards={};events={}
for case in ['route6','solo','worst_duo']:
 b=(R/'baseline/test'/f'{case}.log').read_bytes(); s=(R/'single/test'/f'{case}.log').read_bytes(); a=(R/'phase/test'/f'{case}.log').read_bytes(); assert a==b==s
 r['extended']['phase'][case]=r['extended']['baseline'][case].copy();t=b.decode(); blocks=re.findall(r'PC=([0-9a-f]{4}) .*?SP=([0-9a-f]{2}).*?\n((?:[0-9a-f]{8}  [^\n]+\n){8})INTIM=0x([0-9a-f]{2}).*?TIMINT=(true|false)',t)
 assert len(blocks)==3600,(case,len(blocks)); badg=badstack=0;states=[]
 for pc,sp,ram,intim,tim in blocks:
  x=bytes.fromhex(' '.join(l.split('|')[0][10:].strip() for l in ram.splitlines()));assert len(x)==128
  badg+=x[0x6f:0x74]!=b'\xa5'*5;badstack+=x[0x76:0x7a]!=b'\xa5'*4
  if pc=='f003':states.append(x)
 guards[case]={'checkpoints':len(blocks),'EF_F3_canary_failures':badg,'F6_F9_stack_canary_failures':badstack,'sampled_min_sp':min(int(x[1],16) for x in blocks)}
 def count(f):return sum(f(a)!=f(b) for a,b in zip(states,states[1:]))
 events[case]={'sampled_overscan_states':len(states),'gate_bit_changes':count(lambda x:x[0x4b]&0x40),'lives_bits_changes':count(lambda x:x[0x4b]&0x3f),'score_bytes_changes':count(lambda x:x[0x4d:0x51]),'goods_bytes_changes':count(lambda x:x[0x49:0x4b]),'heading_changes':count(lambda x:(x[0x53],x[0x56])),'history_changes':count(lambda x:x[0x39:0x43])}
r['extended_guard_checks_baseline_identical_all_three']=guards;r['extended_sampled_state_events_baseline_identical_all_three']=events;p.write_text(json.dumps(r,indent=2));print(json.dumps({'guards':guards,'events':events},indent=2))
