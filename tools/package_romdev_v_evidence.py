#!/usr/bin/env python3
"""Package the complete ROMDEV V source, release, and verification evidence."""
import hashlib, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
BUILD=ROOT/'production/romdev_v/build'
OUT=BUILD/'WRONG_TRACK_ROMDEV_V_COMPLETE.zip'
SOURCES=[
 'README.md','docs/BUILD.md','docs/VERIFICATION_REPORT.md','docs/KNOWN_LIMITATIONS.md',
 'production/game.asm','production/tables.inc','production/probe.go',
 'production/graphs.json','production/build.sh','production/visual_bank_gate.py','src/main.asm',
 'tools/build_romdev_v.py','tools/build.py','tools/hud_rgb_oracle.py','tools/visual_map_oracle.py',
 'tools/package_romdev_v.py','tools/package_romdev_v_evidence.py','tools/test_gopher.py',
 'tools/DASM_SHA256.txt','tools/dasm',
 '.github/workflows/build.yml','.github/workflows/production-native.yml','.github/workflows/romdev-v-verification.yml'
]
def sha(b): return hashlib.sha256(b).hexdigest()
def main():
    rom=BUILD/'WRONG_TRACK_ROMDEV_V_NTSC.bin'
    if not rom.exists() or rom.stat().st_size!=16384: raise SystemExit('ROM V is missing or not 16 KiB')
    entries={}
    for rel in SOURCES:
        p=ROOT/rel
        if p.exists(): entries['source/'+rel]=p
    entries['release/WRONG_TRACK_ROMDEV_V_NTSC.bin']=rom
    for p in sorted((ROOT/'tests').rglob('*')):
        if p.is_file() and '__pycache__' not in p.parts:
            entries['verification/source-tests/'+p.relative_to(ROOT/'tests').as_posix()]=p
    for p in BUILD.rglob('*'):
        if not p.is_file() or p==OUT: continue
        rel=p.relative_to(BUILD).as_posix()
        if rel=='WRONG_TRACK_ROMDEV_V_NTSC.bin': continue
        if rel.startswith('player/'): entries['release/player/'+p.relative_to(BUILD/'player').as_posix()]=p
        elif p.suffix in ('.lst','.sym') or p.name in ('build.json','native-build.log','gopher-source.txt'):
            entries['source/native/'+rel]=p
        else: entries['verification/'+rel]=p
    refs={
      'P5a_REFERENCE.bin':'historical_references/ROMDEV_II_P5A_REFERENCE_16K.bin',
      'ROMDEV_III_REFERENCE.bin':'historical_references/ROMDEV_III_REFERENCE_16K.bin',
      'WRONG_TRACK_NTSC.bin':'historical_references/ROMDEV_IV_REFERENCE_16K.bin',
      'WRONG_TRACK_CHECKPOINT_A_NTSC.bin':'historical_references/ROMDEV_IV_CHECKPOINT_A_16K.bin',
      'CHECKPOINT_B_SPRITE_ALT1_NTSC.bin':'historical_references/ROMDEV_IV_CHECKPOINT_B_ALT1_16K.bin'
    }
    for fn,dest in refs.items():
        p=ROOT/'production/evidence'/fn
        if p.exists(): entries[dest]=p
    manifest=''.join(f'{sha(p.read_bytes())}  {name}\n' for name,p in sorted(entries.items()))
    tmp=BUILD/'PACKAGE_SHA256SUMS.txt';tmp.write_text(manifest);entries['verification/SHA256SUMS.txt']=tmp
    with zipfile.ZipFile(OUT,'w',zipfile.ZIP_DEFLATED,6) as z:
        for name,p in sorted(entries.items()): z.write(p,name)
    with zipfile.ZipFile(OUT) as z:
        bad=z.testzip()
        if bad: raise SystemExit(f'ZIP CRC failure: {bad}')
        if z.read('release/WRONG_TRACK_ROMDEV_V_NTSC.bin')!=rom.read_bytes(): raise SystemExit('release ROM differs from native build')
    print(f'{OUT} {OUT.stat().st_size} bytes SHA256 {sha(OUT.read_bytes())}')
if __name__=='__main__': main()
