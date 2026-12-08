"""Enumerate all branch paths between WSYNC instructions using actual DASM listings.
Exact indexed bounds are derived from valid graph coordinates and y/x loop domains.
No claim that conservative branch paths are all dynamically feasible.
"""
from pathlib import Path
import re,json,csv,sys,itertools
R=Path('/mnt/data');D=Path('/mnt/data/health_work/results/static')
ops=set('adc and asl bcc bcs beq bit bmi bne bpl brk bvc bvs clc cld cli clv cmp cpx cpy dec dex dey eor inc inx iny jmp jsr lda ldx ldy lsr nop ora pha php pla plp rol ror rti rts sbc sec sed sei sta stx sty tax tay tsx txa txs tya'.split()); br=set('bcc bcs beq bmi bne bpl bvc bvs'.split())
def load(p):
 inst={};sym={k:int(v,16) for k,v in re.findall(r'^(\S+)\s+([0-9a-f]{4})\s',(p.with_suffix('.sym')).read_text(),re.M)}
 for l in p.read_text().splitlines():
  m=re.match(r'^\s*\d+\s+([0-9a-f]{4})\s+(.*)',l)
  if not m:continue
  tokens=m[2].split();bs=[]
  while tokens and re.fullmatch('[0-9a-f]{2}\\*?',tokens[0]):bs.append(int(tokens.pop(0).strip('*'),16))
  if tokens and tokens[0].lower() in ops and bs:inst[int(m[1],16)]=(tokens[0].lower(),''.join(tokens[1:]),bytes(bs))
 return inst,sym
# Beam windows conservative in completed-CPU-cycle coordinates. At 3 clocks per CPU cycle,
# left PF0/PF1/PF2 serialize starting color clock 68/84/116; right at 148/164/196.
# Write completion before first clock, after previous half's last bit. Exact off-by-one
# physical latch implementation checked against emulator pixels, not claimed proven here.
windows=[(0,22),(0,27),(0,38),(28,49),(39,54),(50,65)]
def cost(o,arg,bs,sym):
 n=len(bs)
 if o in ('nop','tax','tay','txa','tya','inx','iny','dex','dey','clc','sec','asl','lsr') and n==1:return 2
 if o=='jmp':return 3
 if o in ('lda','ldx','ldy','ora','and','cmp','cpx','cpy','bit'):
  if arg.startswith('#'):return 2
  if '(' in arg:
   assert arg.endswith(',y'),arg
   ptr=arg.split('(')[1].split(')')[0]
   if ptr=='ColorPtr':
    for key in ['RailColor','RailColorArmed','RailColorWarning','RailColorWarningArmed','RailColorClosed','RailColorClosedArmed']:
     if key in sym:assert (sym[key]&255)+47<256,(key,sym[key])
   elif ptr=='$80':
    assert (sym['BaseColorArmed']&255)+47<256
   elif ptr not in ('G0Ptr','G1Ptr','M0Ptr','M1Ptr'):raise ValueError(ptr)
   return 5
  if n==2:return 4 if ',' in arg else 3
  if n==3:
   if ',' in arg:
    addr=int.from_bytes(bs[1:],'little');upper=47 if arg.endswith(',y') else 4
    assert (addr&255)+upper<256,(arg,addr,upper)
   return 4
 if o in ('sta','stx','sty'):
  if n==2:return 4 if ',' in arg else 3
  if n==3:return 5 if ',' in arg else 4
 raise ValueError((o,arg,bs.hex()))
rows=[];details={}
for v,root in [('B5',D.parents[1]/'B5'),('H1',D.parents[1]/'H1')]:
 for bank in [0,1,2,3]:
  ins,sym=load(root/'production/romdev_v/build'/f'bank{bank}.lst')
  scope=(sym['ResultStart'],sym['PrepareResult']) if bank==2 else (sym['SRow'],sym['VisibleEnd'])
  starts=[p for p,(op,arg,bs) in ins.items() if scope[0]<=p<scope[1] and op=='sta' and arg=='WSYNC'];
  for start in starts:
   pathq=[(start+len(ins[start][2]),0,[],[])];serial=0
   while pathq:
    p,cy,writes,path=pathq.pop();assert len(path)<100 and p in ins,(v,bank,hex(p),len(path));op,arg,bs=ins[p];n=p+len(bs)
    if op in br:
     target=n+int.from_bytes(bs[1:],'little',signed=True);pathq.append((n,cy+2,writes,path+[(hex(p),op,arg,cy+2,'not taken')]))
     tc=cy+3+(n>>8!=target>>8);pathq.append((target,tc,writes,path+[(hex(p),op,arg,tc,'taken')]));continue
    c=cost(op,arg,bs,sym);cy+=c;path=path+[(hex(p),op,arg,cy,'')]
    if op in ('sta','stx','sty') and arg in ('PF0','PF1','PF2','COLUPF','GRP0','GRP1','ENAM0','ENAM1','WSYNC'):
     writes=writes+[(arg,cy)]
    if op=='sta' and arg=='WSYNC':
     pf=[(r,t) for r,t in writes if r.startswith('PF')];violations=[]
     if len(pf)==6 and [r for r,t in pf]==['PF0','PF1','PF2']*2:
      violations=[(r,t,windows[i]) for i,(r,t) in enumerate(pf) if not windows[i][0]<=t<=windows[i][1]]
     key=f'{v}/{bank}/{start:04x}/{serial}';serial+=1
     rows.append({'variant':v,'bank':bank,'from_wsync':hex(start),'to_wsync':hex(p),'cycles_including_wsync':cy,'slack':76-cy,'pf_writes':str(pf),'color_writes':str([(r,t) for r,t in writes if r=='COLUPF']),'conservative_pf_window_violations':str(violations)});details[key]={'path':path,'writes':writes,'cycles':cy,'violations':violations};continue
    if op=='jmp':n=int.from_bytes(bs[1:],'little')
    pathq.append((n,cy,writes,path))
with (D/'kernel_schedule.csv').open('w') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
(D/'kernel_schedule.json').write_text(json.dumps(details,indent=2));
for v in ['B5','H1']:
 a=[x for x in rows if x['variant']==v and x['bank']==0];print(v,'paths',len(a),'max',max(x['cycles_including_wsync'] for x in a),'first four',[(x['from_wsync'],x['cycles_including_wsync'],x['color_writes'],x['conservative_pf_window_violations']) for x in a[:5]])
