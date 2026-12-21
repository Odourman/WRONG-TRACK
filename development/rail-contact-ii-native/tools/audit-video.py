"""Frame audit uses each exact video callback and the previous logic/RAM epoch.
Unresolvable pixels/identities counted separately; not treated as a pass."""
from pathlib import Path
import collections as C,csv,gzip,json,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=Path(sys.argv[1])
rom=Path(sys.argv[2]).read_bytes()[4096:8192]
nx,ny=rom[0xa00:0xb00],rom[0xb00:0xc00]
dx,dy=rom[0x9db:0x9ec],rom[0x9ec:0x9fd]
freeS,freeY=rom[0x9bb:0x9cb],rom[0x9cb:0x9db]
ink=[0xc0612f,0x379576]; blue=0x244ca7; ochre=0xcdaf4a
art={1:np.unpackbits(np.array([127,177,127,176,112,188,120,96],dtype='u1')).reshape(8,8).astype(bool),3:np.unpackbits(np.array([6,30,61,14,13,254,189,254],dtype='u1')).reshape(8,8).astype(bool)}
lanes=[16,40,116,140]; horizontal={50,98,130,178}
stat=C.Counter(); modes=C.Counter(); vertical=C.Counter(); miss=C.Counter(); movers=C.Counter(); clips={}; last_right=None; pair=0; streak=0; lr=None
def put(a,key,n,box):
 if key not in clips:
  x0,y0,x1,y1=box
  clips[key]=(n,Image.fromarray(a[y0:y1,x0:x1].copy().view('u1').reshape(y1-y0,x1-x0,4)[:,:,:3][:,:,::-1]))
def match_pose(a,x,y,color):
 # Train's effective TIA positioning is at most 4 clocks from raw HeadX.
 L=max(0,x-6); T=max(43,y-2); hi=min(160,x+14)
 yy,xx=np.where(a[T:y+11,L:hi]==color)
 if not len(xx):return None
 if int(np.ptp(xx))!=7 or int(np.ptp(yy))!=7:return ()
 return int(xx.min()+L),int(yy.min()+T)

