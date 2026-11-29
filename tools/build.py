#!/usr/bin/env python3
"""Build the NTSC-only 16 KiB F6 ROM from four distinct 4 KiB banks."""
from __future__ import annotations
import argparse, hashlib, json, os, shutil, subprocess, zipfile, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'build'
def sha(b): return hashlib.sha256(b).hexdigest()
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--dasm',default=os.environ.get('DASM',shutil.which('dasm'))); ap.add_argument('--preserve-evidence',action='store_true',help='retain build/evidence files while rebuilding and packaging'); args=ap.parse_args()
 if not args.dasm or not Path(args.dasm).exists(): raise SystemExit('DASM not found')
 backup=None
 if args.preserve_evidence and (OUT/'evidence').exists():
  backup=Path(tempfile.mkdtemp(prefix='wrong-track-evidence-'))/'evidence'; shutil.copytree(OUT/'evidence',backup)
 if OUT.exists(): shutil.rmtree(OUT)
 OUT.mkdir(parents=True,exist_ok=True)
 if backup: shutil.copytree(backup,OUT/'evidence')
 work=OUT/'ntsc'; work.mkdir(parents=True,exist_ok=True); banks=[]; builds=[]
 for n in range(4):
  path=work/f'bank{n}.bin'; lst=work/f'bank{n}.lst'; sym=work/f'bank{n}.sym'
  cmd=[args.dasm,'src/main.asm','-f3',f'-o{path}',f'-l{lst}',f'-s{sym}','-DNTSC=1',f'-DBANK={n}','-v0']
  subprocess.run(cmd,cwd=ROOT,check=True); data=path.read_bytes()
  if len(data)!=4096: raise SystemExit(f'bank {n} size={len(data)}')
  if data[-4:]!=bytes((0,0xF0,0,0xF0)): raise SystemExit(f'bad bank {n} reset vector: {data[-4:].hex()}')
  banks.append(data); builds.append({'bank':n,'bytes':4096,'sha256':sha(data),'listing':str(lst.relative_to(ROOT)),'symbols':str(sym.relative_to(ROOT))})
 if len(set(banks))!=4: raise SystemExit('F6 bank content must be distinct')
 rom=OUT/'rom/WRONG_TRACK_NTSC.bin'; rom.parent.mkdir(parents=True,exist_ok=True); image=b''.join(banks); rom.write_bytes(image)
 if len(image)!=16384: raise SystemExit(f'ROM size {len(image)}')
 (OUT/'build_results.json').write_text(json.dumps({'region':'NTSC','mapper':'F6','bytes':len(image),'sha256':sha(image),'banks':builds},indent=2)+'\n')
 package=OUT/'WRONG_TRACK_NTSC_RECONSTRUCTION.zip'
 files=[p for p in ROOT.rglob('*') if p.is_file() and not any(x in p.parts for x in ('.git','build')) and p.suffix not in ('.pyc',)]
 files += [rom,OUT/'build_results.json']
 files += sorted((OUT/'ntsc').glob('bank*.lst')) + sorted((OUT/'ntsc').glob('bank*.sym'))
 if (OUT/'evidence').exists(): files += sorted(p for p in (OUT/'evidence').rglob('*') if p.is_file())
 sums=''.join(f'{sha(p.read_bytes())}  {p.relative_to(ROOT).as_posix()}\n' for p in sorted(set(files)))
 (OUT/'SHA256SUMS.txt').write_text(sums)
 files += [OUT/'SHA256SUMS.txt']
 with zipfile.ZipFile(package,'w',zipfile.ZIP_DEFLATED,9) as z:
  for p in sorted(set(files)): z.write(p,p.relative_to(ROOT).as_posix())
 with zipfile.ZipFile(package) as z:
  if z.testzip(): raise SystemExit('zip CRC error')
  if z.read('build/rom/WRONG_TRACK_NTSC.bin')!=image: raise SystemExit('package ROM mismatch')
 print(json.dumps({'rom':str(rom.relative_to(ROOT)),'bytes':len(image),'sha256':sha(image),'banks':builds,'package':str(package.relative_to(ROOT)),'package_bytes':package.stat().st_size},indent=2))
if __name__=='__main__': main()
