#!/usr/bin/env python3
"""Bounded normal-input smoke profiles for Gopher2600 HEADLESS mode."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess
import time

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "build/evidence"


def profile(gopher: str, region: str, scenario: str, lanes: int, expected: dict) -> dict:
    rom = ROOT / f"build/rom/WRONG_TRACK_{region}.bin"
    commands = [
        "CARTRIDGE",
        "STICK LEFT FIRE", "STEP FRAME",       # Start from title.
        "STICK LEFT NOFIRE", "STEP FRAME",     # Release and latch neutral.
    ]
    if lanes == 3:
        commands += ["STICK LEFT DOWN"] + ["STEP FRAME"] * 25
        commands += ["STICK LEFT NODOWN", "STEP FRAME"]
    else:
        commands += ["STICK LEFT DOWN", "STEP FRAME", "STICK LEFT NODOWN", "STEP FRAME"]
    commands += ["STICK LEFT FIRE", "STEP FRAME", "STICK LEFT NOFIRE", "STEP FRAME"]
    post_start_steps = (1 + (27 if lanes == 3 else 2) + 2)
    commands += ["STEP FRAME"] * (48 - post_start_steps)
    commands += ["RAM", "TV FRAME", f"SCREENSHOT build/evidence/{region.lower()}_{scenario}.png", "QUIT"]
    p = subprocess.Popen(
        [gopher, "HEADLESS", str(rom)],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, bufsize=1, cwd=ROOT,
    )
    assert p.stdin is not None
    for command in commands:
        p.stdin.write(command + "\n")
        p.stdin.flush()
        time.sleep(0.1)
    p.stdin.close()
    assert p.stdout is not None
    output = p.stdout.read()
    code = p.wait(timeout=30)
    (EVIDENCE / f"{region.lower()}_{scenario}.log").write_text(output, encoding="utf-8")
    if code != 0:
        raise RuntimeError(f"Gopher2600 returned {code}: {output[-1000:]}")
    ram = re.search(r"00000000\s+((?:[0-9a-f]{2}\s+){16})", output, re.I)
    if not ram:
        raise RuntimeError(f"RAM dump missing: {output[-1500:]}")
    b = [int(v, 16) for v in ram.group(1).split()]
    state = {"mode": b[0], "lane": b[1], "switch_lane": b[2], "switch": b[3],
             "lives": b[9], "score_low": b[10], "score_high": b[11], "delivered": b[12],
             "round": b[13], "tick": b[6], "target": b[7], "hazard": b[8]}
    frame = re.search(r"total:\s*(\d+)", output)
    state["frame_scanlines"] = int(frame.group(1)) if frame else None
    state["cartridge"] = "F6" if "(F6)" in output else "UNKNOWN"
    for key, value in expected.items():
        if state.get(key) != value:
            raise RuntimeError(f"{region}/{scenario}: expected {key}={value}, got {state.get(key)}; {output[-1000:]}")
    return state


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gopher", default="/tmp/gopher2600")
    args = ap.parse_args()
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    results = {}
    for region, lines in (("NTSC", 262), ("PAL", 312)):
        results[f"{region}_pickup"] = profile(args.gopher, region, "pickup", 1,
            {"mode": 1, "lane": 1, "lives": 3, "score_low": 5, "delivered": 1,
             "frame_scanlines": lines, "cartridge": "F6"})
        results[f"{region}_hazard"] = profile(args.gopher, region, "hazard", 3,
            {"mode": 1, "lane": 3, "lives": 2, "score_low": 0, "delivered": 0,
             "frame_scanlines": lines, "cartridge": "F6"})
    (EVIDENCE / "gopher_summary.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
