from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
def repl(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
# Observer-only changes. No gameplay oracle is removed or relaxed.
repl(' InputTrace []byte',' InputTrace []byte\n Replay []byte\n TimerTrace *csv.Writer\n AudioAll *csv.Writer')
repl('reset:=p.Count==12000','''reset:=os.Getenv("WT_RESET")=="1" && p.Count==12000
 if p.Replay!=nil {
  i:=len(p.InputTrace);if i>=len(p.Replay){panic("input trace exhausted")}
  code:=p.Replay[i];if code&1!=0{ev=ports.Down}else{ev=ports.Up};fire=code&2!=0;reset=code&4!=0
 }''')
repl(' tv.AddFrameTrigger(p)',''' if path:=os.Getenv("WT_REPLAY");path!=""{p.Replay,e=os.ReadFile(path);check(e)}
 tv.AddFrameTrigger(p)''')
repl(' var audio *Audio',''' tf,e:=os.Create(filepath.Join(out,"timer-phase.csv"));check(e);p.TimerTrace=csv.NewWriter(tf);check(p.TimerTrace.Write([]string{"frame","site","scanline","clock","intim","sp","guard","bank","phase","sfx","sfx_timer"}))
 aw,e:=os.Create(filepath.Join(out,"all-audio-writes.csv"));check(e);p.AudioAll=csv.NewWriter(aw);check(p.AudioAll.Write([]string{"frame","scanline","clock","pc","addr","value","anim","sfx","timer","state","phase","sp"}))
 var audio *Audio''')
repl(' af,e:=os.Create(os.Getenv("WT_AUDIO"));check(e);defer af.Close();audio=&Audio{Out:bufio.NewWriter(af)};tv.AddAudioMixer(audio)\n }else{tv.AddPixelRenderer(&Video{Pix:make([]byte,160*224*3),P:p})}', ''' }else{tv.AddPixelRenderer(&Video{Pix:make([]byte,160*224*3),P:p})}
 if os.Getenv("WT_AUDIO")!=""{af,e:=os.Create(os.Getenv("WT_AUDIO"));check(e);defer af.Close();audio=&Audio{Out:bufio.NewWriter(af)};tv.AddAudioMixer(audio)}''')
# Record actual timer phase at first WaitBlank, WaitOver and entry of Update/HUD/AudioTick.
repl(' blankSeen,overSeen:=-1,-1',' blankSeen,overSeen:=-1,-1\n timerSeen:=map[string]int{}')
repl('   pc:=uint64(v.CPU.PC.Value())','''   pc:=uint64(v.CPU.PC.Value())
   if wasReady {
    for _,site:=range []string{"WaitBlank","WaitOver","Update","HudFast","MakeHud","AudioTick"} {
     if loc,ok:=sym[site];ok && pc==loc && timerSeen[site]!=p.Count {
      c:=tv.GetCoords();vals:=[]int{c.Frame,c.Scanline,c.Clock,p.read(0x284),int(v.CPU.SP.Value()),p.read(0xf9),p.read(0xfff5),p.read(0xdc),p.read(0xb7),p.read(0xb8)}
      row:=[]string{strconv.Itoa(vals[0]),site};for _,x:=range vals[1:]{row=append(row,strconv.Itoa(x))};check(p.TimerTrace.Write(row));timerSeen[site]=p.Count
     }
    }
   }''')
repl('  if v.CPU.Jammed {panic("CPU JAM")}','''  if p.Count>12 && wasReady && v.CPU.LastResult.Final && v.Mem.LastCPUWrite {
   addr:=v.Mem.LastCPUAddressMapped
   if addr>=0x15 && addr<=0x1a {c:=tv.GetCoords();vals:=[]int{c.Frame,c.Scanline,c.Clock,int(pcBefore),int(addr),int(v.Mem.LastCPUData),p.read(0xc7),p.read(0xb7),p.read(0xb8),p.read(0xae),p.read(0xdc),int(v.CPU.SP.Value())};row:=[]string{};for _,x:=range vals{row=append(row,strconv.Itoa(x))};check(p.AudioAll.Write(row))}
  }
  if v.CPU.Jammed {panic("CPU JAM")}''')
repl(' tracePath:=filepath.Join(out,policy+".inputs.bin")',''' p.TimerTrace.Flush();check(p.TimerTrace.Error());check(tf.Close());p.AudioAll.Flush();check(p.AudioAll.Error());check(aw.Close())
 if p.Replay!=nil && len(p.Replay)!=len(p.InputTrace){panic("input trace length mismatch")}
 tracePath:=filepath.Join(out,policy+".inputs.bin")''')
# Capture RGB frame hashes for every profile, even when raw video is not saved.
repl('type Video struct{ Out *os.File;','type Video struct{ Hash *csv.Writer; Out *os.File;')
repl(' if v.Out!=nil{_,e:=v.Out.Write(v.Pix);return e};return nil',' if v.Hash!=nil{check(v.Hash.Write([]string{strconv.Itoa(v.Count),fmt.Sprintf("%x",sha256.Sum256(v.Pix))}))}\n if v.Out!=nil{_,e:=v.Out.Write(v.Pix);return e};return nil')
repl(' if v.Out==nil{return nil}',' if v.Out==nil && v.Hash==nil{return nil}')
repl(' var audio *Audio',' hf,e:=os.Create(filepath.Join(out,"rgb-sha256.csv"));check(e);hashw:=csv.NewWriter(hf);check(hashw.Write([]string{"frame","sha256"}))\n var audio *Audio')
repl('&Video{Out:vf,Pix:', '&Video{Hash:hashw,Out:vf,Pix:')
repl('&Video{Pix:', '&Video{Hash:hashw,Pix:')
repl(' p.TimerTrace.Flush();',' hashw.Flush();check(hashw.Error());check(hf.Close());p.TimerTrace.Flush();')
p.write_text(s)
