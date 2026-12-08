"""Conservative context-sensitive definite assignment on original frozen listing CFG.
Initial and every frame/map entry discard all scratch facts. Direct accesses and
pointer reads tracked; indexed alias ranges separately audited in report.
"""
from pathlib import Path
from collections import defaultdict,deque
import re,json,sys
base=Path(sys.argv[1]);out=Path(sys.argv[2])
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
banks=[load(base/f'bank{i}.lst') for i in range(4)]
roots=[(b,p,()) for b in range(4) for p in (0xf000,0xf048)];q=deque(roots);seen=set(roots);edges={}
while q:
 node=q.popleft();b,p,stack=node;ins,sym=banks[b];o,arg,bs=ins[p];n=p+len(bs)
 if p==0xf045 and o=='lda' and arg.upper()=='$FFF6,X':assert not stack; nxt=[(i,n,()) for i in range(4)]
 elif o=='jsr':nxt=[(b,int.from_bytes(bs[1:],'little'),stack+(n,))]
 elif o=='rts':nxt=[(b,stack[-1],stack[:-1])]
 elif o=='jmp':nxt=[(b,int.from_bytes(bs[1:],'little'),stack)]
 elif o in br:
  target=n+int.from_bytes(bs[1:],'little',signed=True)
  if arg in ('ActiveScene','ActiveUpdate','RenderActive') and o=='beq':nxt=[(b,target if b<2 else n,stack)]
  elif arg=='NoFlash' and o=='beq':nxt=[(b,target,stack)]
  else:nxt=[(b,target,stack),(b,n,stack)]
 else:nxt=[(b,n,stack)]
 edges[node]=nxt
 for s in nxt:
  if s not in seen:seen.add(s);q.append(s)
tracked={0x8e,0x8f,0xb9,0xba,0xbb,0xbc};reads={};writes={};inventory=set();indexed=set()
memops=set('lda ldx ldy adc sbc cmp cpx cpy and ora eor bit inc dec asl lsr rol ror sta stx sty'.split());store={'sta','stx','sty'};rmw={'inc','dec','asl','lsr','rol','ror'}
for node in seen:
 b,p,_=node;o,arg,bs=banks[b][0][p];rr=set();ww=set()
 if o in memops and len(bs)>1 and not arg.startswith('#'):
  addr=int.from_bytes(bs[1:],'little')
  if '(' in arg:
   rr={addr,(addr+1)&255}&tracked
  elif ',' not in arg and addr in tracked:
   if o not in store:rr={addr}
   if o in store|rmw:ww={addr}
  elif ',' in arg and addr<256:
   indexed.add((b,hex(p),o,arg,hex(addr)))
 if rr or ww:inventory.add((b,hex(p),o,arg,','.join(map(hex,sorted(rr))),','.join(map(hex,sorted(ww)))))
 reads[node]=rr;writes[node]=ww
facts={n:set(tracked) for n in seen};queue=deque(roots);pending=set(roots)
for n in roots:facts[n]=set()
# use worklist all nodes (facts only decrease), reset at every Frame entry
for n in seen:
 if n[1] in (0xf024,0xf048):facts[n]=set();queue.append(n);pending.add(n)
while queue:
 node=queue.popleft();pending.discard(node);after=facts[node]|writes[node]
 for nxt in edges[node]:
  v=set() if nxt[1] in (0xf024,0xf048) else facts[nxt]&after
  if facts[nxt]!=v:
   facts[nxt]=v
   if nxt not in pending:queue.append(nxt);pending.add(nxt)
# first-edge roots with empty facts may have no effect on a reset node; all roots processed.
viol=[(n,sorted(reads[n]-facts[n])) for n in seen if reads[n]-facts[n]]
report={'context_nodes':len(seen),'edges':sum(map(len,edges.values())),'tracked':list(map(hex,sorted(tracked))),'read_contexts':sum(bool(x) for x in reads.values()),'write_contexts':sum(bool(x) for x in writes.values()),'unique_access_sites':len(inventory),'violations':viol,'inventory':sorted(inventory),'indexed_sites':sorted(indexed),'limits':'Control-flow conservative except stable screen bank and constant branch. Assumes documented legal BCD, valid indexed ranges and no external RAM corruption. Does not prove arbitrary pointer aliasing. Indexed range review separate.'}
out.write_text(json.dumps(report,indent=2));print({k:v for k,v in report.items() if k not in ('inventory','indexed_sites')});assert not viol
