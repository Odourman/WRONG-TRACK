#!/usr/bin/env python3
"""Augment the qualified historic driver with new independent assertions/observations.
It remains a reused driver; new oracles are separate and do not imply independence of simulator.
"""
import sys,hashlib
from pathlib import Path
s=Path(sys.argv[1]).read_text()
def replace(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
replace('type Probe struct {','''type Probe struct {
 PVResultChecks, PVResultErrors int
 PVResultWitness []string
 PVTrace *csv.Writer
 PVAudio *csv.Writer
 PVMinGuardSP int
 PVArmed, PVFirePrev int
''')
# New controller policy: first session expert until level 9; then force real mistakes.
replace('case "strategic":','''case "pv-nine":
    p.FirstTurn=true;p.ThirdTurn=true;p.Late=false;p.Risk=false
    if s.Level==9 || p.Session>1 {p.FirstTurn=p.Laps%4==0;p.ThirdTurn=p.Laps%5==0;p.Risk=true}
   case "strategic":''')
replace('if p.Policy=="balance-blue" || p.Policy=="balance-expert" {','if p.Policy=="balance-blue" || p.Policy=="balance-expert" || (p.Policy=="pv-nine" && s.Level<9 && p.Session<=1) {')
replace('if p.Policy=="balance-expert" {t:=','if p.Policy=="balance-expert" || p.Policy=="pv-nine" {t:=')
# Trace raw state after each rendered frame, separately from development CSV.
replace('p.Past[p.Count%49]=s;p.Prev=s;p.CPUCycles=0','''p.Past[p.Count%49]=s;p.Prev=s;p.CPUCycles=0
 if p.PVTrace!=nil {row:=[]string{strconv.Itoa(p.Count)};for _,a:=range []int{0xae,0xaf,0xb0,0xb1,0xb2,0xb3,0xb4,0xb5,0xb6,0xb7,0xb8,0xc4,0xc5,0xc6,0xc7,0xd4,0xd5,0xd6,0xd7,0xd8,0xd9,0xda,0xdb,0xdc,0xdd,0xde,0xdf,0xe0,0xe1,0xe2,0xe3,0xe4,0xf8,0xf9,0xfff5}{row=append(row,strconv.Itoa(p.read(a)))};if e:=p.PVTrace.Write(row);e!=nil{return e}}
''')
# Full result pixel oracle: independently fixed intended design, no sampling from actual ROM.
# 40 cells left-to-right, 4 pixels/cell. Text masks specified as 6 fixed PF bytes per row,
# reviewed from approved AP3 design; dynamic digits independently encoded decimal glyphs.
replace('if v.Out!=nil{_,e:=v.Out.Write(v.Pix);return e};return nil','''if v.P.RenderSamples>0 && v.P.Rendered.Screen==2 && os.Getenv("WT_AP")=="3" {v.pvResult()}
 if v.Out!=nil{_,e:=v.Out.Write(v.Pix);return e};return nil''')
idx=s.index('func(v *Video) checkExplosion()')
s=s[:idx]+'''// Result text design independently frozen for this verification, not extracted from the tested ROM at runtime.
func(v *Video) pvResult(){
 st:=v.P.Rendered
 labels:=map[int][6]int{
 2:{0xc0,0x92,0x1d,0xc0,0xab,0x0d},3:{0x40,0x2b,0x05,0x40,0xaa,0x14},4:{0x40,0xbb,0x0d,0x40,0xab,0x0c},5:{0x40,0xaa,0x05,0x40,0xaa,0x14},6:{0xc0,0xaa,0x1d,0xc0,0x93,0x15},
 11:{0,0x03,0xdd,0xd0,0x38,0},12:{0,0x02,0x44,0x50,0xa0,0},13:{0,0x03,0x45,0xd0,0x30,0},14:{0,0,0x45,0x50,0xa0,0},15:{0,0x03,0xdd,0x50,0xb8,0},
 27:{0,0,0x73,0x70,0xe0,0},28:{0,0,0x15,0x10,0x40,0},29:{0,0,0x33,0x70,0x40,0},30:{0,0,0x15,0x40,0x40,0},31:{0,0,0x73,0x70,0x40,0},
 42:{0,0xee,0x73,0,0x0e,0x07},43:{0,0x84,0x15,0x20,0x08,0x05},44:{0,0xc4,0x33,0,0x0a,0x05},45:{0,0x84,0x15,0x20,0x0a,0x05},46:{0,0x8e,0x75,0,0x0e,0x07},
 }
 font:=[10][5]int{{7,5,5,5,7},{2,6,2,2,7},{6,1,7,4,7},{6,1,3,1,6},{5,5,7,1,1},{7,4,6,1,6},{3,4,7,5,7},{7,1,2,2,2},{7,5,7,5,7},{7,5,7,1,6}}
 rev:=func(x int)int{return (x&4)>>2|(x&2)|(x&1)<<2}
 for row:=0;row<48;row++{bits:=labels[row];col:=0x0e
  if row>=2&&row<=6{col=0x48};if row>=42&&row<=46{col=0x0c}
  n,r:=-1,0;if row>=18&&row<23{n=st.Score;r=row-18;col=0x1e};if row>=34&&row<39{n=st.High;r=row-34;col=0x2e}
  if n>=0{a,b,c,d:=font[n/1000][r],font[n/100%10][r],font[n/10%10][r],font[n%10][r];bits=[6]int{0,0,rev(a)|(rev(b)<<4),rev(c)<<4,d<<5,0}}
  for x:=0;x<160;x++{cell:=x/4;half:=cell/20*3;q:=cell%20;idx,mask:=half,1<<(4+q);if q>=4&&q<12{idx=half+1;mask=1<<(11-q)}else if q>=12{idx=half+2;mask=1<<(q-12)};want:=0;if bits[idx]&mask!=0{want=col}
   for j:=0;j<4;j++{y:=36+4*row+j;k:=y*228+68+x;v.P.PVResultChecks++;got:=-1;if k<len(v.Sig)&&!v.Sig[k].VBlank{got=int(v.Sig[k].Color)&0xfe};if got!=want{v.P.PVResultErrors++;if len(v.P.PVResultWitness)<60{v.P.PVResultWitness=append(v.P.PVResultWitness,fmt.Sprintf("frame %d score %d best %d x %d y %d got %02x want %02x",v.Count,st.Score,st.High,x,y,got,want))}}}
  }
 }
}
''' +s[idx:]
replace('tv.AddFrameTrigger(p)','''tv.AddFrameTrigger(p)
 pvf,e:=os.Create(filepath.Join(out,"pv-state.csv"));check(e);p.PVTrace=csv.NewWriter(pvf);check(p.PVTrace.Write([]string{"frame","state","bank","level","delivered","score_hi","best_lo","best_hi","gate","warn","sfx","timer","risk","crash_x","crash_y","anim","h0","h1","h2","h3","h4","h5","h6","dest","phase","cargo","score_lo","lives","armed","fireprev","flash","clock","kind","deliveryflash","guard","mapped_bank"}))
 pvaf,e:=os.Create(filepath.Join(out,"pv-audio.csv"));check(e);p.PVAudio=csv.NewWriter(pvaf);check(p.PVAudio.Write([]string{"frame","scanline","clock","pc","addr","value","anim","sfx","timer","state","phase","sp"}))
''')
replace('if p.Count>12 {\n   if sp:=int(v.CPU.SP.Value());sp<p.MinSP {p.MinSP=sp}', '''if p.Count>12 {
   if wasReady && v.CPU.LastResult.Final && v.Mem.LastCPUWrite && pcBefore>=sym["AudioTick"] && pcBefore<sym["PositionX"] || wasReady && v.CPU.LastResult.Final && v.Mem.LastCPUWrite && os.Getenv("WT_AP")=="3" && pcBefore>=sym["EffectDispatch"] && pcBefore<sym["EffectDispatch"]+29 {
     addr:=v.Mem.LastCPUAddressMapped
     if addr>=0x15 && addr<=0x1a {c:=tv.GetCoords();vals:=[]int{c.Frame,c.Scanline,c.Clock,int(pcBefore),int(addr),int(v.Mem.LastCPUData),p.read(0xc7),p.read(0xb7),p.read(0xb8),p.read(0xae),p.read(0xdc),int(v.CPU.SP.Value())};row:=[]string{};for _,x:=range vals{row=append(row,strconv.Itoa(x))};check(p.PVAudio.Write(row))}
   }
   if sp:=int(v.CPU.SP.Value());sp<p.MinSP {p.MinSP=sp}''')
replace('csvw.Flush();check(csvw.Error());check(z.Close());check(f.Close())','''csvw.Flush();check(csvw.Error());check(z.Close());check(f.Close());p.PVTrace.Flush();check(p.PVTrace.Error());check(pvf.Close());p.PVAudio.Flush();check(p.PVAudio.Error());check(pvaf.Close())''')
replace('result["clipped_sprite_pixels"]','result["pv_result_pixel_checks"]=p.PVResultChecks;result["pv_result_pixel_errors"]=p.PVResultErrors;result["pv_result_witness"]=p.PVResultWitness;result["clipped_sprite_pixels"]')
# Keep historic oracle status separate; new result oracle analyzed independently from output.
Path(sys.argv[2]).write_text(s)
