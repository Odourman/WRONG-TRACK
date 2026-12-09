from model import *
import pathlib, json
G=graph(3); XY=G['xy']; B=[(4,7),(10,21),(25,10),(25,15),(35,7)]
# Actual collision mask: same row ±1 cell for physical sprite widths.
def barrier_mask(p):return sum(1<<i for i,(x,y) in enumerate(B) if p[1]==y and abs(p[0]-x)<=1)
def pf(x):
    h=x//20; x%=20
    return (3*h+(0 if x<4 else 1 if x<12 else 2), 1<<(x+4 if x<4 else 11-x if x<12 else x-12))
def rowbits(points):
    arr=[[0]*24 for _ in range(6)]
    for x,y in points:
        i,m=pf(x); arr[i][y]|=m
    return arr
# Permanent track dots; all connector nodes shown. Station at bottom switch, roof/sign below outer loop.
tracks=set(XY)
# horizontal dots every other cell, always junction and vertical dots; maintain aligned junctions.
points=set()
for l,r,t,b in RECTS:
    for x in range(l,r+1):
        if x%2==0 or x in (l,r,MID_X):points.add((x,t));points.add((x,b))
    for y in range(t,b+1):
        if y%2==0 or y in (t,b,MID_Y):points.add((l,y));points.add((r,y))
for j,p in enumerate(XY):
    if G['lanes'][j]==-1:points.add(p)
# Station as a broad white platform with two uprights on each side of the transverse bottom junction.
for y in (15,18,21):points.update([(19,y),(20,y),(21,y)])
points.update((x,23) for x in range(16,25))
points.update([(16,22),(24,22),(20,22)])
# Barrier width: visible striped 4-pixel block with 2x2 side shoulders for recognizable crossbar.
bar={(x+dx,y) for x,y in B for dx in (-1,0,1)}
# GAME OVER alternate map: 3x5 text spaced in centre.
FONT={'0':['111','101','101','101','111'],'1':['010','110','010','010','111'],'2':['111','001','111','100','111'],'3':['111','001','111','001','111'],'4':['101','101','111','001','001'],'5':['111','100','111','001','111'],'6':['111','100','111','101','111'],'7':['111','001','010','010','010'],'8':['111','101','111','101','111'],'9':['111','101','111','001','111'],'G':['111','100','101','101','111'],'A':['010','101','111','101','101'],'M':['101','111','111','101','101'],'E':['111','100','110','100','111'],'O':['111','101','101','101','111'],'V':['101','101','101','101','010'],'R':['110','101','110','101','101']}
def words(text,y):return {(12+i*4+x,y+r) for i,ch in enumerate(text) for r,row in enumerate(FONT[ch]) for x,v in enumerate(row) if v=='1'}
go=words('GAME',5)|words('OVER',13)
def output(arr,name):
    return name+':\n'+''.join('        .byte '+','.join('$%02X'%v for v in arr[i:i+16])+'\n' for i in range(0,len(arr),16))
flags=[G['station'][i]|(G['arm'][i]<<1) for i in range(len(XY))]
static=''
static+=output(G['nxt'],'NextNode')+output(G['outer'],'OutNode')+output(G['inner'],'InNode')+output(flags,'NodeFlag')+output([x for x,y in XY],'NodeX')+output([y for x,y in XY],'NodeY')+output([barrier_mask(p) for p in XY],'Hazard')
static+=output([pf(x)[0] for x in range(40)],'ByteIndex')+output([pf(x)[1] for x in range(40)],'BitMask')
static+=output([sum((1<<(7-i)) for i,v in enumerate(row) if v=='1') for d in range(10) for row in FONT[str(d)]],'FontLeft')
static+=output([sum((1<<(3-i)) for i,v in enumerate(row) if v=='1') for d in range(10) for row in FONT[str(d)]],'FontRight')
static+=output([sum((1<<(i+off)) for off in (0,4) for i,v in enumerate(row) if v=='1') for row in FONT['0']],'FontZeros')
static+=output([0,0x80,0xA0,0xA8],'CarHUD')
# Visible tables page-aligned to make absolute-indexed loads constant time.
static+='        align 256\n'
static+='        IF BANK = 1\n'+''.join(output(a,'Track'+str(i)) for i,a in enumerate(rowbits(go)))+''.join(output(a,'Barrier'+str(i)) for i,a in enumerate(rowbits(set())[:4]))+'        ELSE\n'+''.join(output(a,'Track'+str(i)) for i,a in enumerate(rowbits(points)))+''.join(output(a,'Barrier'+str(i)) for i,a in enumerate(rowbits(bar)[:4]))+'        ENDIF\n        align 256\n'
static+='        IF BANK = 1\n'+''.join(output(a,'Barrier'+str(i+4)) for i,a in enumerate(rowbits(set())[4:]))+'        ELSE\n'+''.join(output(a,'Barrier'+str(i+4)) for i,a in enumerate(rowbits(bar)[4:]))+'        ENDIF\n'
(ROOT/'tables.inc').write_text(static);(ROOT/'graph.json').write_text(json.dumps(dict(**G,barriers=B,barrier_mask=[barrier_mask(p) for p in XY]),indent=2)+'\n')
print('nodes',len(XY),'barriers',B,'data bytes',len(XY)*7+80+105+12*24)
