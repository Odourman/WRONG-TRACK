import subprocess, re, json, sys, hashlib, time, threading
from pathlib import Path
P=Path('lab/evidence')
R=P/'WRONG_TRACK_GRID_NTSC.bin'
G=json.loads(Path('lab/graph.json').read_text())
def run(label,control,frames,events=None):
    commands=['CARTRIDGE', 'STICK LEFT '+control]
    events=events or {}
    for i in range(frames):
        commands.extend(events.get(i,[]))
        commands.append('STEP FRAME')
        if i%8==7: commands.append('RAM')
    commands+=['QUIT']
    proc=subprocess.Popen([sys.argv[1],'HEADLESS',str(R)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1)
    lines=[]
    reader=threading.Thread(target=lambda:lines.extend(proc.stdout),daemon=True); reader.start()
    for cmd in commands:
        proc.stdin.write(cmd+'\n');proc.stdin.flush();time.sleep(.08)
    proc.stdin.close();proc.wait(timeout=90);reader.join(timeout=5)
    output=''.join(lines)
    (P/(label+'.log')).write_text(output)
    chunks=re.split(r'(?m)(?=^00000000\s)',output)
    snaps=[]
    for chunk in chunks:
        mem={}
        for a,data in re.findall(r'(?m)^([0-9a-f]{8})\s+((?:[0-9a-f]{2}\s+){16})\s+\|',chunk,re.I):
            for i,v in enumerate(data.split()): mem[int(a,16)+i]=int(v,16)
        if len(mem)==128:
            snaps.append({'history':[mem[i] for i in range(0x48,0x4c)],'cargo':mem[0x4c],'score':mem[0x4d],'lives':mem[0x4e],'tick':mem[0x4f],'armed':mem[0x50],'flash':mem[0x52]})
    assert proc.returncode==0,proc.returncode
    assert 'unrecognised command' not in output, 'invalid debugger command'
    assert len(snaps)==frames//8,(label,len(snaps))
    for v in snaps:
        h=v['history']
        assert all(h[i] in (G['next'][h[i+1]],G['alt'][h[i+1]]) for i in range(3)),v
    return snaps
safe=run('gopher_down','DOWN',600)
haz=run('gopher_up','UP',400)
assert any(v['cargo'] for v in safe), 'pickup absent'
assert any(v['score'] for v in safe), 'delivery absent'
assert any(v['flash'] for v in haz), 'collision absent'
report={'rom_sha256':hashlib.sha256(R.read_bytes()).hexdigest(),'emulator':'Gopher2600 v0.55.0 HEADLESS','safe_frames_requested':600,'hazard_frames_requested':400,'safe':safe,'hazard':haz,'history_checks':3*(len(safe)+len(haz))}
(P/'gopher_result.json').write_text(json.dumps(report,indent=2))
print('PASS',report['history_checks'])
