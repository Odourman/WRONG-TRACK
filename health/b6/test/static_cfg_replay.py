"""Context-sensitive reachable-instruction CFG for frozen G2 and successors.
Branches are conservative except bank-screen invariant and immediately constant LDA/branch.
No illegal indirect jump, IRQ or software stack pushes in source. Bank dispatch root
is after F6 read hotspot; reset root in every bank. No claim of global exact WCET.
"""
from pathlib import Path
from collections import defaultdict,deque,Counter
import re,json,csv,sys
R=Path('/mnt/data');D=Path('/mnt/data/health_work/results/static');base=Path(sys.argv[1]) if len(sys.argv)>1 else R/'research/G2';name=base.name
op=set('adc and asl bcc bcs beq bit bmi bne bpl brk bvc bvs clc cld cli clv cmp cpx cpy dec dex dey eor inc inx iny jmp jsr lda ldx ldy lsr nop ora pha php pla plp rol ror rti rts sbc sec sed sei sta stx sty tax tay tsx txa txs tya'.split()); br=set('bcc bcs beq bmi bne bpl bvc bvs'.split())
def load(p):
 inst={};sym={k:int(v,16) for k,v in re.findall(r'^(\S+)\s+([0-9a-f]{4})\s',(p.with_suffix('.sym')).read_text(),re.M)}
 for l in p.read_text().splitlines():
  m=re.match(r'^\s*\d+\s+([0-9a-f]{4})\s+(.*)',l)
  if not m:continue
  tokens=m[2].split();bs=[]
  while tokens and re.fullmatch('[0-9a-f]{2}\\*?',tokens[0]):bs.append(int(tokens.pop(0).strip('*'),16))
  if tokens and tokens[0].lower() in op and bs:
   addr=int(m[1],16);assert addr not in inst
   inst[addr]=(tokens[0].lower(),''.join(tokens[1:]),bytes(bs))
 return inst,sym
banks=[load(base/'production/romdev_v/build'/f'bank{i}.lst') for i in range(4)]
roots=[(b,0xf000,()) for b in range(4)]+[(b,0xf048,()) for b in range(4)];q=deque(roots);seen=set(roots);edges={};prev={x:None for x in roots};maxdepth=0;deepest=[];invalid=[];crossings=[]
while q:
 node=q.popleft();b,p,stack=node;ins,sym=banks[b]
 if p not in ins:invalid.append(node);continue
 o,arg,bs=ins[p];n=p+len(bs);nxt=[]
 if len(stack)>maxdepth:maxdepth=len(stack);deepest=[node]
 elif len(stack)==maxdepth:deepest.append(node)
 if p==0xf045 and o=='lda' and arg.upper()=='$FFF6,X':
  assert not stack;nxt=[(i,n,()) for i in range(4)]
 elif o=='jsr':nxt=[(b,int.from_bytes(bs[1:],'little'),stack+(n,))]
 elif o=='rts':
  if stack:nxt=[(b,stack[-1],stack[:-1])]
  else:invalid.append(node)
 elif o=='jmp':nxt=[(b,int.from_bytes(bs[1:],'little'),stack)]
 elif o in br:
  off=int.from_bytes(bs[1:],'little',signed=True);target=n+off
  if n>>8!=target>>8:crossings.append((b,p,target))
  # stable pre-render/update entry screen bank invariant (reset path stops at mapper)
  if arg in ('ActiveScene','ActiveUpdate','RenderActive') and o=='beq':nxt=[(b,target if b<2 else n,stack)]
  elif arg=='NoFlash' and o=='beq':nxt=[(b,target,stack)] # LDA #0 directly preceding
  else:nxt=[(b,target,stack),(b,n,stack)]
 elif o in ('brk','rti','pha','pla','php','plp'):invalid.append(node)
 else:nxt=[(b,n,stack)]
 edges[node]=nxt
 for s in nxt:
  if s not in seen:seen.add(s);prev[s]=node;q.append(s)
