from pathlib import Path
import hashlib,json,numpy as np,collections
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).parent; out=Path('/mnt/data/rail_delivery'); imgs=out/'native_images';imgs.mkdir(exist_ok=True)
W,H=160,228; gold=np.array([62,155,205],dtype=np.uint8); black=np.zeros(3,dtype=np.uint8); names=['baseline','single','phase']; labels=['DOTTED COMBINED','SINGLE ROW','SINGLE ROW PHASE'];font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20);small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
def render(p1,p2):
 half=np.repeat([0]*4+[(p1>>i)&1 for i in range(7,-1,-1)]+[(p2>>i)&1 for i in range(8)],4);return np.r_[half,half[::-1]].astype(bool)
def bits(n,closed):
 b=(R/n/'game.bin').read_bytes(); a=np.zeros((H,W),bool)
 for y in range(28,164,2):a[y+14]=render(b[(0x700 if closed else 0x500)+y],b[0x600+y])
 return a
def load(p):return np.memmap(p,mode='r',dtype=np.uint8,shape=(p.stat().st_size//(W*H*4),H,W,4))
fixture={n:load(R/'fixtures'/n/'frames.raw') for n in names}; actual={n:load(R/n/'frames.raw') for n in names}
report={};base=fixture['baseline'];matched={}
for n in names[1:]:
 old,new=bits('baseline',False),bits(n,False);add=new&~old;remove=old&~new;assert np.array_equal(remove,bits('baseline',True)&~bits(n,True));assert np.array_equal(add,bits(n,True)&~bits('baseline',True))
 passed=[];bad=[];pixelcounts=[];full_exact=[]
 for i in range(1,len(base)):
  x=base[i,:,:,:3];y=fixture[n][i,:,:,:3];diff=np.any(x!=y,axis=2); valid=(remove&np.all(x==gold,axis=2)&np.all(y==black,axis=2))|(add&np.all(x==black,axis=2)&np.all(y==gold,axis=2));unexp=diff&~valid
  if not unexp.any():passed.append(i);pixelcounts.append(int(diff.sum()))
  else:bad.append([i,int(unexp.sum())])
  pred=x.copy();pred[remove&np.all(x==gold,axis=2)]=black;pred[add&np.all(x==black,axis=2)]=gold
  if np.array_equal(pred,y):full_exact.append(i)
 report[n]={'fixture_frames_examined':len(base)-1,'all_diffs_allowed_count':len(passed),'full_predicted_transform_exact_count':len(full_exact),'unexpected_frames':bad,'changed_pixel_range':[min(pixelcounts),max(pixelcounts)],'allowed_remove':int(remove.sum()),'allowed_add':int(add.sum())};matched[n]=set(passed)
common=sorted(matched['single']&matched['phase']); print(report); print('common',len(common));
# gates are visible at the two extra PF cells x32..39 on scanlines 108 and 110
closed=[i for i in common if all(np.all(base[i,y,32:40,:3]==gold) for y in [108,110])];opened=[i for i in common if all(np.all(base[i,y,32:40,:3]==black) for y in [108,110])]; print('gates open closed',len(opened),len(closed));
# prefer nontrivial matched board with both engines visible and free wagons; raw source images unmodified except lossless RGB conversion.
open_i=min(opened,key=lambda i:abs(i-100));closed_i=min(closed,key=lambda i:abs(i-50));report['selected_fixture_frames']={'open':open_i,'closed':closed_i,'common_valid_frames':len(common),'gate_open_unoccluded_frames':len(opened),'gate_closed_unoccluded_frames':len(closed)}
def im(a,i):return Image.fromarray(a[i][:,:,[2,1,0]])
def sheet(arr,i,filename,subtitle):
 scale=3;gap=18;head=64;wid=W*scale; canvas=Image.new('RGB',(3*wid+4*gap, H*scale+head+gap),'#171b20');d=ImageDraw.Draw(canvas);d.text((gap,8),subtitle,font=small,fill='white')
 for j,n in enumerate(names):
  x=gap+j*(wid+gap);d.text((x,33),labels[j],font=font,fill='white');v=im(arr[n],i);v.save(imgs/(filename+'_'+n+'_1x.png'));v.resize((W*4,H*4),Image.Resampling.NEAREST).save(imgs/(filename+'_'+n+'_4x.png'));canvas.paste(v.resize((wid,H*scale),Image.Resampling.NEAREST),(x,head))
 canvas.save(out/(filename+'.png'))
sheet(fixture,open_i,'rail_board_open','MATCHED NATIVE STELLA FIXTURE | identical ready bypass only | gate open | frame '+str(open_i));sheet(fixture,closed_i,'rail_board_closed','MATCHED NATIVE STELLA FIXTURE | identical ready bypass only | gate closed | frame '+str(closed_i));sheet(actual,300,'rail_board_gameplay','UNMODIFIED PLAYABLE ROMS | gameplay frame 300 | separate playthroughs, not matched states')
# crops of actual matched fixture textures; labels outside image; no composited playfield.
regions=[('Horizontal track (top)',(26,38,134,52),open_i),('Vertical sleepers (left)',(12,55,28,85),open_i),('Right-angle corner (upper left)',(12,38,50,68),open_i),('Junction / inner turnout',(28,86,62,107),open_i),('Gate OPEN',(26,101,49,116),open_i),('Gate CLOSED',(26,101,49,116),closed_i),('Central station',(62,98,98,122),open_i)]
# one sheet per region, plus combined smaller detail matrix
for idx,(label,rect,i) in enumerate(regions):
 x0,y0,x1,y1=rect;cropw=x1-x0;croph=y1-y0;scale=6;gap=16;cw=max(225,cropw*scale);ch=croph*scale; canvas=Image.new('RGB',(3*cw+gap*4,ch+86),'#171b20');d=ImageDraw.Draw(canvas);d.text((gap,8),f'{label} | fixture frame {i} | 6x nearest-neighbor',font=font,fill='white')
 for j,n in enumerate(names):
  x=gap+j*(cw+gap);d.text((x,40),labels[j],font=small,fill='white');v=im(fixture[n],i).crop(rect);v.save(imgs/(f'crop{idx}_{n}_1x.png'));canvas.paste(v.resize((cropw*scale,croph*scale),Image.Resampling.NEAREST),(x,66))
 canvas.save(out/f'rail_detail_{idx+1}.png')
report['regions']=[{'label':a,'rect':b,'frame':i} for a,b,i in regions]; (R/'fixture_visual_results.json').write_text(json.dumps(report,indent=2));
