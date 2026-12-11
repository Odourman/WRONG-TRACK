from pathlib import Path
import subprocess,shutil,json,hashlib
base=Path('GAME_NTSC_F6.bin')
assert hashlib.sha256(base.read_bytes()).hexdigest()=='f5cc4a576f39e8fe5740b285bb0a4bb53b87b13def1e4d49f2a9484e8b3a3f68'
for mode in ['duo','solo']:
 for fire in [False,True]:
  d=Path(mode+('_fire' if fire else '_control'));d.mkdir(exist_ok=True)
  shutil.copy(base,d/'game.bin')
  script='';times=[]
  def add(t,*actions):
   global script
   if t:script+=f'frame #{t}\n'
   script+=f'saveState {len(times)}\n';times.append(t+sum(times[-1:]))
   for a in actions:script+=a+'\n'
  if mode=='duo':
   script+='joy1Fire 0\n'
   add(2,'joy1Fire 1','joy0Right 0','joy1Up 0')
   add(59,'joy0Right 1','joy0Down 0','joy1Up 1','joy1Right 0')
   add(35,'joy0Down 1','joy0Left 0')
   add(33,'joy0Left 1','joy0Up 0')
   add(63,'joy0Up 1','joy1Right 1')
   add(29)
  else:
   add(2);add(2157);add(1);add(40)
  button='joy'+str(int(mode=='duo'))+'Fire '
  if fire:script+=button+'0\n'
  add(1);add(2)
  if fire:script+=button+'1\n'
  add(35)
  (d/'game.script').write_text(script+'exitRom\n')
  for p in d.glob('stella/state/game.st*'):p.unlink()
  subprocess.run(['bash','../run.sh'],cwd=d,check=True)
  rows=[]
  for j,t in enumerate(times):
   b=(d/f'stella/state/game.st{j}').read_bytes()
   assert b[190:195]==b'\xa5'*5
   r=b[144:174];rows.append([t,*[r[i-193] for i in [193,197,201,202,203,204,207,221,222]]])
  print(d,rows,flush=True)
  (d/'data.json').write_text(json.dumps(rows))
for name,script in [('left_after_duo',Path('duo_fire/game.script').read_text().replace('joy1Fire 0\nframe #1\n','joy0Fire 0\nframe #1\n').replace('joy1Fire 1\nframe #35','joy0Fire 1\nframe #35')),('neutral_duo','joy1Fire 0\nframe #2\njoy1Fire 1\nframe #5098\nsaveState 0\nframe #1\nsaveState 1\nframe #10\nsaveState 2\nexitRom\n')]:
 d=Path(name);d.mkdir(exist_ok=True);shutil.copy(base,d/'game.bin');(d/'game.script').write_text(script)
 subprocess.run(['bash','../run.sh'],cwd=d,check=True)
 for p in sorted(d.glob('stella/state/game.st*')):
  b=p.read_bytes();assert b[190:195]==b'\xa5'*5
  print(p,b[144:174].hex(' '))
