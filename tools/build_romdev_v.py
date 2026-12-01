#!/usr/bin/env python3
"""Isolated native DASM build for ROM DEVELOPMENT V.

Never deletes or overwrites the historical build/ tree or prior ROM evidence.
"""
from __future__ import annotations
import hashlib, json, os, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "production" / "romdev_v" / "build"

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def main() -> None:
    dasm = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("DASM", "tools/dasm"))
    if not dasm.is_absolute(): dasm = ROOT / dasm
    if not dasm.exists(): raise SystemExit(f"DASM not found: {dasm}")
    if (ROOT / "src/main.asm").read_bytes() != (ROOT / "production/game.asm").read_bytes():
        raise SystemExit("source mirror differs: src/main.asm != production/game.asm")
    OUT.mkdir(parents=True, exist_ok=True)
    banks=[]
    for bank in range(4):
        bin_path=OUT/f"bank{bank}.bin"; lst=OUT/f"bank{bank}.lst"; sym=OUT/f"bank{bank}.sym"
        cmd=[str(dasm),"production/game.asm","-f3",f"-o{bin_path}",f"-l{lst}",f"-s{sym}","-DNTSC=1",f"-DBANK={bank}","-v0"]
        subprocess.run(cmd,cwd=ROOT,check=True)
        data=bin_path.read_bytes()
        if len(data)!=4096: raise SystemExit(f"bank {bank} is {len(data)} bytes")
        if data[-4:]!=bytes((0,0xF0,0,0xF0)): raise SystemExit(f"invalid bank {bank} vectors: {data[-4:].hex()}")
        banks.append(data)
    if len(set(banks))!=4: raise SystemExit("F6 banks are not distinct")
    rom=b"".join(banks)
    if len(rom)!=16384: raise SystemExit("ROM must be exactly 16384 bytes")
    rp=OUT/"WRONG_TRACK_ROMDEV_V_NTSC.bin"; rp.write_bytes(rom)
    result={"region":"NTSC","mapper":"F6","cartridge_ram":0,"bytes":len(rom),"sha256":sha(rom),"dasm":str(dasm),"banks":[{"bank":i,"bytes":len(b),"sha256":sha(b),"symbols":f"bank{i}.sym"} for i,b in enumerate(banks)]}
    (OUT/"build.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
if __name__=="__main__": main()
