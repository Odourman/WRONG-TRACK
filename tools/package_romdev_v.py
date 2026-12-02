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
    (player/'README.txt').write_text('''WRONG TRACK! - ROM Development V

Atari 2600 NTSC cartridge image. Mapper: F6. ROM size: 16,384 bytes.

CONTROLS
Press Fire on the title or Game Over screen to start. Up arms the default route and Down arms the alternate route at an upcoming switch. Fire toggles the armed choice during play. The route indicator and locomotive turn gold when the alternate route is armed. Console Reset returns to the title screen; it does not clear the current powered-session high score.

PLAY
Collect up to three freight wagons and deliver them to a station. The default route reaches the safe station; the alternate route reaches cargo and the risk station. A delivery scores 10, 40 or 90 points with one, two or three wagons at the safe station, and 20, 60 or 120 points at the risk station. Deliver three loads to advance a level. There are three lives. Hitting a fixed track obstruction, a closed crossing or an occupied track segment costs a life and drops cargo. Train movement takes eight phases per track cell. Crossing gates tighten from 112 clock ticks on level 1 to 80 on level 5, then remain at 80. Each map provides a warning shortly before a gate closes. The level counter stops at 9, but play continues.

High score stays in RIOT RAM until the console is powered off. There is no battery-backed save RAM.

This is a review candidate and has not received product approval.
''')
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
