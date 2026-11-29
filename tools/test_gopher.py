#!/usr/bin/env python3
"""Replay bounded gameplay routes in Gopher2600's frame-stepped debugger."""
from __future__ import annotations
import hashlib, json, re, subprocess, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'build/evidence'
ROM = ROOT / 'build/rom/WRONG_TRACK_NTSC.bin'
FRAME_DELAY = 0.2
GOPHER = 'gopher2600'

def play(commands: list[str]) -> tuple[str, list[list[int]]]:
    p = subprocess.Popen(
        [GOPHER, 'HEADLESS', str(ROM)], stdin=subprocess.PIPE,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1,
        cwd=ROOT,
    )
    assert p.stdin and p.stdout
    for command in commands:
        p.stdin.write(command + '\n')
        p.stdin.flush()
        time.sleep(FRAME_DELAY)
    p.stdin.close()
    output = p.stdout.read()
    code = p.wait(timeout=180)
    if code:
        raise RuntimeError(output[-2000:])
    return output

def state(raw: str, frame_count: int) -> dict:
    # Parse full 128-byte blocks from the hex dump. The terminal also echoes
    # each command, so anchor at RAM row addresses and take the latest row.
    rows = re.findall(r'(?m)^([0-9a-f]{8})\s+((?:[0-9a-f]{2}\s+){16})\s+\|', raw, re.I)
    memory = {}
    for address, data in rows:
        base = int(address, 16)
        for offset, value in enumerate(data.split()):
            memory[base + offset] = int(value, 16)
    if len(memory) < 128:
        raise RuntimeError('Gopher RAM dump is incomplete')
    b = [memory[index] for index in range(128)]
    return {
        'frames_stepped': frame_count,
        'mode': b[0], 'lane': b[1], 'switch_lane': b[2], 'switch_armed': b[3],
        'target_lane': b[7], 'hazard_lane': b[8], 'lives': b[9],
        'score_bcd': [b[10], b[11]], 'deliveries': b[12], 'round': b[13],
        'xpos': b[24], 'cargo_attached': b[25], 'streak': b[61],
    }