assert not invalid,invalid[:10]
# maximal nested JSR call signatures, with exact return-address stacks.
maxdepth=max(len(n[2]) for n in seen);stackpaths=[]
for b in range(4):
 paths=sorted({n[2] for n in seen if n[0]==b and len(n[2])==maxdepth})
 for stack in paths:
  calls=[]
  for ret in stack:
   p=ret-3;calls.append({'callsite':hex(p),'target':banks[b][0][p][1]})
  stackpaths.append({'bank':b,'calls':calls})
# conservatively collect ROM data address ranges; zero page references separately. Any indexed absolute read can touch up to +255.
# Indirect ROM reads in this source use known ColorPtr/G0Ptr/G1Ptr/M0Ptr/M1Ptr; include entire corresponding pages.
res=[];dead_ranges=[]; ram_access=[]
for b,(ins,sym) in enumerate(banks):
 reached={n[1] for n in seen if n[0]==b}; rb=set();allcode=set(); dataread=set()
 for p,(o,arg,bs) in ins.items():
  allcode.update(range(p,p+len(bs)))
  if p not in reached:continue
  rb.update(range(p,p+len(bs)))
  if o in ('lda','ldx','ldy','adc','sbc','cmp','cpx','cpy','and','ora','eor','bit','inc','dec','asl','lsr','rol','ror','sta','stx','sty') and len(bs)>1 and not arg.startswith('#'):
   if len(bs)==3 and bs[1]|bs[2]<<8>=0xf000:
    addr=bs[1]|bs[2]<<8;dataread.update(range(addr,min(0x10000,addr+(256 if ',' in arg else 1))))
   elif '(' in arg and o not in ('sta','stx','sty'):
    pages={'ColorPtr':['RailColor','RailColorArmed','RailColorWarning','RailColorWarningArmed','RailColorClosed','RailColorClosedArmed'],'G0Ptr':['Shape0','Shape0V','ExplosionA'],'G1Ptr':['Shape1'],'M0Ptr':['ShapeM'],'M1Ptr':['ShapeM'],'$80':['BaseColor','BaseColorArmed'],'HudTmp':['FontLow','FontRevHigh']}
    ptr=arg.split('(')[1].split(')')[0];assert ptr in pages,(b,p,arg)
    for key in pages[ptr]:
     if key in sym:
      a=sym[key]&0xff00;dataread.update(range(a,a+256))
   elif len(bs)==2 and 0x80<=bs[1]<=0xff:ram_access.append((b,hex(p),o,arg,hex(bs[1])))
 # A code byte that might be read as ROM data is not reclaimed. Reserve F6 hotspots/vectors.
 dead=allcode-rb-dataread-set(range(0xfff5,0x10000));ranges=[]
 for a in sorted(dead):
  if not ranges or a!=ranges[-1][1]+1:ranges.append([a,a])
  else:ranges[-1][1]=a
 for a,z in ranges:dead_ranges.append((b,hex(a),hex(z),z-a+1))
 res.append({'bank':b,'instruction_count':len(ins),'reachable_instruction_count':len(reached),'instruction_bytes':len(allcode),'unreachable_instruction_bytes':len(allcode-rb),'unreachable_not_rom_read_bytes':len(dead),'contiguous_ranges':len(ranges),'largest':max([z-a+1 for a,z in ranges] or [0])})
# raw direct stack-safe source inventory.
output={'base':name,'context_nodes':len(seen),'edges':sum(map(len,edges.values())),'max_nested_jsr':maxdepth,'static_min_sp':0xff-maxdepth*2,'max_stackpaths':stackpaths,'banks':res,'page_crossing_branches_reachable':sorted(set((b,hex(p),hex(t)) for b,p,t in crossings)),'limitations':'Conservative branches, no exact loop counts, known stable screen bank assumptions, indirect ROM pages overapproximated, no async interrupts. Does not prove arbitrary corrupted RAM or global exact WCET.'}
(D/(name+'_cfg.json')).write_text(json.dumps(output,indent=2));(D/(name+'_dead_ranges.csv')).write_text('bank,start,end,bytes\n'+'\n'.join(','.join(map(str,row)) for row in dead_ranges)+'\n')
(D/(name+'_ram_access.csv')).write_text('bank,pc,opcode,operand,base_address\n'+'\n'.join(','.join(map(str,row)) for row in ram_access)+'\n');print(json.dumps(output,indent=2))
