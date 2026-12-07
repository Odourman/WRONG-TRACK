from pathlib import Path
import subprocess,os,re,json,csv,hashlib,collections
D=Path(__file__).parent; B=D/'build/production'; ROM=B/'romdev_v/build/WRONG_TRACK_ROMDEV_V_NTSC.bin';G=Path('/mnt/data/toolchain/kit/bin/gopher2600'); graphs=json.loads((B/'graphs.json').read_text());
def sym(b):return {k:int(v,16) for k,v in re.findall(r'^(\S+)\s+([0-9a-f]{4})\s',(B/f'romdev_v/build/bank{b}.sym').read_text(),re.M)}
def run(rom,cmd,name,timeout=25):
 p=D/(name+'.commands');p.write_text('\n'.join(cmd+['QUIT'])+'\n');env=dict(os.environ,HOME=str(D/'smoke/home'),SDL_VIDEODRIVER='dummy',SDL_AUDIODRIVER='dummy',LD_LIBRARY_PATH='/mnt/data/toolchain/kit/lib');r=subprocess.run([str(G),'HEADLESS',str(rom)],input=p.read_text(),text=True,capture_output=True,env=env,timeout=timeout);(D/(name+'.log')).write_text(r.stdout+r.stderr);assert r.returncode==0;return r.stdout

def cpu(txt):return [tuple(int(x,16) for x in t) for t in re.findall(r'PC=([0-9a-f]{4}) A=([0-9a-f]{2}) X=([0-9a-f]{2}) Y=([0-9a-f]{2}) SP=([0-9a-f]{2})',txt)]
def peek(txt,a):return [int(x,16) for x in re.findall(fr'0x{a:04x} \(RAM\) = 0x([0-9a-f]{{2}})',txt)]
def ram(txt):
 out=[];cur=[]
 for l in txt.splitlines():
  if re.match(r'^000000[0-7]0\s',l):
   cur.extend(bytes.fromhex(l.split('|')[0].split(maxsplit=1)[1]));
   if len(cur)==128:out.append(bytes(cur));cur=[]
 return out

def graph():
 rows=[]
 for b in range(2):
  c=['BREAK PC 0xf000',f'CARTRIDGE SETBANK {b}']
  for i in range(256): c+=['POKE 0xfe 0xff 0xef','CPU SET SP 0xfd',f'CPU SET X 0x{i:02x}',f'CPU SET PC 0x{sym(b)["NextAltPacked"]:04x}','CPU STATUS UNSET D','RUN','CPU','PEEK 0xdb']
  t=run(ROM,c,f'graph_bank{b}');cs=cpu(t);ds=peek(t,0xdb);assert len(cs)==len(ds)==256,(len(cs),len(ds))
  for i,(r,d) in enumerate(zip(cs,ds)):
   n,a=(graphs[b]['next'][i],graphs[b]['alt'][i]) if i<192 else (255,255)
   rows.append([b,i,n,a,d,r[1],r[4],i<192,int((r[0],r[1],r[2],r[4],d)==(0xf000,a,i,255,n))])
 with (D/'graph_fixtures.csv').open('w') as f:w=csv.writer(f);w.writerow(['bank','node','expected_next','expected_alt','actual_next','actual_alt','sp','in_domain','pass']);w.writerows(rows)
 print('graph fixtures',len(rows),'valid-domain errors',sum(not r[-1] for r in rows if r[-2]),'invalid 192..255 non-FF',sum(not r[-1] for r in rows if not r[-2]),flush=True)

def screens():
 # Break at exact frame dispatcher entry; reset CPU manually from each mapped bank, then use console controls only.
 # Gopher stock debugger sets cartridge bank and PC, no ROM mutation. Cold reset CPU entry is not electrical power-on test.
 frame=sym(0)['Frame'];print('frame',hex(frame));res=[]
 for b in range(4):
  c=[f'CARTRIDGE SETBANK {b}','CPU SET PC 0xf000',f'BREAK PC 0x{frame:04x}','RUN','RAM','CPU','CARTRIDGE MAPPED','RUN','RAM','CPU','CARTRIDGE MAPPED', 'STICK LEFT FIRE','RUN','RAM','CPU','CARTRIDGE MAPPED','STICK LEFT NOFIRE']
  for _ in range(10): c+=['RUN','RAM','CPU','TV','CARTRIDGE MAPPED']
  c+=['PANEL HOLD RESET','RUN','RAM','CPU','CARTRIDGE MAPPED','PANEL RELEASE RESET','RUN','RAM','CPU','CARTRIDGE MAPPED','STICK LEFT FIRE','RUN','RAM','CPU','STICK LEFT NOFIRE','RUN','RAM','CPU']
  t=run(ROM,c,f'cold_reset_bank{b}'); rr=ram(t); assert len(rr)==17,(b,len(rr));res.append({'startbank':b,'snapshots':[{'state':r[0xae-128],'bank':r[0xaf-128],'level':r[0xb0-128],'delivered':r[0xb1-128],'lives':r[0xdf-128],'phase':r[0xdc-128],'glyph':r[0xbe-128:0xc3-128].hex(),'guard':r[0xf9-128]} for r in rr]})
 (D/'cold_reset.json').write_text(json.dumps(res,indent=2)); print(json.dumps(res))
if __name__=='__main__':
 import sys
 {'graph':graph,'screens':screens}[sys.argv[1]]()
