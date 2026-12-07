from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
def replace(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
replace('p.Count++\n s:=p.state()','p.Count++\n s:=p.state()\n didReset:=len(p.InputTrace)>0 && p.InputTrace[len(p.InputTrace)-1]&4!=0')
replace('if p.Have {\n   if s.High','if didReset {if s.Screen!=0 || s.Score!=0 || s.Lives!=3 || s.Level!=1 || s.Cargo!=0 || s.Delivered!=0 || s.High!=prev.High {p.ScoreErrors++};p.BoardAge=0}\n  if p.Have && !didReset {\n   if s.High')
replace('_,e:=p.V.Input.HandleInputEvent(ports.InputEvent{Port:plugging.PortLeft,Ev:ev,D:ports.DataStickSet})','reset:=p.Count==12000\n _,e:=p.V.Input.HandleInputEvent(ports.InputEvent{Port:plugging.PortPanel,Ev:ports.PanelReset,D:reset});if e!=nil{return e};if reset{fire=false}\n _,e=p.V.Input.HandleInputEvent(ports.InputEvent{Port:plugging.PortLeft,Ev:ev,D:ports.DataStickSet})')
replace('if fire{code|=2};p.InputTrace=append','if fire{code|=2};if reset{code|=4};p.InputTrace=append')
replace('blankSeen,overSeen:=-1,-1','blankSeen,overSeen:=-1,-1\n windows:=map[string][]int{}')
# Aggregate real TIA writes only for visible-kernel instruction range.
replace('check(v.Step(nil))\n  if v.CPU.Jammed','check(v.Step(nil))\n  if p.Count>12 && wasReady && v.CPU.LastResult.Final && v.Mem.LastCPUWrite && pcBefore>=0xf0c6 && pcBefore<sym["VisibleEnd"] {addr:=v.Mem.LastCPUAddressMapped;if addr==2 || addr==6 || addr==7 || addr==8 || addr==13 || addr==14 || addr==15 || addr==27 || addr==28 || addr==29 || addr==30 {c:=tv.GetCoords();key:=fmt.Sprintf("%d/%04x/%02x",p.Rendered.Bank,pcBefore,addr);a,ok:=windows[key];if !ok{windows[key]=[]int{1,c.Clock,c.Clock,c.Scanline,c.Scanline}}else{a[0]++;if c.Clock<a[1]{a[1]=c.Clock};if c.Clock>a[2]{a[2]=c.Clock};if c.Scanline<a[3]{a[3]=c.Scanline};if c.Scanline>a[4]{a[4]=c.Scanline}}}}\n  if v.CPU.Jammed')
replace('inputHash:=sha256.Sum256(p.InputTrace)','inputHash:=sha256.Sum256(p.InputTrace)\n timing,e:=json.MarshalIndent(windows,"","  ");check(e);check(os.WriteFile(filepath.Join(out,"tia_write_windows.json"),timing,0644))')
p.write_text(s)
