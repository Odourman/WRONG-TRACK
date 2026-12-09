"""Native stock Gopher debugger campaign with per-step RAM parity and per-frame line count.
No RAM injection, only joystick and STEP FRAME. Reproducible with shared V1 toolchain.
"""
import pathlib,json,subprocess,re,sys,os
R=pathlib.Path(__file__).parent;EV=R/'evidence_c';EV.mkdir(exist_ok=True)
mode=sys.argv[1] if len(sys.argv)>1 else 'perfect';rom=R/'WRONG_TRACK_R1C_NTSC_F6.bin'
plan=json.loads((R/'layout_selected5.json').read_text())
cmd=[];expected=[];frame=0;speed=14;lap=1;score=0
addresses=list(range(0x80,0x8a))+[0x8a,0x8b,0x8c,0x8d,0x8e,0x8f,0x90,0x91,0x93,0x94]
peek='PEEK '+' '.join(hex(x) for x in addresses)
def step_frame():
    global frame
    frame+=1;cmd.extend(['STEP FRAME','TV FRAME'])
if mode=='perfect':
    armed=0
    step_frame()
    for s in plan['steps'][:250]:
        a=s['action'];key={'outer':'UP','inner':'DOWN'}.get(a)
        if key:cmd.append('STICK LEFT '+key)
        for k in range(speed):
            step_frame()
            if key and k==0:cmd.append('STICK LEFT NO'+key)
        if s['node'] in (49,129,177):armed=1
        if s['arrival']:score+=5;lap+=1;speed=max(8,speed-1);armed=0
        expected.append([*s['history'],3,0,speed,s['enemy'],0,armed,((score//10)<<4)|(score%10),0,0,lap]);cmd.append(peek)
else:
    for i in range(1600):
        step_frame()
        if (i+1)%14==0:cmd.append(peek)
cmd.append('QUIT');(EV/(mode+'.cmd')).write_text('\n'.join(cmd)+'\n')
env=os.environ.copy();home=EV/(mode+'-home');home.mkdir(exist_ok=True);env['HOME']=str(home)
with (EV/(mode+'.log')).open('wb') as out:
    p=subprocess.run(['gopher2600','headless',str(rom)],input=('SCRIPT '+str(EV/(mode+'.cmd'))+'\n').encode(),stdout=out,stderr=subprocess.STDOUT,env=env,timeout=420)
assert p.returncode==0,p.returncode
log=(EV/(mode+'.log')).read_text(); totals=list(map(int,re.findall(r'total: (\d+)',log)))
vals=[int(m,16) for m in re.findall(r'\(RAM\) = 0x([0-9a-fA-F]{2})',log)];assert len(vals)%len(addresses)==0
states=[vals[i:i+len(addresses)] for i in range(0,len(vals),len(addresses))]
assert len(totals)==frame,(len(totals),frame)
from collections import Counter
res={'mode':mode,'frames':frame,'raster_totals_after_boot':dict(Counter(totals[1:])),'checkpoints':len(states),'final':dict(zip([hex(x) for x in addresses],states[-1]))}
if mode=='perfect':
    mismatches=[{'step':i+1,'expected':e,'actual':a} for i,(e,a) in enumerate(zip(expected,states)) if e!=a]
    res.update(expected_checkpoints=len(expected),mismatch_count=len(mismatches),first_mismatches=mismatches[:10],laps=lap-1,score=score*100)
else:
    res['game_over']=any(s[-2]==1 for s in states);res['first_sample_gameover_frame']=next((14*(i+1) for i,s in enumerate(states) if s[-2]==1),None);res['wagon_transitions']=[(14*(i+1),s[10],s[17]) for i,s in enumerate(states) if i==0 or s[10]!=states[i-1][10]]
(EV/(mode+'_result.json')).write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
