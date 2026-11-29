#!/usr/bin/env python3
"""Build and package WRONG TRACK! NTSC and PAL F6 images with DASM."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "build"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def build_region(dasm: str, region: str, ntsc: int) -> dict:
    work = OUT / region.lower()
    work.mkdir(parents=True, exist_ok=True)
    bank = work / "bank0.bin"
    lst = work / "main.lst"
    sym = work / "main.sym"
    cmd = [dasm, "src/main.asm", "-f3", f"-o{bank}", f"-l{lst}", f"-s{sym}", f"-DNTSC={ntsc}", "-v0"]
    subprocess.run(cmd, cwd=ROOT, check=True)
    raw = bank.read_bytes()
    if len(raw) != 4096:
        raise SystemExit(f"{region}: DASM bank is {len(raw)} bytes, expected 4096")
    vectors = raw[0xFFC:0x1000]
    if vectors != bytes((0x00, 0xF0, 0x00, 0xF0)):
        raise SystemExit(f"{region}: invalid reset vectors {vectors.hex()}")
    image = raw * 4
    rom_dir = OUT / "rom"
    rom_dir.mkdir(exist_ok=True)
    rom = rom_dir / f"WRONG_TRACK_{region}.bin"
    rom.write_bytes(image)
    banks = [image[i:i + 4096] for i in range(0, len(image), 4096)]
    if len(image) != 16384 or any(bank != raw for bank in banks):
        raise SystemExit(f"{region}: F6 image validation failed")
    return {
        "region": region,
        "mapper": "F6, four identical 4 KiB banks",
        "bytes": len(image),
        "sha256": sha(image),
        "bank_sha256": [sha(bank) for bank in banks],
        "reset_vectors_per_bank": vectors.hex(),
        "dasm_command": "dasm " + " ".join(arg.replace(str(ROOT) + "/", "") for arg in cmd[1:]),
        "bank_listing": str(lst.relative_to(ROOT)),
        "symbol_file": str(sym.relative_to(ROOT)),
    }


def write_package(results: list[dict]) -> Path:
    OUT.mkdir(exist_ok=True)
    package = OUT / "WRONG_TRACK_PARTIAL_CANDIDATE_2026-11-29.zip"
    docs = ROOT / "docs"
    included = [
        ROOT / "README.md", ROOT / "Makefile", ROOT / "src/main.asm",
        ROOT / "src/tracklines.inc", ROOT / "src/spriterasters.inc",
        ROOT / "tools/build.py", ROOT / "tools/test_gopher.py",
        ROOT / ".github/workflows/build.yml", docs / "BUILD.md", docs / "DESIGN.md",
        docs / "RESEARCH_NOTES.md", docs / "VERIFICATION_REPORT.md",
        docs / "KNOWN_LIMITATIONS.md", OUT / "build_results.json",
        OUT / "rom/WRONG_TRACK_NTSC.bin", OUT / "rom/WRONG_TRACK_PAL.bin",
        OUT / "ntsc/main.lst", OUT / "ntsc/main.sym", OUT / "pal/main.lst", OUT / "pal/main.sym",
    ]
    lines = []
    for path in included:
        if path.is_file():
            rel = path.relative_to(OUT) if path.is_relative_to(OUT) else Path("source") / path.relative_to(ROOT)
            lines.append(f"{sha(path.read_bytes())}\t{path.stat().st_size}\t{rel.as_posix()}")
    (OUT / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    files = [p for p in OUT.rglob("*") if p.is_file() and p != package and p.name not in {"package.zip", "MANIFEST.tsv"}]
    manifest = []
    for p in sorted(files):
        rel = p.relative_to(OUT).as_posix()
        manifest.append(f"{rel}\t{p.stat().st_size}\t{sha(p.read_bytes())}")
    (OUT / "MANIFEST.tsv").write_text("path\tbytes\tsha256\n" + "\n".join(manifest) + "\n", encoding="utf-8")
    with zipfile.ZipFile(package, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        zf.write(OUT / "MANIFEST.tsv", "MANIFEST.tsv")
        zf.write(OUT / "SHA256SUMS.txt", "SHA256SUMS.txt")
        for p in [*files, package]:
            if p == package or p.name in {"MANIFEST.tsv", "SHA256SUMS.txt"}:
                continue
            rel = p.relative_to(OUT).as_posix()
            zf.write(p, rel)
    with zipfile.ZipFile(package) as zf:
        bad = zf.testzip()
        if bad:
            raise SystemExit(f"ZIP CRC failure: {bad}")
        for region in ("NTSC", "PAL"):
            arc = f"rom/WRONG_TRACK_{region}.bin"
            if zf.read(arc) != (OUT / arc).read_bytes():
                raise SystemExit(f"ZIP ROM mismatch: {arc}")
    return package


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dasm", default=os.environ.get("DASM", shutil.which("dasm")), help="path to DASM executable")
    args = ap.parse_args()
    if not args.dasm or not Path(args.dasm).exists():
        raise SystemExit("DASM not found. Install DASM or pass --dasm /path/to/dasm")
    OUT.mkdir(exist_ok=True)
    results = [build_region(args.dasm, "NTSC", 1), build_region(args.dasm, "PAL", 0)]
    (OUT / "build_results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    package = write_package(results)
    print(json.dumps({"builds": results, "package": str(package.relative_to(ROOT)), "package_bytes": package.stat().st_size}, indent=2))


if __name__ == "__main__":
    main()