def main() -> None:
    global FRAME_DELAY, GOPHER
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--gopher', default=GOPHER)
    ap.add_argument('--frame-delay', type=float, default=FRAME_DELAY)
    args = ap.parse_args()
    FRAME_DELAY = args.frame_delay
    GOPHER = args.gopher
    image = ROM.read_bytes()
    if len(image) != 16384:
        raise SystemExit(f'ROM size must be 16384, got {len(image)}')
    OUT.mkdir(parents=True, exist_ok=True)

    # Start, select lane 1, and complete the known first freight delivery.
    safe_prefix = [
        'CARTRIDGE', 'STICK LEFT NOFIRE', 'STEP FRAME',
        'STICK LEFT FIRE', 'STEP FRAME', 'STICK LEFT NOFIRE', 'STEP FRAME',
        'STICK LEFT DOWN', 'STEP FRAME', 'STICK LEFT NODOWN', 'STEP FRAME',
        'STICK LEFT FIRE', 'STEP FRAME', 'STICK LEFT NOFIRE',
    ]
    prefix_frames = safe_prefix.count('STEP FRAME')
    # Capture the first pickup, first delivery, and following route pattern.
    early_commands = safe_prefix + ['STEP FRAME'] * 107 + ['RAM']
    early_commands += ['STEP FRAME'] * 14 + ['RAM']
    early_commands += ['STEP FRAME'] * 6 + ['RAM']
    # Switch to target lane 2 and capture its pickup and streak delivery.
    early_commands += [
        'STICK LEFT DOWN', 'STEP FRAME', 'STICK LEFT NODOWN', 'STEP FRAME',
        'STICK LEFT FIRE', 'STEP FRAME', 'STICK LEFT NOFIRE',
    ]
    early_commands += ['STEP FRAME'] * 107 + ['RAM']
    early_commands += ['STEP FRAME'] * 14 + ['RAM', 'QUIT']
    safe_log = play(early_commands)
    (OUT / 'gopher_safe_route_raw.log').write_text(safe_log)
    # Decode each RAM snapshot independently to avoid mixing adjacent dumps.
    ram_chunks = re.findall(r'(?ms)(?=^00000000\s).+?(?=^00000000\s|\Z)', safe_log)
    checkpoints = [state(chunk, index) for index, chunk in enumerate(ram_chunks[-5:])]
    if len(checkpoints) != 5:
        print('checkpoints', len(ram_chunks), 'log-head', repr(safe_log[:450]), 'log-tail', repr(safe_log[-700:]))
        raise SystemExit('Expected five safe-route RAM checkpoints')
    attached, delivered, next_route, second_attached, second_delivered = checkpoints
    if not (attached['mode'] == 1 and attached['lane'] == 1 and attached['cargo_attached'] == 1):
        raise SystemExit(f'freight did not attach on lane 1: {attached}')
    if not (delivered['mode'] == 1 and delivered['lane'] == 1 and delivered['cargo_attached'] == 0
            and delivered['score_bcd'] == [5, 0] and delivered['deliveries'] == 1
            and delivered['lives'] == 3 and delivered['streak'] == 1):
        raise SystemExit(f'depot delivery/score check failed: {delivered}')
    if not (next_route['xpos'] == 0 and next_route['target_lane'] == 2):
        raise SystemExit(f'next randomized freight pattern was unexpected: {next_route}')
    if not (second_attached['lane'] == 2 and second_attached['target_lane'] == 2
            and second_attached['cargo_attached'] == 1):
        raise SystemExit(f'second freight did not attach on lane 2: {second_attached}')
    if not (second_delivered['score_bcd'] == [0x15, 0] and second_delivered['deliveries'] == 2
            and second_delivered['streak'] == 2 and second_delivered['lives'] == 3
            and second_delivered['cargo_attached'] == 0):
        raise SystemExit(f'streak bonus delivery failed: {second_delivered}')
    (OUT / 'gopher_safe_route.log').write_text(safe_log)

    # Deliberately select hazard lane 3 and allow the engine to reach it.
    crash_prefix = [
        'CARTRIDGE', 'STICK LEFT NOFIRE', 'STEP FRAME',
        'STICK LEFT FIRE', 'STEP FRAME', 'STICK LEFT NOFIRE', 'STEP FRAME',
        'STICK LEFT DOWN', *(['STEP FRAME'] * 25), 'STICK LEFT NODOWN',
        'STEP FRAME', 'STICK LEFT FIRE', 'STEP FRAME', 'STICK LEFT NOFIRE',
    ]
    crash_frames = crash_prefix.count('STEP FRAME')
    crash_log = play(crash_prefix + ['STEP FRAME'] * 65 + ['RAM', 'QUIT'])
    crash_state = state(crash_log, crash_frames + 65)
    if crash_state['mode'] != 1 or crash_state['lives'] != 2 or crash_state['xpos'] >= 20:
        raise SystemExit(f'hazard collision did not cost one life and reset the route: {crash_state}')
    (OUT / 'gopher_hazard_route.log').write_text(crash_log)

    report = {
        'emulator': 'Gopher2600 HEADLESS', 'mapper': 'F6', 'region': 'NTSC',
        'rom_bytes': len(image), 'rom_sha256': hashlib.sha256(image).hexdigest(),
        'safe_route': {
            'pickup_checkpoint': attached, 'first_depot_checkpoint': delivered,
            'second_route_start': next_route, 'second_pickup_checkpoint': second_attached,
            'streak_bonus_depot_checkpoint': second_delivered, 'result': 'PASS',
        },
        'hazard_route': {'post_collision': crash_state, 'result': 'PASS'},
        'scope': 'frame-stepped start, switch, cargo attachment, depot score, and collision/life-loss routes',
    }
    (OUT / 'gopher_gameplay_summary.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))

if __name__ == '__main__':
    main()
