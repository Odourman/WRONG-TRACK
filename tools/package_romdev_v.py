#!/usr/bin/env python3
"""Create the clean ROM-only player ZIP from the current isolated build."""
import hashlib, json, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
BUILD=ROOT/'production/romdev_v/build'
def sha(b): return hashlib.sha256(b).hexdigest()
def main():
    rom=BUILD/'WRONG_TRACK_ROMDEV_V_NTSC.bin'
    data=rom.read_bytes(); manifest=json.loads((BUILD/'build.json').read_text())
    if len(data)!=16384 or sha(data)!=manifest['sha256']: raise SystemExit('ROM does not match the isolated native manifest')
    player=BUILD/'player'; player.mkdir(parents=True,exist_ok=True)
    name='WRONG_TRACK_ROMDEV_V_NTSC.bin'; (player/name).write_bytes(data)
    (player/'README.txt').write_text('WRONG TRACK! ROM Development V\n\nAtari 2600 NTSC cartridge image. Mapper: F6. ROM size: 16,384 bytes.\n\nControls: Up arms the default route; Down arms the alternate route; Fire toggles the armed switch choice. Fire starts from Title/Game Over. Console Reset returns to title; high score persists until power-off. Deliver three cargo loads to advance; level tops out at 9 and play continues.\n\nThis is a review candidate and has not received product approval.\n')
    (player/'SHA256SUMS.txt').write_text(f'{sha(data)}  {name}\n')
    package=BUILD/'WRONG_TRACK_ROMDEV_V_PLAYER.zip'
    with zipfile.ZipFile(package,'w',zipfile.ZIP_DEFLATED,9) as z:
        for p in sorted(player.iterdir()): z.write(p,p.name)
    with zipfile.ZipFile(package) as z:
        if z.testzip() is not None: raise SystemExit('player ZIP CRC check failed')
        if z.namelist()!=['README.txt','SHA256SUMS.txt',name]: raise SystemExit(f'unexpected player files: {z.namelist()}')
        if z.read(name)!=data: raise SystemExit('player ZIP ROM mismatch')
    print(json.dumps({'archive':str(package.relative_to(ROOT)),'bytes':package.stat().st_size,'rom_sha256':sha(data),'files':['README.txt','SHA256SUMS.txt',name]},indent=2))
if __name__=='__main__': main()
