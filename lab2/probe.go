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
type State struct { H [7]int; Dest, Phase, Cargo, Score, Lives, Clock, Flash, Crash, Mode, Slots, X int }
type Probe struct {
 V *hardware.VCS
 G Graph
 Out *csv.Writer
 Prev State
 Have bool
 Count, Active, Checks, PhaseErrors, HistoryErrors, EdgeErrors, CargoErrors, MaxCargo, Grows, Shrinks, Deliveries, LongDeliveries, Crashes, HeadCrashes, WagonCrashes, MaxSlots, CopyFrames, FallbackFrames, MinSP int
 LastFrame, MaxCPUCycles, CPUCycles int
 Raster map[int]int
 Branch map[string]int
 Policy string
 Risk bool
 Laps int
 RNG uint32
 Err error
}
func (p *Probe) read(a int) int { b,e:=p.V.Mem.Peek(uint16(a)); if e!=nil {panic(e)}; return int(b) }
func (p *Probe) state() State {
 var s State
 for i:=range s.H {s.H[i]=p.read(0xd4+i)}
 s.Dest=p.read(0xdb);s.Phase=p.read(0xdc);s.Cargo=p.read(0xdd);s.Score=p.read(0xde);s.Lives=p.read(0xdf);s.Clock=p.read(0xe3);s.Flash=p.read(0xe2);s.Crash=p.read(0xe4);s.Mode=p.read(0xe5);s.Slots=p.read(0xef);s.X=p.read(0xf6)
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
  if s.Mode!=0 {p.CopyFrames++} else if s.Cargo>0 {p.FallbackFrames++}
  if s.Cargo>3 || s.Phase>7 || s.Slots>6 || s.Lives>3 || s.Lives<1 {p.CargoErrors++}
  if p.Have {
   prev:=p.Prev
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
  row:=[]string{strconv.Itoa(p.Count),strconv.Itoa(info.TotalScanlines),strconv.Itoa(s.Phase),strconv.Itoa(s.Dest),strconv.Itoa(s.Cargo),strconv.Itoa(s.Score),strconv.Itoa(s.Lives),strconv.Itoa(s.Clock),strconv.Itoa(s.Flash),strconv.Itoa(s.Crash),strconv.Itoa(s.Mode),strconv.Itoa(s.Slots),strconv.Itoa(s.X),strconv.Itoa(p.CPUCycles)}
  for _,v:=range s.H {row=append(row,strconv.Itoa(v))}
  if e:=p.Out.Write(row);e!=nil{return e}
 }
 p.Prev=s;p.CPUCycles=0
 // Frame-latched input: one decision per frame through public peripheral event interface.
 if s.Dest==0x24 && s.Phase==0 {
  p.Laps++
  p.RNG=p.RNG*1664525+1013904223
  p.Risk=(p.Laps%3!=0)
  if p.Policy=="safe" {p.Risk=false}
  if p.Policy=="risk" {p.Risk=true}
  if p.Policy=="stress" {p.Risk=(p.RNG>>31)!=0}
 }
 down:=s.Dest==0x24 || s.Dest==0x2a || (p.Risk && s.Dest==0x58)
 if p.Policy=="stress" && s.Dest==0x2a && (p.RNG&4)!=0 {down=false}
 ev:=ports.Up
 if down {ev=ports.Down}
 _,e:=p.V.Input.HandleInputEvent(ports.InputEvent{Port:plugging.PortLeft,Ev:ev,D:ports.DataStickSet})
 return e
}
func check(e error){if e!=nil{panic(e)}}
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
 check(csvw.Write([]string{"frame","scanlines","phase","dest","cargo","score","lives","clock","flash","crash_kind","render_mode","slots","head_x","instruction_cycles","h0","h1","h2","h3","h4","h5","h6"}))
 p:=&Probe{V:v,G:g,Out:csvw,Raster:map[int]int{},Branch:map[string]int{},Policy:policy,MinSP:255,RNG:20261129}
 tv.AddFrameTrigger(p)
 target:=tv.GetCoords().Frame+n+12
 for tv.GetCoords().Frame<target {
  wasReady:=v.CPU.RdyFlg
  check(v.Step(nil))
  if v.CPU.Jammed {panic("CPU JAM")}
  if p.Count>12 {
   if sp:=int(v.CPU.SP.Value());sp<p.MinSP {p.MinSP=sp}
   if wasReady && v.CPU.LastResult.Final {p.CPUCycles+=v.CPU.LastResult.Cycles}
  }
 }
 csvw.Flush();check(csvw.Error());check(z.Close());check(f.Close())
 result:=map[string]any{"rom_sha256":fmt.Sprintf("%x",sha256.Sum256(b)),"policy":policy,"requested_active_frames":n,"active_frames":p.Active,"raster_histogram":p.Raster,"temporal_checks":p.Checks,"phase_errors":p.PhaseErrors,"history_errors":p.HistoryErrors,"edge_errors":p.EdgeErrors,"state_errors":p.CargoErrors,"max_cargo":p.MaxCargo,"growth_events":p.Grows,"shrink_events":p.Shrinks,"deliveries_score_increase":p.Deliveries,"three_wagon_deliveries":p.LongDeliveries,"crashes":p.Crashes,"head_crashes":p.HeadCrashes,"wagon_crashes":p.WagonCrashes,"branches":p.Branch,"copy_frames":p.CopyFrames,"fallback_frames":p.FallbackFrames,"max_dynamic_slots":p.MaxSlots,"min_sp":p.MinSP,"max_completed_instruction_cycles":p.MaxCPUCycles}
 j,e:=json.MarshalIndent(result,"","  ");check(e);check(os.WriteFile(filepath.Join(out,policy+".json"),j,0644));fmt.Println(string(j))
 if p.Active!=n || p.PhaseErrors+p.HistoryErrors+p.EdgeErrors+p.CargoErrors!=0 || p.MinSP<250 {os.Exit(2)}
}
