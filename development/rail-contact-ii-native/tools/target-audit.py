from pathlib import Path
import numpy as np, json, collections as C
from PIL import Image,ImageDraw,ImageFont
tr=Path('native/targets-A-REF-1-271-2-0')
w=json.loads(Path('native/targets/witness.json').read_text())
cases={}
for k,l in w.items():
 if k.count(':')!=2:continue
 seat,di,rail=k.split(':');seat=int(seat)-1;rail=int(rail)
 color=(0xc0612f,0x379576)[seat]; res=[]
 for tape,n,p0,p1,g in l:
  p=tr/f'img{n:06d}-a.bgra'
  if tape!='1-271-2-0' or not p.exists():continue
  img=np.fromfile(p,'<u4').reshape(228,160)
  _,y,d=(p0,p1)[seat]
  x0=max(0,rail-8);x1=min(160,rail+13)
  y0=max(43,2*y+12);y1=min(180,2*y+25)
  yy,xx=np.where(img[y0:y1,x0:x1]==color)
  if len(xx)<26 or np.ptp(xx)!=7 or np.ptp(yy)!=7:continue
  pix=img[y0+yy.min():y0+yy.max()+1,x0+xx.min():x0+xx.max()+1]==color
  actual_x=x0+xx.min()
  assert actual_x+2==rail,(k,n,actual_x,rail)
  res.append(dict(frame=n,center_error=0,ink_centroid_clock=float(x0+xx.mean()-rail-1.5),over_axis=float(np.mean((x0+xx>=rail)&(x0+xx<rail+4))),count=int(len(xx))))
 cases[k]=res
assert len(cases)==16
def capture(n,x0,x1,y0,y1):
 img=np.fromfile(tr/f'img{n:06d}-a.bgra','u1').reshape(228,160,4)[y0:y1,x0:x1,:3][:,:,::-1]
 return Image.fromarray(img).resize(((x1-x0)*5,(y1-y0)*5),0)
sheet=Image.new('RGB',(792,675),'#151c25');d=ImageDraw.Draw(sheet)
H=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
T=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
d.text((12,10),'RAIL CONTACT II A  ·  Lok åt norr och söder',font=H,fill='white')
for j,(k,l) in enumerate(sorted(cases.items(),key=lambda z:(z[0][0:3],int(z[0].split(':')[2])))):
 v=l[0] if l else None; x=10+j%4*195; y=40+j//4*155
 d.text((x+4,y),k+(f'  ·  ruta {v["frame"]}' if v else '  ·  ej matchad'),font=T,fill='white')
 if v:
  seat,di,lane=k.split(':');lane=int(lane);s=int(seat)-1;n=v['frame']
  p=next(p for p in w[k] if p[1]==n);y0=p[2+s][1]*2+14
  sheet.paste(capture(n,lane-10,lane+14,y0-7,y0+15),(x+31,y+20))
sheet.save('delivery/WRONG_TRACK_RAIL_CONTACT_II_LOK_N_S.png')
fx=Path('native/fixture-A-REF-1-271-2-0/fixture.csv')
runs=C.Counter();prev=None
for l in fx.read_text().splitlines():
 n,x,y,d,u,v,e,p,q,flag=map(int,l.split(','))
 exact=(x,y,d)==(u,v,e)
 if exact:
  assert (p==0) != (q==0)
  active=1 if p else 2
  if prev and prev[0]==n-1:assert prev[1]!=active
  prev=n,active
  runs[f'exact_player{active}']+=1
 else:
  assert p>0 and q>0
  runs['partial_both' if x!=u else 'opposite_both']+=1
  prev=None
out={'locomotive_witnesses':cases,'total_verified':sum(map(len,cases.values())),'fixture':runs}
print(json.dumps(out,indent=2))
