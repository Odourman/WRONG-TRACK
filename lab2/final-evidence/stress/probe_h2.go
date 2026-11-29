package main
import (
 "os"
 "fmt"
 "encoding/json"
 "encoding/csv"
 "compress/gzip"
 "strconv"
 "crypto/sha256"
 "path/filepath"
 "strings"
 "github.com/jetsetilly/gopher2600/hardware/television/signal"
 "github.com/jetsetilly/gopher2600/hardware/television/specification"
 "github.com/jetsetilly/gopher2600/hardware"
 "github.com/jetsetilly/gopher2600/hardware/television"
 "github.com/jetsetilly/gopher2600/hardware/television/frameinfo"
 "github.com/jetsetilly/gopher2600/cartridgeloader"
 "github.com/jetsetilly/gopher2600/environment"
 "github.com/jetsetilly/gopher2600/hardware/riot/ports"
 "github.com/jetsetilly/gopher2600/hardware/riot/ports/plugging"
 "github.com/jetsetilly/gopher2600/hardware/peripherals/controllers"
)
type Graph struct { Next []int; Alt []int }
type State struct { H [7]int; Dest, Phase, Cargo, Score, Lives, Clock, Flash, Crash, Mode, Slots, X, CarX, G0Ptr, G1Ptr, M0X, M1X, M0Ptr, M1Ptr int }
type Probe struct {
 V *hardware.VCS
 G Graph
 Out *csv.Writer
 Prev State
 Have bool
 Count, Active, Checks, PhaseErrors, HistoryErrors, EdgeErrors, CargoErrors, MaxCargo, Grows, Shrinks, Deliveries, LongDeliveries, Crashes, HeadCrashes, WagonCrashes, MaxSlots, CopyFrames, FallbackFrames, IndividualFrames, MinSP, PositionChecks, PositionErrors int
 LastFrame, MaxCPUCycles, CPUCycles int
 MinBlankTimer, MinOverTimer, BlankSamples, OverSamples int
 Raster map[int]int
 Branch map[string]int
 Policy string
 Risk, FirstTurn, ThirdTurn, Late bool
 Past [49]State
 Rendered State
 RenderSamples int
 PixelChecks, PixelErrors, PixelFrames int
 PixelOffset map[string]int
 VBlankTop map[int]int
 DelayChecks, DelayErrors, CollisionChecks, CollisionErrors, DeliveryChecks, DeliveryErrors, LateFrames, AllDeliveries, SafeDeliveries, RiskDeliveries, AllLongDeliveries int
 Laps int
 RNG uint32
 Err error
}
func (p *Probe) read(a int) int { b,e:=p.V.Mem.Peek(uint16(a)); if e!=nil {panic(e)}; return int(b) }
func (p *Probe) state() State {
 var s State
 for i:=range s.H {s.H[i]=p.read(0xd4+i)}
 s.Dest=p.read(0xdb);s.Phase=p.read(0xdc);s.Cargo=p.read(0xdd);s.Score=p.read(0xde);s.Lives=p.read(0xdf);s.Clock=p.read(0xe3);s.Flash=p.read(0xe2);s.Crash=p.read(0xe4);s.Mode=p.read(0xe5);s.Slots=p.read(0xef);s.X=p.read(0xf6);s.CarX=p.read(0xf7);s.G0Ptr=p.read(0xe6);s.G1Ptr=p.read(0xe8);s.M0X=p.read(0x8c);s.M1X=p.read(0x8d);s.M0Ptr=p.read(0x86);s.M1Ptr=p.read(0x88)
 return s
}
func (p *Probe) NewFrame(info frameinfo.Current) error {
 p.Count++
 s:=p.state()
 if p.Count>12 {
  p.Active++;p.Raster[info.TotalScanlines]++
  if p.CPUCycles>p.MaxCPUCycles {p.MaxCPUCycles=p.CPUCycles}
  if s.Cargo>p.MaxCargo {p.MaxCargo=s.Cargo}
  if s.Slots>p.MaxSlots {p.MaxSlots=s.Slots}
  if s.Cargo>3 || s.Phase>7 || s.Slots!=0 || s.Lives>3 || s.Lives<1 {p.CargoErrors++}
  if p.Have {
   prev:=p.Prev
   p.verifyEvents(prev,s)
   if s.Phase!=(prev.Phase+1)%8 {p.PhaseErrors++}
   if s.Phase==0 {
    if s.H[0]!=prev.Dest {p.HistoryErrors++}
    p.Checks++
    for i:=1;i<7;i++ {p.Checks++;if s.H[i]!=prev.H[i-1] {p.HistoryErrors++}}
    a,b:=prev.H[0],s.H[0]
    if a>=len(p.G.Next) || (p.G.Next[a]!=b && p.G.Alt[a]!=b) {p.EdgeErrors++}
    if a<len(p.G.Alt) && p.G.Alt[a]!=255 {p.Branch[fmt.Sprintf("%02x>%02x",a,b)]++}
   } else {
    for i:=0;i<7;i++ {p.Checks++;if s.H[i]!=prev.H[i] {p.HistoryErrors++}}
    if s.Dest!=prev.Dest {p.HistoryErrors++}
   }
   if s.Cargo>prev.Cargo {p.Grows++}
   if s.Cargo<prev.Cargo {p.Shrinks++}
   if s.Score>prev.Score {p.Deliveries++;if s.Score-prev.Score==9 && prev.Cargo==3 {p.LongDeliveries++}}
   if s.Flash==24 && prev.Flash!=24 {p.Crashes++;if s.Crash==1 {p.HeadCrashes++}else if s.Crash>1 {p.WagonCrashes++}}
  }
  p.Have=true
  s.Mode=p.Rendered.Mode;s.X=p.Rendered.X;s.CarX=p.Rendered.CarX;s.M0X=p.Rendered.M0X;s.M1X=p.Rendered.M1X;s.G0Ptr=p.Rendered.G0Ptr;s.G1Ptr=p.Rendered.G1Ptr;s.M0Ptr=p.Rendered.M0Ptr;s.M1Ptr=p.Rendered.M1Ptr
  row:=[]string{strconv.Itoa(p.Count),strconv.Itoa(info.TotalScanlines),strconv.Itoa(s.Phase),strconv.Itoa(s.Dest),strconv.Itoa(s.Cargo),strconv.Itoa(s.Score),strconv.Itoa(s.Lives),strconv.Itoa(s.Clock),strconv.Itoa(s.Flash),strconv.Itoa(s.Crash),strconv.Itoa(s.Mode),strconv.Itoa(s.Slots),strconv.Itoa(s.X),strconv.Itoa(p.CPUCycles),strconv.Itoa(s.CarX),strconv.Itoa(s.M0X),strconv.Itoa(s.M1X),strconv.Itoa(s.G0Ptr),strconv.Itoa(s.G1Ptr),strconv.Itoa(s.M0Ptr),strconv.Itoa(s.M1Ptr)}
  for _,v:=range s.H {row=append(row,strconv.Itoa(v))}
  if e:=p.Out.Write(row);e!=nil{return e}
 }
 if p.Count>60 {
  for i:=1;i<=s.Cargo;i++{
   old:=p.Past[(p.Count-16*i)%49]
   x,y:=coord(s,2*i);X,Y:=coord(old,0)
   p.DelayChecks+=2;if x!=X{p.DelayErrors++};if y!=Y{p.DelayErrors++}
  }
 }
 p.Past[p.Count%49]=s
 p.Prev=s;p.CPUCycles=0
 // Frame-latched input: one decision per frame through public peripheral event interface.
 if s.Dest==0x24 && s.Phase==0 {
  p.Laps++
  p.RNG=p.RNG*1664525+1013904223
  p.Risk=(p.Laps%3!=0)
  p.FirstTurn=true;p.ThirdTurn=true;p.Late=false
  if p.Policy=="stress" {
   p.Risk=(p.RNG>>31)!=0
   p.FirstTurn=(p.RNG&3)!=0
   p.ThirdTurn=(p.RNG&8)!=0
   p.Late=!p.FirstTurn && (p.RNG&16)!=0
  } else {
   if p.Laps%6==3 {p.FirstTurn=false;p.ThirdTurn=true;p.Late=true}
   if p.Laps%6==4 {p.FirstTurn=false;p.ThirdTurn=false}
  }
 }
 down:=(s.Dest==0x24 && p.FirstTurn) || (s.Dest==0x2a && p.ThirdTurn) || (p.Risk && s.Dest==0x58)
 if p.Late && s.H[0]==0x24 && s.Dest==0x25 && s.Phase>=1 {down=true;p.LateFrames++}
 ev:=ports.Up
 if down {ev=ports.Down}
 _,e:=p.V.Input.HandleInputEvent(ports.InputEvent{Port:plugging.PortLeft,Ev:ev,D:ports.DataStickSet})
 return e
}
func coord(s State,i int)(int,int){
 a:=s.H[i];b:=s.Dest;if i>0{b=s.H[i-1]}
 x:=4+8*(a&15);y:=4*(a>>4)-1
 switch b-a{case 1:x+=s.Phase;case -1:x-=s.Phase;case 16:y+=s.Phase/2;case -16:y-=s.Phase/2}
 return x,y
}
func mask(cell int)(int,int){
 h:=0;if cell>=20{h=3};q:=cell%20
 if q<4{return h,1<<(4+q)};if q<12{return h+1,1<<(11-q)};return h+2,1<<(q-12)
}
func(p *Probe) verifyRender(prev,s State){
 x,y:=coord(prev,0);p.PositionChecks+=2
 if s.X!=x{p.PositionErrors++};if s.G0Ptr!=48-y{p.PositionErrors++}
 straight:=prev.Cargo>0 && (prev.Dest-prev.H[0]==1 || prev.Dest-prev.H[0]==-1)
 for i:=1;i<=2*prev.Cargo && straight;i++{straight=prev.H[i-1]-prev.H[i]==prev.Dest-prev.H[0]}
 want:=0;if straight{want=prev.Cargo}else if prev.Cargo>0{want=128}
 p.PositionChecks++;if s.Mode!=want{p.PositionErrors++}
 if straight{
  i:=2;if prev.Dest-prev.H[0]==1{i=2*prev.Cargo}
  x,y=coord(prev,i);p.PositionChecks+=2
  if s.CarX!=x{p.PositionErrors++};if s.G1Ptr!=48-y{p.PositionErrors++}
 }else if prev.Cargo>0{
  x,y=coord(prev,2);p.PositionChecks+=2
  if s.CarX!=x{p.PositionErrors++};if s.G1Ptr!=48-y{p.PositionErrors++}
  if prev.Cargo>=2{x,y=coord(prev,4);p.PositionChecks+=2;if s.M0X!=x{p.PositionErrors++};if s.M0Ptr!=48-y{p.PositionErrors++}}
  if prev.Cargo>=3{x,y=coord(prev,6);p.PositionChecks+=2;if s.M1X!=x{p.PositionErrors++};if s.M1Ptr!=48-y{p.PositionErrors++}}
 }else{p.PositionChecks++;if s.G1Ptr!=0{p.PositionErrors++}}
 if straight || prev.Cargo<2 {p.PositionChecks++;if s.M0Ptr!=0{p.PositionErrors++}}
 if straight || prev.Cargo<3 {p.PositionChecks++;if s.M1Ptr!=0{p.PositionErrors++}}
}
func(p *Probe) verifyEvents(prev,s State){
 if s.Flash==24 && prev.Flash!=24{
  p.CollisionChecks++
  i:=2*(s.Crash-1)
  valid:=i>=0 && i<7 && (s.H[i]==0x2c || (s.H[i]==0x8a && s.Clock&127>=112))
  life:=prev.Lives-1;if life==0{life=3}
  if !valid || s.Cargo!=0 || s.Lives!=life{p.CollisionErrors++}
  return
 }
 if s.Phase==0 && (s.H[0]==0x5d || s.H[0]==0x8e) && prev.Cargo>0{
  p.DeliveryChecks++;p.AllDeliveries++
  if s.H[0]==0x5d{p.SafeDeliveries++}else{p.RiskDeliveries++}
  if prev.Cargo==3{p.AllLongDeliveries++}
  score:=prev.Score+prev.Cargo*prev.Cargo;if score>255{score=255}
  if s.Cargo!=0 || s.Score!=score{p.DeliveryErrors++}
 }
}
func check(e error){if e!=nil{panic(e)}}
type Video struct{ Out *os.File; Pix []byte; Count int; P *Probe; Sig []signal.SignalAttributes }
func(v *Video) NewFrame(info frameinfo.Current) error{
 v.Count++
 if v.Count<=12{return nil}
 v.P.VBlankTop[info.VBLANKtop]++
 if v.P.RenderSamples>0 {
  v.P.PixelFrames++
  v.checkPixels()
 }
 if v.Out!=nil{_,e:=v.Out.Write(v.Pix);return e};return nil
}
func(v *Video) NewScanline(i int)error{return nil}
func(v *Video) Reset(){clear(v.Pix)}
func(v *Video) EndRendering()error{return nil}
func(v *Video) SetPixels(sig []signal.SignalAttributes,last int)error{
 v.Sig=sig
 if v.Out==nil{return nil}
 for y:=0;y<224;y++{for x:=0;x<160;x++{
   i:=(y+24)*228+x+68; j:=(y*160+x)*3
   if i>=len(sig)||sig[i].Index==signal.NoSignal||sig[i].VBlank{v.Pix[j]=0;v.Pix[j+1]=0;v.Pix[j+2]=0;continue}
   c:=specification.SpecNTSC.GetColor(sig[i].Color);v.Pix[j]=c.R;v.Pix[j+1]=c.G;v.Pix[j+2]=c.B
 }}
 return nil
}
func(v *Video) checkPixels(){
 s:=v.P.Rendered
 // Expected masks and color-clock locations; sample only lit mask pixels.
 // Count exact alignment plus small offset search diagnostic; no offset search is used for PASS.
 type Obj struct {X,Y int; Color signal.ColorSignal; Shape []int; Delay int; Name string}
 var objs []Obj
 x,y:=coord(s,0);objs=append(objs,Obj{x,y,0x1e,[]int{0x30,0xfe,0xaa},0,"P0"})
 for i:=1;i<=s.Cargo;i++{
  x,y=coord(s,i*2)
  if s.Mode>0 && s.Mode<128 || i==1 {objs=append(objs,Obj{x,y,0xc8,[]int{0x7e,0x7e,0x42},0,"P1"})}else{
   color:=signal.ColorSignal(0x1e);name:="M0";if i==3{color=0xc8;name="M1"}
   objs=append(objs,Obj{x,y,color,[]int{255,255},1,name})
  }
 }
 for _,o:=range objs {
  hits:=func(dx,dy int)(int,int){
   n,m:=0,0
   for row,mask:=range o.Shape {for j:=0;j<4;j++{for bit:=0;bit<8;bit++{
    if mask&(128>>bit)==0{continue}
    xx,yy:=o.X+dx+bit,36+4*(o.Y+row)+o.Delay+j+dy
    k:=yy*228+68+xx
    n++
    if xx>=0&&xx<160&&k>=0&&k<len(v.Sig)&&!v.Sig[k].VBlank&&v.Sig[k].Color==o.Color{m++}
   }}}
   return n,m
  }
  // Only exact mask equality at the fixed expected origin and X counts as matched.
  n,m:=hits(0,0);v.P.PixelChecks+=n;v.P.PixelErrors+=n-m
  // Diagnostic best offset for each object's raw TIA color mask, computed only on directed trace.
  best,bx,by:=-1,0,0
  for dy:=-2;dy<=2;dy++{for dx:=-5;dx<=5;dx++{_,q:=hits(dx,dy);if q>best || (q==best && dx==0&&dy==0){best=q;bx=dx;by=dy}}}
  v.P.PixelOffset[fmt.Sprintf("%s:%d,%d",o.Name,bx,by)]++
 }
}
func main(){
 rom,graph,out,policy:=os.Args[1],os.Args[2],os.Args[3],os.Args[4]
 n,e:=strconv.Atoi(os.Args[5]);check(e)
 b,e:=os.ReadFile(rom);check(e);if len(b)!=16384{panic("wrong ROM size")}
 var g Graph;d,e:=os.ReadFile(graph);check(e);check(json.Unmarshal(d,&g))
 tv,e:=television.NewTelevision("NTSC");check(e);defer tv.End();tv.SetFPSLimit(false)
 v,e:=hardware.NewVCS(environment.MainEmulation,tv,nil,nil);check(e);defer v.End();v.Env.Normalise()
 ld,e:=cartridgeloader.NewLoaderFromFilename(rom,"F6","AUTO",nil);check(e);defer ld.Close()
 check(v.AttachCartridge(ld,nil));check(v.RIOT.Ports.Plug(plugging.PortLeft,controllers.NewStick))
 check(os.MkdirAll(out,0755))
 f,e:=os.Create(filepath.Join(out,policy+".csv.gz"));check(e);z:=gzip.NewWriter(f);csvw:=csv.NewWriter(z)
 check(csvw.Write([]string{"frame","scanlines","phase","dest","cargo","score","lives","clock","flash","crash_kind","render_mode","slots","head_x","instruction_cycles","car_x","m0_x","m1_x","g0_ptr","g1_ptr","m0_ptr","m1_ptr","h0","h1","h2","h3","h4","h5","h6"}))
 p:=&Probe{V:v,G:g,Out:csvw,Raster:map[int]int{},Branch:map[string]int{},Policy:policy,MinSP:255,MinBlankTimer:255,MinOverTimer:255,RNG:20261129,PixelOffset:map[string]int{},VBlankTop:map[int]int{}}
 tv.AddFrameTrigger(p)
 if os.Getenv("WT_VIDEO")!="" {vf,e:=os.Create(os.Getenv("WT_VIDEO"));check(e);defer vf.Close();tv.AddPixelRenderer(&Video{Out:vf,Pix:make([]byte,160*224*3),P:p})}
 sym:=map[string]uint64{}
 st,e:=os.ReadFile(filepath.Join(out,"hybrid.sym"));check(e)
 for _,l:=range strings.Split(string(st),"\n"){f:=strings.Fields(l);if len(f)>=2{if val,e:=strconv.ParseUint(f[1],16,16);e==nil{sym[f[0]]=val}}}
 target:=tv.GetCoords().Frame+n+12
 blankSeen,overSeen:=-1,-1
 for tv.GetCoords().Frame<target {
  wasReady:=v.CPU.RdyFlg
  if p.Count>12 {
   pc:=uint64(v.CPU.PC.Value())
   if pc==sym["WaitBlank"] && blankSeen!=p.Count {
    cur:=p.state();p.Rendered=cur;p.RenderSamples++;p.verifyRender(cur,cur)
    if cur.Mode>0 && cur.Mode<128 {p.CopyFrames++} else if cur.Mode==128 {p.IndividualFrames++;if cur.Cargo>1 {p.FallbackFrames++}}
    val,e:=v.Mem.Peek(0x284);check(e);if int(val)<p.MinBlankTimer{p.MinBlankTimer=int(val)};p.BlankSamples++;blankSeen=p.Count
   }
   if pc==sym["WaitOver"] && overSeen!=p.Count {
    val,e:=v.Mem.Peek(0x284);check(e);if int(val)<p.MinOverTimer{p.MinOverTimer=int(val)};p.OverSamples++;overSeen=p.Count
   }
  }
  check(v.Step(nil))
  if v.CPU.Jammed {panic("CPU JAM")}
  if p.Count>12 {
   if sp:=int(v.CPU.SP.Value());sp<p.MinSP {p.MinSP=sp}
   if wasReady && v.CPU.LastResult.Final {p.CPUCycles+=v.CPU.LastResult.Cycles}
  }
 }
 csvw.Flush();check(csvw.Error());check(z.Close());check(f.Close())
 result:=map[string]any{"rom_sha256":fmt.Sprintf("%x",sha256.Sum256(b)),"policy":policy,"requested_active_frames":n,"active_frames":p.Active,"raster_histogram":p.Raster,"temporal_checks":p.Checks,"phase_errors":p.PhaseErrors,"history_errors":p.HistoryErrors,"edge_errors":p.EdgeErrors,"state_errors":p.CargoErrors,"max_cargo":p.MaxCargo,"growth_events":p.Grows,"shrink_events":p.Shrinks,"deliveries_score_increase":p.Deliveries,"three_wagon_deliveries":p.LongDeliveries,"crashes":p.Crashes,"head_crashes":p.HeadCrashes,"wagon_crashes":p.WagonCrashes,"branches":p.Branch,"copy_frames":p.CopyFrames,"fallback_frames":p.FallbackFrames,"individual_frames":p.IndividualFrames,"position_checks":p.PositionChecks,"position_errors":p.PositionErrors,"render_samples":p.RenderSamples,"pixel_frames":p.PixelFrames,"pixel_checks":p.PixelChecks,"pixel_errors":p.PixelErrors,"pixel_best_offset_histogram":p.PixelOffset,"vblank_top_histogram":p.VBlankTop,"delay_checks":p.DelayChecks,"delay_errors":p.DelayErrors,"collision_checks":p.CollisionChecks,"collision_errors":p.CollisionErrors,"delivery_checks":p.DeliveryChecks,"delivery_errors":p.DeliveryErrors,"all_deliveries":p.AllDeliveries,"safe_deliveries":p.SafeDeliveries,"risk_deliveries":p.RiskDeliveries,"all_three_wagon_deliveries":p.AllLongDeliveries,"late_switch_input_frames":p.LateFrames,"max_dynamic_slots":p.MaxSlots,"min_sp":p.MinSP,"min_blank_timer":p.MinBlankTimer,"min_overscan_timer":p.MinOverTimer,"blank_timer_samples":p.BlankSamples,"overscan_timer_samples":p.OverSamples,"max_completed_instruction_cycles":p.MaxCPUCycles}
 j,e:=json.MarshalIndent(result,"","  ");check(e);check(os.WriteFile(filepath.Join(out,policy+".json"),j,0644));fmt.Println(string(j))
 if p.Active!=n || p.PhaseErrors+p.HistoryErrors+p.EdgeErrors+p.CargoErrors+p.PositionErrors+p.DelayErrors+p.CollisionErrors+p.DeliveryErrors!=0 || p.MinSP<250 || p.Raster[262]!=p.Active || p.PixelErrors!=0 {os.Exit(2)}
}
