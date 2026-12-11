import json,re,pathlib
P=pathlib.Path
def state(mode,n):
 b=P(f'{mode}/stella/state/game.st{n}').read_bytes()
 assert b[190:195]==b'\xa5'*5
 return b[144:174]
for m,j in [('solo',3),('duo',5)]:
 f=m+'_fire';c=m+'_control'
 assert state(c,j)==state(f,j)
 assert state(c,j+3)[11]&32 and state(f,j)[11]&32
 assert state(f,j)[28]==(249 if m=='solo' else 0)
 if m=='duo':assert all(x&128 for x in state(f,j)[8:10])
 a=state(f,j+1);b=state(f,j+3)
 assert a[:8]==bytes.fromhex('3534333655565754') and a[11]==(64 if m=='duo' else 0) and a[14]==0 and a[28:]==bytes([0,240])
 assert b[14]==2 and b[0]==55 and b[4]==83
 print(m,'matched control and restart passed')
assert state('left_after_duo',6)[11]==0
a,b=state('neutral_duo',0),state('neutral_duo',1)
assert a[11]&224==192 and b[11]&224==224 and (a[14],b[14])==(43,44) and a[28]==b[28]==18
print('2P left FIRE switches to solo. Neutral limit 299 -> 300, 2:1.')
for path in ['solo','duo_fire/duo','duo']:
 assert P(path+'.log').exists()
 s=P(path+'.log').read_text()
 rows=[[int(m[1])]+[int(x,16) for x in re.findall(r'\(RAM\) = 0x([\da-f]+)',m[2])] for m in re.finditer(r'total: (\d+)(.*?)(?=top:|\Z)',s,re.S)]
 end=next(i for i,r in enumerate(rows) if r[1]&32)
 assert all(len(r)==13 and r[0]==262 and r[-5:]==[165]*5 for r in rows[1:end+1])
 assert end=={'solo':2159,'duo_fire/duo':187,'duo':5100}[path]
 print(path,'262 and guard through',end,'end state',rows[end][:8], 'rejected input commands',s.count('unexpected event data'))
