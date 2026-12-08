import csv,re,json,hashlib,subprocess
from pathlib import Path
R=Path(__file__).parent
p=R/'native'
B={v:(p/v/'rom.bin').read_bytes() for v in ('B5','B6')}
def sym(v,b):return {m[1]:int(m[2],16) for l in (p/v/f'bank{b}.sym').read_text().splitlines() if (m:=re.match(r'^(\w+)\s+([0-9a-f]{4})\b',l))}
def rb(v,b,start,end):return B[v][b*4096+start-0xf000:b*4096+end-0xf000]
def sha(b):return hashlib.sha256(b).hexdigest()
regions=[('decoder-caller',0xf407,0xf40c),('relocated-color-jump',0xf5c9,0xf5ca),('hud-setup',0xf750,0xf771),('packed-decoder/color/helper/hud-loop',0xf900,0xf97b)]
res={'banks':[],'source_blob_hashes':{},'scratch_contract':{'HudPtr':'$8E/$8F; each caller assigns low, HudPair explicitly zeroes high','HudTmp/HudA':'$B9/$BA; both assigned before any indirect read, local only','HudReverse':'$BC assigned 0 before first 2 calls, 1 before next 2 calls','HudB':'$BB no longer used in gameplay routine; unchanged screen banks require it','decimal_mode':'Reset CLD and the only SED region ends in unconditional CLD before HUD; SEI, no asynchronous interrupt or bank dispatch in HudPair','target_ranges':['$95–99','$9A–9E','$A4–A8','$A9–AD'],'valid_BCD':'00–99, each nibble 0..9; no arbitrary-corruption claim','screen_bank_aliases':'Screen MakeHud/MakeResult use existing scratch independently, byte-identical; bank-dispatch entry discards scratch facts; prior and rerun definite assignment conditional on bank/state invariant.'}}
for v in ('B5','B6'):
 for f in ('game.asm','tables.inc','graphs.json'):
  pp=p/v/'production'/f;res['source_blob_hashes'][v+'/'+f]=subprocess.check_output(['git','hash-object',str(pp)],text=True).strip()
for b in range(4):
 s,t=sym('B5',b),sym('B6',b);changed=[0xf000+i for i,(a,c) in enumerate(zip(B['B5'][4096*b:4096*(b+1)],B['B6'][4096*b:4096*(b+1)])) if a!=c];d={'bank':b,'changed':len(changed),'regions':{n:sum(lo<=x<hi for x in changed) for n,lo,hi in regions},'sha5':sha(B['B5'][4096*b:4096*(b+1)]),'sha6':sha(B['B6'][4096*b:4096*(b+1)])};assert len(changed)==sum(d['regions'].values())
 if b<2:
  assert all(s[k]==t[k] for k in ('Update','HudFast','MakeHud','AudioTick','WaitOver','WaitBlank','VisibleEnd','HudPair','QuotaMeter','FontHigh','FontLow','FontRevHigh','FontRevLow','DigOffset','GraphPacked'))
  # The relocated SetColorPtrs routine is byte-for-byte identical including its JMP target.
  a1=s['SetColorPtrs'];a2=t['SetColorPtrs'];n=s['HudPairHoist']-a1;x=bytearray(rb('B5',b,a1,a1+n));y=bytearray(rb('B6',b,a2,a2+n));
  for w,u in ((x,s),(y,t)):
   needle=bytes((0xbd,u['BaseOffsets']&255,u['BaseOffsets']>>8));idx=w.index(needle);w[idx+1:idx+3]=b'\x00\x00'
  assert x==y
  assert rb('B5',b,s['DigOffset'],s['DigOffset']+10)==rb('B6',b,t['DigOffset'],t['DigOffset']+10)==bytes(range(0,50,5))
  d['font_ranges']={}
  for name in ('FontHigh','FontLow','FontRevHigh','FontRevLow'):
   a=t[name];assert rb('B5',b,a,a+50)==rb('B6',b,a,a+50);d['font_ranges'][name]=[hex(a),hex(a+49),int((a>>8)!=((a+49)>>8))]
  assert all(not d['font_ranges'][f][2] for f in ('FontLow','FontRevHigh'))
  d['relocation_normalized_color_helper_bytes']=n
  d['graph_table_sha']=sha(rb('B6',b,t['GraphPacked'],t['GraphPacked']+96));assert rb('B5',b,s['GraphPacked'],s['GraphPacked']+96)==rb('B6',b,t['GraphPacked'],t['GraphPacked']+96)
 res['banks'].append(d)
assert [x['changed'] for x in res['banks']]==[148,148,0,0]
assert (p/'B5/production/graphs.json').read_bytes()==(p/'B6/production/graphs.json').read_bytes()
(R/'source-audit.json').write_text(json.dumps(res,indent=2));print(json.dumps(res,indent=2))