def vessels(r):
 # Return rendered wagon slots plus simulation identity. The free slots use
 # explicit ID and three absent bits. For coupled cars, source/destination
 # come from Hist0/Hist1, not from the temporary render slot number.
 for j in range(9):
  s,y=r[89+j],r[98+j]
  if s>=16 or not 27<=y<=165:continue
  start=(16+8*s if s<8 else 84+8*(s-8));f=(start,)
  if j<6:
   p=57+(j//3)*5+j%3
   dst,src=r[p:p+2]; d=dst-src
   if d not in (-16,-1,1,16) or r[69]>16:continue
   name=f't{j//3+1}c{j%3+1}:{src}>{dst}'
   if abs(d)==16:
    f=(nx[src]+(2 if nx[src]<80 else -2),start)
   else:
    # Known P/Q half-cell and Ball paths; deduplicate exact candidates.
    expected=nx[src]+(dx[r[69]] if d>0 else -dx[r[69]])
    f=(start,start+(4 if start<80 else -4),expected,expected+2)
  else:
   fi=[r[73]&15,r[73]>>4,r[74]&15][j-6]
   if r[74]&(16<<(j-6)) or s!=freeS[fi] or y!=freeY[fi]:continue
   d=0;name=f'free{j-5}:site{fi}'
  yield j,name,d,y+14,tuple(dict.fromkeys(f))

with gzip.open(R/'frames.csv.gz','rt') as lf,gzip.open(R/'video.bgra.gz','rb') as f,gzip.open(R/'image-audit.csv.gz','wt') as out:
 writer=csv.writer(out);writer.writerow(['source_frame','mp4_frame','logic_epoch','raster','mode','gate_phase','n_loco','s_loco','overlap','wagon_slots','unique_visible_ids','unmatched_or_occluded_ids','changed_pixels','outside_rail','input0','input1'])
 prev=None;prior_cargo={}
 for i,q in enumerate(csv.DictReader(lf)):
  data=f.read(160*228*4)
  assert len(data)==160*228*4
  a=np.frombuffer(data,'<u4').reshape(228,160)
  n=int(q['frame']);r=bytes.fromhex(q['ram']);e=prev or r
  stat['frames']+=1; stat['non262']+=int(q['raster'])!=262
  rail=(a[50]==blue).sum()>38 and (a[178]==blue).sum()>38
  prev=r
  seen=[]; ids=[]; unmatched=[]; cols=[]; v={'N':0,'S':0};ov=False
  gate=(e[75]>>5)&3
  modes[('board' if rail else 'other',gate)]+=1
  if rail:
   # All logical candidates, including fully overlapping seats.
   poses=[tuple(e[o:o+3]) for o in (81,84)]
   live=(e[75]&3)!=0 and (e[75]&12)!=0
   ov=live and poses[0]==poses[1] and poses[0][2]<4
   for seat,(x,y,d) in enumerate(poses):
    if d not in (1,3) or y>=96 or x>=155:continue
    where=match_pose(a,x,2*y+14,ink[seat])
    if not where:
     miss['loco_hidden' if where is None else 'loco_partial']+=1;continue
    l,t=where
    if not (0<=l<=152 and t<=180):continue
    piece=a[t:t+8,l:l+8]==ink[seat]
    dist=(piece!=art[d]).sum()
    if dist>5:
     miss['loco_template_mismatch']+=1;continue
    axis=min(lanes,key=lambda p:abs(p-(l+2)))
    delta=l+2-axis
    name='N' if d==3 else 'S'
    v[name]+=1; vertical[(seat+1,name,axis,delta)]+=1
    put(a,('north' if d==3 else 'south'),n,(max(0,l-12),t-8,min(160,l+28),t+17))
   if ov:
    x,y,d=poses[0]
    t=max(44,2*y+12)
    sub=a[t:min(182,t+13),max(0,x-6):min(160,x+13)]
    own=[int(np.count_nonzero(sub==c)) for c in ink]
    cls=('one' if own[0]>0 and own[1]==0 else 'two' if own[1]>0 and own[0]==0 else 'ambiguous')
    stat['same-direction overlap frames']+=1
    movers['overlap_'+cls]+=1
    if lr is not None and lr[0]==n-1 and lr[2]==poses[0] and cls!='ambiguous' and lr[1]!='ambiguous':
     movers['overlap_still_alternates' if lr[1]!=cls else 'overlap_still_repeat']+=1
    lr=(n,cls,poses[0])
   preds=list(vessels(e))
   hits={}
   for j,name,d,y,choices in preds:
    found=[]
    for x in choices:
     if 0<=x<=156 and np.all(a[y:y+8:2,x:x+4]==ochre):
      # A neighbouring ockra pixel rules out an isolated four-clock object.
      if x>=1 and np.any(a[y:y+8:2,x-1]==ochre):continue
      if x<=155 and np.any(a[y:y+8:2,x+4]==ochre):continue
      found.append(x)
    hits[j]=found
   for j,name,d,y,choices in preds:
    fnd=hits[j]
    stat['logical wagon slots']+=1
    candidates=[x for x in fnd if not any(k!=j and abs(y-w)<8 and x in hits[k] for k,_,_,w,_ in preds)]
    if len(candidates)==1:
     ids.append(name);u=candidates[0]; stat['unambiguous wagon observations']+=1
     movers['free' if j>=6 else 'attached_vertical' if abs(d)==16 else 'attached_horizontal']+=1
     if j<6:
      axis_type='vertical' if abs(d)==16 else 'horizontal'
      p0=57+(j//3)*5+j%3
      src,dst=e[p0+1],e[p0]
      previous=e[p0+2] if j%3<2 else None
      if previous is not None and abs(dst-src) in (1,16) and abs(src-previous) in (1,16) and abs(dst-src)!=abs(src-previous):
       movers['identified_curve']+=1
      if any(0<=h-y<8 for h in horizontal) and any(abs(x-u)<=5 for x in lanes):movers['identified_crossing']+=1
      if axis_type=='horizontal':
       slot=e[89+j];px=16+8*slot if slot<8 else 84+8*(slot-8)
       tag='fine-position' if u%4 else 'pq-grid-or-ball'
       movers['horizontal_'+tag]+=1
       token=(j,src,dst)
       if token in prior_cargo:
        last,mode,px0=prior_cargo[token]
        if last==n-1:
         if mode!=tag:movers['adjacent_fine_grid_handoff']+=1
         movers[f'adjacent_horizontal_step_{abs(u-px0)}']+=1
       prior_cargo[token]=(n,tag,u)
     if abs(d)==16:
      lane=min(lanes,key=lambda p:abs(p-u));movers[f'vertical_freight_dx_{u-lane}']+=1
     if j>=6 and u in lanes:movers['free_at_vertical_rail']+=1
    else:
     unmatched.append(name)
     miss['cargo_ambiguous' if fnd else 'cargo_occluded_or_outside_model']+=1
   stat['max wagons in source epoch']=max(stat['max wagons in source epoch'],len(preds))
   # Corner spacing in raster rows, not forced into a filled connection.
   for sy,k1,k2 in ((50,54,58),(178,172,168)):
    for x in (16,140):
     if (a[sy,x:x+4]!=blue).all() and (a[k1,x:x+4]==blue).all():
      movers[f'corner_{sy}_{x}_laterally_offset']+=1
   if (n==150 or n==397) and rail:put(a,'board',n,(0,43,160,184))
  writer.writerow([n,i,n-1 if i else 'first_unknown',q['raster'],'board' if rail else 'title/result/gate-covered',gate,v['N'],v['S'],str(int(ov)),';'.join(p[1] for p in (preds if rail else [])),';'.join(ids),';'.join(unmatched),q['changed'],q['xout'],q['input0'],q['input1']])
 assert f.read(1)==b''
out={'stat':stat,'vertical_locomotives':{':'.join(map(str,k)):v for k,v in vertical.items()},'unmatched':miss,'board_and_gate':{str(k):v for k,v in modes.items()},'witness':{k:v[0] for k,v in clips.items()},'wagon_and_overlap':movers}
(R/'image-audit.json').write_text(json.dumps(out,indent=2))
for k,(n,img) in clips.items():img.resize((img.width*4,img.height*4),Image.Resampling.NEAREST).save(R/f'{k}-{n}.png')
print(json.dumps(out,indent=2))
