import gzip,sys,numpy as np,subprocess,json
from pathlib import Path
src,mp4=sys.argv[1:3]
raw=gzip.open(src,'rb')
p=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i',mp4,'-vf','format=rgb24,scale=160:228:flags=neighbor','-f','rawvideo','-'],stdout=subprocess.PIPE)
count=0;worst=0;changed=0
while q:=p.stdout.read(228*160*3):
 v=raw.read(228*160*4)
 assert len(v)==228*160*4 and len(q)==228*160*3
 a=np.frombuffer(v,dtype='u1').reshape(-1,4)[:,:3][:,::-1].astype('i2')
 b=np.frombuffer(q,dtype='u1').reshape(-1,3)
 # RGB differences after video encoding. Allow normal limited-range 4:2:0
 # conversion, but detect unexpected gross color shifts/displaced frames.
 e=np.max(abs(a-b),axis=1)
 severe=(e>45).sum()
 count+=1
 changed+=int(severe)
 worst=max(worst,int(severe))
assert p.wait()==0 and raw.read(1)==b'' and count==10920
assert worst<50,(worst,changed)
print(json.dumps(dict(decoded_and_matched_frames=count,worst_pixels_over_45_channel_error=worst,total_pixels_over_45_channel_error=changed)))
