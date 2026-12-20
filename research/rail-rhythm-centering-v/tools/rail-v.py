"""Generate mirrored sparse vertical rungs; the four horizontal rows are immutable."""
from pathlib import Path
import json,re,shutil,itertools
base=Path('baseline/build/bank0.bin').read_bytes()
geometry=Path('../wt-motion-iv/baseline/build/bank0.bin').read_bytes()
H={32,80,112,160}
for y in H:assert geometry[0x600+y]==0xaa
def schedule(p,q,target,attach):
 # Score accounts for all crossings; the endpoints are fixed live rails.
 # Lexicographic objective: rhythm first, major gap outliers second,
 # and (for equivalent rhythms) as few detached endpoint runs as possible.
 dp={(p,0):(0,0,(p,))}
 for y in range(p+2,q+1,2):
  for (prev,n),(cost,worst,route) in list(dp.items()):
   gap=y-prev
   if not 4<=gap<=10:continue
   goal=target
   if attach and (prev==p or y==q):goal=target-2
   score=(gap-goal)**2 + (gap>8)*25
   val=(cost+score,max(worst,abs(gap-target)),route+(y,))
   if (y,n+1) not in dp or val<dp[y,n+1]:dp[y,n+1]=val
 return min((v for (at,n),v in dp.items() if at==q))[2]
def body(seq):
 return ''.join('        .byte '+','.join(f'${n:02x}' for n in seq[i:i+16])+'\n' for i in range(0,len(seq),16))
for tag,targets,attach in [('A_JAMN_RYTM',(6,6),False),('B_LUFTIG_RYTM',(8,6),True)]:
 p=Path('variants')/tag;p.mkdir(exist_ok=True,parents=True);shutil.copytree('baseline/src',p/'src',dirs_exist_ok=True);shutil.copyfile('baseline/build.sh',p/'build.sh')
 opened=bytearray(base[0x51c:0x5a4]);closed=bytearray(base[0x71c:0x7a4]);
 layout={}
 for family,ys,full_mask,half_mask,anchors,target in [
   ('outer',range(28,164,2),0xc0,0x80,(28,32,80,112,160),targets[0]),
   ('inner',range(76,116,2),0x03,0x02,(76,80,112),targets[1]),
 ]:
  selected=set(anchors)
  runs=[]
  for a,b in itertools.pairwise(anchors):
   seq=schedule(a,b,target,attach)
   if tag=='A_JAMN_RYTM' and (a,b)==(80,112):seq=(80,86,92,100,106,112)
   selected.update(seq);runs.append({'ends':[a,b],'kept':list(seq),'steps':list(y-x for x,y in itertools.pairwise(seq))})
  changed=[]
  for y in ys:
   if y in H:continue
   assert geometry[0x500+y]&full_mask==geometry[0x700+y]&full_mask==full_mask
   # Only the vertical strip's two possible cells can change. Station PF2,
   # gate red patterns (odd rows), and any additional PF1 ornament stay set.
   r=half_mask if y in selected else 0
   u,i=opened[y-28],closed[y-28]
   opened[y-28]=(u&~full_mask)|r
   closed[y-28]=(i&~full_mask)|r
   assert opened[y-28]^closed[y-28]==u^i or not ((u^i)&full_mask)
   if (u,i)!=(opened[y-28],closed[y-28]):changed.append(y)
  layout[family]={'retained_scanlines':sorted(selected),'changed':changed,'spacing':runs,'full_mask':full_mask,'new_narrow_mask':half_mask}
 src=p/'src/bank0.asm';t=src.read_text()
 for org,end,s in [('f51c','GlyphHigh',opened),('f71c','RevHigh',closed)]:
  a,z=t.split('        org $'+org+'\n',1);_,tail=z.split(end+':\n',1);t=a+'        org $'+org+'\n'+body(s)+end+':\n'+tail
 src.write_text(t)
 data={'variant':tag,'protected_horizontal_rows':sorted(H),'layout':layout,'width_on_nonhorizontal_retained':4}
 (p/'layout.json').write_text(json.dumps(data,indent=2))
 print(tag,json.dumps(data,separators=(',',':')))
