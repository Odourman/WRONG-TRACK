#!/usr/bin/env python3
"""Check F6 detection and the Fire-to-game start path in Gopher2600."""
from __future__ import annotations
import hashlib,json,re,subprocess,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'build/evidence'
def main():
 import argparse
 ap=argparse.ArgumentParser();ap.add_argument('--gopher',default='gopher2600');args=ap.parse_args()
 rom=ROOT/'build/rom/WRONG_TRACK_NTSC.bin';data=rom.read_bytes()
 if len(data)!=16384: raise SystemExit(f'ROM size must be 16384, got {len(data)}')
 OUT.mkdir(parents=True,exist_ok=True)
 p=subprocess.Popen([args.gopher,'HEADLESS',str(rom)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,
   stderr=subprocess.STDOUT,text=True,bufsize=1,cwd=ROOT)
 assert p.stdin and p.stdout
 for command in ['CARTRIDGE','STICK LEFT FIRE','STEP FRAME','STICK LEFT NOFIRE','STEP FRAME','RAM','TV FRAME','QUIT']:
  p.stdin.write(command+'\n');p.stdin.flush();time.sleep(.11)
 p.stdin.close();out=p.stdout.read();code=p.wait(timeout=30)
 (OUT/'gopher_start.log').write_text(out)
 if code: raise SystemExit(out[-2000:])
 if '(F6)' not in out: raise SystemExit('Gopher did not identify the F6 cartridge')
 rows=re.findall(r'^\s*[0-9a-f]{8}\s+((?:[0-9a-f]{2}\s+){16})',out,re.I|re.M)
 if not rows: raise SystemExit('Gopher RAM dump is missing')
 b=[int(x,16) for row in rows for x in row.split()]
 if b[0]!=1: raise SystemExit(f'Fire did not start the game (MODE={b[0]})')
 summary={'emulator':'Gopher2600 HEADLESS','mapper':'F6','region':'NTSC','rom_bytes':len(data),
  'rom_sha256':hashlib.sha256(data).hexdigest(),'mode_after_fire':b[0],
  'ram_dump':b[:16],'scope':'F6 recognition and title-to-game start only'}
 (OUT/'gopher_summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
