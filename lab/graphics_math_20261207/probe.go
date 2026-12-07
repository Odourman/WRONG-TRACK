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
 "bufio"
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
type Graph struct { Next []int; Alt []int; A,B,C int }
type TIAWriteEvent struct {
 Register uint16 `json:"register"`
 Value uint8 `json:"value"`
 InstructionPC uint16 `json:"instruction_pc"`
 InstructionCycles int `json:"instruction_cycles"`
 Frame int `json:"frame"`
 Scanline int `json:"scanline"`
 Clock int `json:"clock_after_write"`
}
var boundaryTIARegisters = map[uint16]bool{0x1b:true,0x1c:true,0x1d:true,0x1e:true,0x0d:true,0x0e:true,0x0f:true}
type State struct { H [7]int; Dest, Phase, Cargo, Score, Lives, Clock, Flash, Crash, Mode, Slots, X, CarX, G0Ptr, G1Ptr, M0X, M1X, M0Ptr, M1Ptr, Screen, Bank, Level, Delivered, High, Gate, HeadDir, HeadWide, Anim, CrashX, CrashY int }
type Probe struct {
 V *hardware.VCS
 G []Graph
 Out *csv.Writer
 Prev State
 Have bool
 PauseFrames, PauseErrors, CrashOriginChecks, CrashOriginErrors, ResultChecks, ResultErrors, ExplosionFrames, ExplosionPixels, ExplosionErrors int
 ExplosionA, ExplosionB [4]int
 Count, Active, Checks, PhaseErrors, HistoryErrors, EdgeErrors, CargoErrors, MaxCargo, Grows, Shrinks, Deliveries, LongDeliveries, Crashes, HeadCrashes, WagonCrashes, MaxSlots, CopyFrames, FallbackFrames, IndividualFrames, MinSP, PositionChecks, PositionErrors int
 SurvivalFrames, SurvivalRuns, RunFrames, MaxSurvivalFrames int
 LastFrame, MaxCPUCycles, CPUCycles int
 MinBlankTimer, MinOverTimer, BlankSamples, OverSamples int
 BoundaryWrites []TIAWriteEvent
 ClippedSpritePixels, ClippedSpriteFrames int
 ClippedSpriteObjects map[string]int
 Sprite0, Sprite0V, Sprite1, SpriteM [4][]int
 Raster map[int]int
 Branch map[string]int
 Policy string
 Risk, FirstTurn, ThirdTurn, Late bool
 Past [49]State
 Rendered State
 RenderSamples int
 PixelChecks, PixelErrors, PixelFrames int
 PixelOffset map[string]int
 Shape0Base, Shape0VBase, Shape1Base, ShapeMBase [4]int
 InputTrace []byte
 Level9Resets int
 VBlankTop map[int]int
 DelayChecks, DelayErrors, CollisionChecks, CollisionErrors, DeliveryChecks, DeliveryErrors, LateFrames, AllDeliveries, SafeDeliveries, RiskDeliveries, AllLongDeliveries int
 Laps int
 Session, BoardAge, ScreenAge, ScreenFrames, Starts, GameOvers, LevelChanges, BankChecks, BankErrors, GuardErrors, ScoreErrors, ExpectedCollisionChecks, ExpectedCollisionErrors, HudChecks, HudErrors, PickupChecks, PickupErrors, GhostPixels, GhostErrors int
 AllRaster, Boards, Levels map[int]int
 PriorScreen int
 MaxScore int
 RNG uint32
 Err error
}
func (p *Probe) read(a int) int { b,e:=p.V.Mem.Peek(uint16(a)); if e!=nil {panic(e)}; return int(b) }
func bcd(x int)int{return 10*(x>>4)+(x&15)}
func (p *Probe) state() State {
 var s State
 for i:=range s.H {s.H[i]=p.read(0xd4+i)}
 s.Dest=p.read(0xdb);s.Phase=p.read(0xdc);s.Cargo=p.read(0xdd);s.Score=100*bcd(p.read(0xb2))+bcd(p.read(0xde));s.High=100*bcd(p.read(0xb4))+bcd(p.read(0xb3));s.Screen=p.read(0xae);s.Bank=p.read(0xaf);s.Level=p.read(0xb0);s.Delivered=p.read(0xb1);s.Gate=p.read(0xb5);s.HeadDir=p.read(0xbd);s.HeadWide=p.read(0xc3);s.Lives=p.read(0xdf);s.Clock=p.read(0xe3);s.Flash=p.read(0xe2);s.Crash=p.read(0xe4);s.Mode=p.read(0xe5);s.Slots=p.read(0xef);s.X=p.read(0xf6);s.CarX=p.read(0xf7);s.G0Ptr=p.read(0xe6);s.G1Ptr=p.read(0xe8);s.M0X=p.read(0x8c);s.M1X=p.read(0x8d);s.M0Ptr=p.read(0x86);s.M1Ptr=p.read(0x88);if os.Getenv("WT_AP")!="0"{s.Anim=p.read(0xc7);s.CrashX=p.read(0xc5);s.CrashY=p.read(0xc6)}
 return s
}
func (p *Probe) NewFrame(info frameinfo.Current) error {
 p.Count++
 s:=p.state()
 prev:=p.Prev
 if s.Screen==prev.Screen {p.ScreenAge++}else{p.ScreenAge=0}
 if p.Count>12 {
  p.AllRaster[info.TotalScanlines]++
  if s.Screen==1 && prev.Anim==0 {p.Active++;p.Raster[info.TotalScanlines]++;p.Boards[s.Bank]++;p.Levels[s.Level]++}else{p.ScreenFrames++};if prev.Anim>0 {p.PauseFrames++}
  if p.CPUCycles>p.MaxCPUCycles {p.MaxCPUCycles=p.CPUCycles}
  if s.Cargo>p.MaxCargo {p.MaxCargo=s.Cargo}
  if s.Cargo>3 || s.Phase>7 || s.Slots!=0 || s.Lives>3 || s.Lives<0 || s.Screen>2 || s.Bank>3 || s.Score>9999 || s.High>9999 || s.High<s.Score {p.CargoErrors++}
  if p.Have {
   if s.High<prev.High {p.ScoreErrors++}
   if prev.Screen!=1 && s.Screen==1 {
    p.Starts++;p.Session++;p.RunFrames=0;p.BoardAge=0
    if s.Score!=0||s.Cargo!=0||s.Lives!=3||s.Level!=1||s.Bank!=0||s.H[0]!=0x23||s.Dest!=0x24 {p.ScoreErrors++}
   }
   if s.Screen==1 && prev.Anim==0 {p.RunFrames++}
   if prev.Screen==1 && s.Screen==2 {p.GameOvers++;p.SurvivalRuns++;p.SurvivalFrames+=p.RunFrames;if p.RunFrames>p.MaxSurvivalFrames{p.MaxSurvivalFrames=p.RunFrames};if s.Lives!=0||s.Cargo!=0 {p.ScoreErrors++}}
   if prev.Anim>0 {p.verifyPause(prev,s);p.BoardAge=0}
    if prev.Screen==1 && prev.Anim==0 {
    p.verifyEvents(prev,s)
    p.verifyExpectedCollision(prev,s)
    sameBankLevel9Reset:=s.Screen==1 && s.Bank==prev.Bank && s.Level==9 && prev.Level==9 && s.H[0]==0x23 && s.Dest==0x24 && s.Phase==0 && s.Cargo==0 && s.Delivered==0 && prev.Delivered==2 && s.Score>=prev.Score
   if sameBankLevel9Reset {
     // Level 9 is capped, so a completed three-delivery set legitimately
     // resets the path while the physical F6 bank remains bank 0.
     p.Level9Resets++; p.BoardAge=0
   }else if s.Screen==1 && s.Bank==prev.Bank{
     p.BoardAge++
     if s.Phase!=(prev.Phase+1)%8 {p.PhaseErrors++}
     if s.Phase==0 {
      if s.H[0]!=prev.Dest {p.HistoryErrors++}
      p.Checks++
      for i:=1;i<7;i++ {p.Checks++;if s.H[i]!=prev.H[i-1] {p.HistoryErrors++}}
      a,b:=prev.H[0],s.H[0];g:=p.G[s.Bank&1]
      if a>=len(g.Next) || (g.Next[a]!=b && g.Alt[a]!=b) {p.EdgeErrors++}
      if a<len(g.Alt) && g.Alt[a]!=255 {p.Branch[fmt.Sprintf("%d:%02x>%02x",s.Bank,a,b)]++}
     } else {
      for i:=0;i<7;i++ {p.Checks++;if s.H[i]!=prev.H[i] {p.HistoryErrors++}}
      if s.Dest!=prev.Dest {p.HistoryErrors++}
     }
    }else if s.Screen==1 {
     p.LevelChanges++;p.BoardAge=0
     want:=prev.Level+1;if want>9{want=9}
     if s.Level!=want||s.Bank!=((s.Level-1)&1)||s.H[0]!=0x23||s.Dest!=0x24||s.Cargo!=0||s.Phase!=0||prev.Delivered!=2 {p.ScoreErrors++}
    }
    if s.Cargo>prev.Cargo {p.Grows++;p.PickupChecks++;if s.Cargo!=prev.Cargo+1||s.Phase!=0||(s.H[0]!=0x56&&s.H[0]!=0x89&&s.H[0]!=0x8b){p.PickupErrors++}}
    if s.Cargo<prev.Cargo {p.Shrinks++}
    if s.Score>prev.Score {p.Deliveries++;if s.Score-prev.Score==90&&prev.Cargo==3{p.LongDeliveries++}}
    if s.Flash==24&&prev.Flash!=24 {p.Crashes++;if s.Crash==1 {p.HeadCrashes++}else if s.Crash>1 {p.WagonCrashes++}; if os.Getenv("WT_AP")!="0" {p.CrashOriginChecks++;i:=2*(s.Crash-1);if i<0||i>6 {p.CrashOriginErrors++}else{x,y:=coord(s,i);if s.CrashX!=x||s.CrashY!=y||s.Anim!=24||s.Screen!=1{p.CrashOriginErrors++}}}}
   }
  }
  p.Have=true
  if p.BoardAge>=48&&s.Screen==1&&s.Anim==0{
   for i:=1;i<=s.Cargo;i++{
    old:=p.Past[(p.Count-16*i)%49]
    x,y:=coord(s,2*i);X,Y:=coord(old,0)
    p.DelayChecks+=2;if x!=X{p.DelayErrors++};if y!=Y{p.DelayErrors++}
   }
  }
  row:=[]string{strconv.Itoa(p.Count),strconv.Itoa(info.TotalScanlines),strconv.Itoa(s.Screen),strconv.Itoa(s.Bank),strconv.Itoa(s.Level),strconv.Itoa(s.Phase),strconv.Itoa(s.Dest),strconv.Itoa(s.Cargo),strconv.Itoa(s.Score),strconv.Itoa(s.High),strconv.Itoa(s.Lives),strconv.Itoa(s.Clock),strconv.Itoa(s.Flash),strconv.Itoa(s.Crash),strconv.Itoa(s.Delivered),strconv.Itoa(s.Gate),strconv.Itoa(p.CPUCycles)}
  for _,v:=range s.H {row=append(row,strconv.Itoa(v))};row=append(row,strconv.Itoa(s.Anim),strconv.Itoa(s.CrashX),strconv.Itoa(s.CrashY))
  if e:=p.Out.Write(row);e!=nil{return e}
 }
 if s.Score>p.MaxScore{p.MaxScore=s.Score}
 p.Past[p.Count%49]=s;p.Prev=s;p.CPUCycles=0
 // Actual frame-latched controller input. Wait briefly on title/game-over for visible film.
 fire:=false
 ev:=ports.Up
 if s.Screen!=1 {
  wait:=100;if p.Policy=="stress"{wait=2}
  fire=p.ScreenAge==wait
 }else if s.Anim==0 {
   g:=p.G[s.Bank&1]
  if s.Dest==0x20+g.A&&s.Phase==0 {
   p.Laps++;p.RNG=p.RNG*1664525+1013904223
   p.Risk=(p.Laps%3!=0);p.FirstTurn=true;p.ThirdTurn=true;p.Late=false
   switch p.Policy {
   case "expert":
    p.Risk=(s.Lives>=2&&p.Laps%3!=0);p.FirstTurn=true;p.ThirdTurn=true;p.Late=false
   case "cautious":
    p.Risk=false;p.FirstTurn=true;p.ThirdTurn=true;p.Late=p.Laps%7==0
   case "aggressive":
    p.Risk=true;p.FirstTurn=true;p.ThirdTurn=true;p.Late=false
   case "novice":
    // Inconsistent branch timing: usually safe, sometimes commits to the outer loop.
    p.Risk=p.Laps%5==0;p.FirstTurn=(p.Laps%3)!=0;p.ThirdTurn=(p.Laps%2)==0;p.Late=p.Laps%11==0
   case "random":
    p.RNG=p.RNG*1664525+1013904223
    decision:=p.RNG>>16
    p.Risk=(decision&1)!=0;p.FirstTurn=(decision&2)!=0;p.ThirdTurn=(decision&4)!=0;p.Late=(decision&15)==0
   case "longplay":
    // Controlled low-risk route for a continuous level 1-9 capture.
    p.Risk=false;p.FirstTurn=true;p.ThirdTurn=true;p.Late=false
   case "strategic":
    // Alternate deliberately between a conservative run and a cargo-aware
    // gamble. Unlike cautious, it takes risk with cargo and two lives left.
    p.Risk=s.Lives>=2 && (s.Cargo>=1 || p.Laps%2==1)
    p.FirstTurn=(p.Laps+int(s.Bank))%4!=0
    p.ThirdTurn=(p.Laps+int(s.Level))%3!=0
    p.Late=p.Laps%8==0
   case "adversarial":
    // Try to miss branch windows and repeatedly choose risky/outer turns.
    p.Risk=true;p.FirstTurn=p.Laps%4==0;p.ThirdTurn=p.Laps%5==0
    p.Late=p.Laps%3!=0
   case "stress":
    // Risk-heavy stress mix, with safe routes, deliberately late turns and outer hazards.
    p.Risk=p.Laps%5!=0;p.FirstTurn=p.Laps%13!=0;p.ThirdTurn=p.Laps%26!=0;p.Late=!p.FirstTurn
   default:
    if p.Laps%9==3 {p.FirstTurn=false;p.ThirdTurn=true;p.Late=true}
    if p.Laps%9==4 {p.FirstTurn=false;p.ThirdTurn=false}
   }
  }
  // Independent decision oracle; model is tested against actual ColorPtr in WaitBlank.
  if p.Policy=="balance-blue" || p.Policy=="balance-expert" {
   p.FirstTurn=true;p.ThirdTurn=true;p.Late=false
   if s.Dest==0x50+g.C && s.Phase==0 {
    if p.Policy=="balance-blue" {p.Risk=balanceClock(s,p.read(0xb6),os.Getenv("WT_FORECAST")=="1")<p.read(0xb6)}
    if p.Policy=="balance-expert" {t:=(s.Clock+(0x5e-s.Dest)*8-s.Phase)&127;p.Risk=t+23<s.Gate || s.Gate==128}
   }
  }
  down:=(s.Dest==0x20+g.A&&p.FirstTurn)||(s.Dest==0x20+g.B&&p.ThirdTurn)||(p.Risk&&s.Dest==0x50+g.C)
  if p.Late&&s.H[0]==0x20+g.A&&s.Dest==0x21+g.A&&s.Phase>=1{down=true;p.LateFrames++}
  if down{ev=ports.Down}
 }
 _,e:=p.V.Input.HandleInputEvent(ports.InputEvent{Port:plugging.PortLeft,Ev:ev,D:ports.DataStickSet});if e!=nil{return e}
 _,e=p.V.Input.HandleInputEvent(ports.InputEvent{Port:plugging.PortLeft,Ev:ports.Fire,D:fire})
 code:=byte(0);if ev==ports.Down{code|=1};if fire{code|=2};p.InputTrace=append(p.InputTrace,code)
 return e
}
func balanceClock(s State,warn int,forecast bool) int {
 if !forecast || s.Dest<0x55 || s.Dest>=0x59 || (s.Dest==0x58 && s.Bank!=0) {return s.Clock&127}
 if s.Gate==128{return 0}
 t:=(s.Clock+(0x5e-s.Dest)*8-s.Phase)&127
 if t+23>=s.Gate{return s.Gate}
 if t+31>=s.Gate{return warn}
 return 0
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
 bank:=s.Bank&3
  if s.Anim>0 {want:=p.ExplosionA[bank];if s.Anim<12{want=p.ExplosionB[bank]};p.PositionChecks+=7;if s.X!=s.CrashX||s.HeadWide!=1||s.G0Ptr!=(want-s.CrashY)&255||s.G1Ptr!=0||s.Mode!=0||s.M0Ptr!=p.ShapeMBase[bank]||s.M1Ptr!=p.ShapeMBase[bank]{p.PositionErrors++};return}
 x,y:=coord(prev,0);p.PositionChecks+=2
 if s.X!=x{p.PositionErrors++};ptr:=(p.Shape0Base[bank]+48-y)&0xff;wide:=0;if prev.Dest-prev.H[0]==1||prev.Dest-prev.H[0]==-1{wide=1}else{ptr=(p.Shape0VBase[bank]+48-y)&0xff};p.PositionChecks++;if s.HeadWide!=wide{p.PositionErrors++};if s.G0Ptr!=ptr{p.PositionErrors++}
 straight:=prev.Cargo>0 && (prev.Dest-prev.H[0]==1 || prev.Dest-prev.H[0]==-1)
 for i:=1;i<=2*prev.Cargo && straight;i++{straight=prev.H[i-1]-prev.H[i]==prev.Dest-prev.H[0]}
 want:=0;if straight{want=prev.Cargo}else if prev.Cargo>0{want=128}
 p.PositionChecks++;if s.Mode!=want{p.PositionErrors++}
 if straight{
  i:=2;if prev.Dest-prev.H[0]==1{i=2*prev.Cargo}
  x,y=coord(prev,i);p.PositionChecks+=2
  if s.CarX!=x{p.PositionErrors++};if s.G1Ptr!=(p.Shape1Base[bank]+48-y)&0xff{p.PositionErrors++}
 }else if prev.Cargo>0{
  x,y=coord(prev,2);p.PositionChecks+=2
  if s.CarX!=x{p.PositionErrors++};if s.G1Ptr!=(p.Shape1Base[bank]+48-y)&0xff{p.PositionErrors++}
  if prev.Cargo>=2{x,y=coord(prev,4);p.PositionChecks+=2;if s.M0X!=x{p.PositionErrors++};if s.M0Ptr!=(p.ShapeMBase[bank]+48-y)&0xff{p.PositionErrors++}}
  if prev.Cargo>=3{x,y=coord(prev,6);p.PositionChecks+=2;if s.M1X!=x{p.PositionErrors++};if s.M1Ptr!=(p.ShapeMBase[bank]+48-y)&0xff{p.PositionErrors++}}
 }else{p.PositionChecks++;if s.G1Ptr!=0{p.PositionErrors++}}
 if straight || prev.Cargo<2 {p.PositionChecks++;if s.M0Ptr!=p.ShapeMBase[bank]{p.PositionErrors++}}
 if straight || prev.Cargo<3 {p.PositionChecks++;if s.M1Ptr!=p.ShapeMBase[bank]{p.PositionErrors++}}
}
func(p *Probe) verifyPause(a,b State){if b.Anim!=a.Anim-1 || b.Phase!=a.Phase || b.Clock!=a.Clock || b.H!=a.H || b.Dest!=a.Dest || b.Lives!=a.Lives || b.Cargo!=a.Cargo || b.Score!=a.Score || b.High!=a.High || b.Gate!=a.Gate || b.Flash!=a.Flash || b.Level!=a.Level || b.Delivered!=a.Delivered || b.CrashX!=a.CrashX || b.CrashY!=a.CrashY {p.PauseErrors++};want:=1;if b.Anim==0&&a.Lives==0{want=2};if b.Screen!=want{p.PauseErrors++}}
func(p *Probe) verifyResult(s State){font:=[][]int{{7,5,5,5,7},{2,6,2,2,7},{6,1,7,4,7},{6,1,3,1,6},{5,5,7,1,1},{7,4,6,1,6},{3,4,7,5,7},{7,1,2,2,2},{7,5,7,5,7},{7,5,7,1,6}};rev:=func(x int)int{return (x&4)>>2|(x&2)|(x&1)<<2};for group,n:=range []int{s.Score,s.High}{for row:=0;row<5;row++{a,b,c,d:=font[n/1000][row],font[n/100%10][row],font[n/10%10][row],font[n%10][row];for col,val:=range []int{rev(a)|(rev(b)<<4),rev(c)<<4,d<<5}{p.ResultChecks++;if p.read(0x90+group*15+col*5+row)!=val{p.ResultErrors++}}}}}
func(p *Probe) verifyExpectedCollision(prev,s State){
 if s.Screen==1 && s.Bank!=prev.Bank{return}
 if prev.Flash>1{return}
 cargo:=prev.Cargo
 if prev.Phase==7{
  if (prev.Dest==0x56||prev.Dest==0x89||prev.Dest==0x8b)&&cargo<3{cargo++}
  if prev.Dest==0x5d||prev.Dest==0x8e{cargo=0}
 }
 want:=0
 for i:=0;i<=cargo;i++{
  h:=s.H[i*2]
  if h==0x2c||(h==0x8a&&s.Clock&127>=s.Gate){want=i+1;break}
 }
 p.ExpectedCollisionChecks++
 actual:=0;if s.Flash==24&&prev.Flash!=24{actual=s.Crash}
 if want!=actual{p.ExpectedCollisionErrors++}
}
func(p *Probe) verifyHUD(s State){
 font:=[][]int{{7,5,5,5,7},{2,6,2,2,7},{6,1,7,4,7},{6,1,3,1,6},{5,5,7,1,1},{7,4,6,1,6},{3,4,7,5,7},{7,1,2,2,2},{7,5,7,5,7},{7,5,7,1,6}}
 rev:=func(x int)int{return (x&4)>>2|(x&2)|(x&1)<<2}
 pair:=func(a,b,row int,reversed bool)int{
  x,y:=font[a][row],font[b][row]
  if reversed{return rev(x)|(rev(y)<<4)};return x<<5|y<<1
 }
 vals:=[]int{s.Score/1000,s.Score/100%10,s.Score/10%10,s.Score%10,s.High/1000,s.High/100%10,s.High/10%10,s.High%10}
 pip:=[]int{0,0x10,0x30,0x70}
 for row:=0;row<5;row++{
  expect:=[]int{pip[s.Lives],pair(vals[0],vals[1],row,false),pair(vals[2],vals[3],row,true),pip[s.Cargo],pair(vals[4],vals[5],row,false),pair(vals[6],vals[7],row,true)}
  if os.Getenv("WT_G1")=="1"{ q:=func(n int)int{if row==1||row==3{return 0};v:=pip[n];if row==2{return (v>>1)&0x30};if row==4{return (v>>2)&0x10};return v};expect[0]=q(s.Lives);expect[3]=q(s.Cargo) }
  for col,v:=range expect{p.HudChecks++;if p.read(0x90+5*col+row)!=v{p.HudErrors++}}
  level:=0;if s.Screen==1{level=font[s.Level][row]<<5}
  p.HudChecks++;if p.read(0xbe+row)!=level{p.HudErrors++}
 }
}
func(p *Probe) verifyEvents(prev,s State){
 if s.Flash==24&&prev.Flash!=24{
  p.CollisionChecks++
  i:=2*(s.Crash-1)
  valid:=i>=0&&i<7&&(s.H[i]==0x2c||(s.H[i]==0x8a&&s.Clock&127>=s.Gate))
  if !valid||s.Cargo!=0||s.Lives!=prev.Lives-1{p.CollisionErrors++}
  return
 }
 if prev.Phase==7&&(prev.Dest==0x5d||prev.Dest==0x8e)&&prev.Cargo>0{
  p.DeliveryChecks++;p.AllDeliveries++
  if prev.Dest==0x5d{p.SafeDeliveries++}else{p.RiskDeliveries++}
  if prev.Cargo==3{p.AllLongDeliveries++}
  score:=prev.Score+10*prev.Cargo*prev.Cargo
  if prev.Dest==0x8e {score+=10*prev.Cargo}
  if score>9999{score=9999}
  if s.Cargo!=0||s.Score!=score||s.High<score {p.DeliveryErrors++}
 }else if s.Score!=prev.Score{p.ScoreErrors++}
}
func check(e error){if e!=nil{panic(e)}}
func readSymbols(path string) map[string]uint64 {
 st,e:=os.ReadFile(path);check(e);sym:=map[string]uint64{}
 for _,l:=range strings.Split(string(st),"\n"){f:=strings.Fields(l);if len(f)>=2{if val,e:=strconv.ParseUint(f[1],16,16);e==nil{sym[f[0]]=val}}}
 return sym
}
func readSpriteRows(rom []byte, bank int, base uint64) []int {
 off:=bank*4096+int(base&0x0fff)+48
 if off<0 || off+8>len(rom){panic("sprite table outside ROM")}
 rows:=make([]int,8);height:=0
 for i:=0;i<8;i++{rows[i]=int(rom[off+i]);if rows[i]!=0{height=i+1}}
 return rows[:height]
}
type Audio struct {Out *bufio.Writer; Samples int; Nonzero int}
func(a *Audio) SetAudio(sig []signal.AudioSignalAttributes)error{
 for _,s:=range sig{v:=int(s.AudioChannel0)+int(s.AudioChannel1);if v>0{a.Nonzero++};a.Samples++;if e:=a.Out.WriteByte(byte(v*8));e!=nil{return e}}
 return nil
}
func(a *Audio) Reset(){}
func(a *Audio) EndMixing()error{return a.Out.Flush()}
type Video struct{ Out *os.File; Pix []byte; Count int; P *Probe; Sig []signal.SignalAttributes }
func(v *Video) NewFrame(info frameinfo.Current) error{
 v.Count++
 if v.Count<=12{return nil}
 v.P.VBlankTop[info.VBLANKtop]++
 if v.P.RenderSamples>0 && v.P.Rendered.Screen==1 {
  v.P.PixelFrames++
  if v.P.Rendered.Anim>0{v.checkExplosion()}else{v.checkPixels()}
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
func(v *Video) checkExplosion(){s:=v.P.Rendered;v.P.ExplosionFrames++;shape:=[]int{0x24,0x5a,0xff,0x7e,0x24};if s.Anim<12{shape=[]int{0x81,0x24,0x42,0x18,0x81}};col:=signal.ColorSignal(0x08);if s.Anim>=19{col=0x1e}else if s.Anim>=12{col=0x2c}else if s.Anim>=5{col=0x48};if os.Getenv("WT_G1")=="1"{if s.Anim<5{col=0x6c}else if s.Anim<12{col=0x4e}};if os.Getenv("WT_AP")=="2"{shape=[]int{0x24,0x7e,0xff,0x5a};if s.Anim<12{shape=[]int{0x81,0x24,0x18,0x42}};if col==0x2c{col=0x2a};if col==0x48{col=0x46}};for row,m:=range shape{for j:=0;j<4;j++{for bit:=0;bit<8;bit++{if m&(128>>bit)==0{continue};for z:=0;z<2;z++{x:=s.CrashX-2+2*bit+z;y:=36+4*(s.CrashY+row)+j;k:=y*228+68+x;v.P.ExplosionPixels++;if x<0||x>=160||y<36||y>=208||k>=len(v.Sig)||v.Sig[k].VBlank||v.Sig[k].Color!=col{v.P.ExplosionErrors++}}}}}}
func(v *Video) checkPixels(){
 s:=v.P.Rendered
 // Expected masks and color-clock locations; sample only lit mask pixels.
 // Count exact alignment plus small offset search diagnostic; no offset search is used for PASS.
 type Obj struct {X,Y int; Color signal.ColorSignal; Shape []int; Delay int; Name string; Width int}
 var objs []Obj
 engineColors:=[]signal.ColorSignal{0x1e,0x1e,0x26,0xa8}
 wagonColors:=[]signal.ColorSignal{0xc8,0xc8,0x3a,0x9a}
 if os.Getenv("WT_G1")=="1"{wagonColors[0]=0xba;wagonColors[1]=0xba}
 engineColor:=engineColors[s.Bank];wagonColor:=wagonColors[s.Bank]
 x,y:=coord(s,0);head:=v.P.Sprite0V[s.Bank&3];width:=1
 if s.HeadWide!=0{head=v.P.Sprite0[s.Bank&3];width=2;x-=2}
 if s.HeadDir!=0{head=append([]int(nil),head...);for i,m:=range head{q:=0;for j:=0;j<8;j++{q=(q<<1)|(m&1);m>>=1};head[i]=q}}
 objs=append(objs,Obj{x,y,engineColor,head,0,"P0",width})
 for i:=1;i<=s.Cargo;i++{
  x,y=coord(s,i*2)
  if s.Mode>0 && s.Mode<128 || i==1 {objs=append(objs,Obj{x,y,wagonColor,v.P.Sprite1[s.Bank&3],0,"P1",1})}else{
   color:=engineColor;name:="M0";if i==3{color=wagonColor;name="M1"}
   objs=append(objs,Obj{x,y,color,v.P.SpriteM[s.Bank&3],1,name,1})
  }
 }
 expected:=map[int]bool{}
 for _,o:=range objs {
  hits:=func(dx,dy int)(int,int,int){
   n,m,clipped:=0,0,0
   for row,mask:=range o.Shape {for j:=0;j<4;j++{for bit:=0;bit<8;bit++{for z:=0;z<o.Width;z++{
    if mask&(128>>bit)==0{continue}
    xx,yy:=o.X+dx+bit*o.Width+z,36+4*(o.Y+row)+o.Delay+j+dy
    // Signal coordinates include the 24-line pre-visible offset; captured
    // game rows y=12..183 therefore occupy signal rows 36..207. Do not mask
    // expected pixels at the bottom edge: that hid the known ROM V clipping.
    if yy<36 || yy>=208 || xx<0 || xx>=160 {clipped++;continue}
    k:=yy*228+68+xx
    n++
    if dx==0&&dy==0 {expected[k]=true}
    if xx>=0&&xx<160&&k>=0&&k<len(v.Sig)&&!v.Sig[k].VBlank&&v.Sig[k].Color==o.Color{m++}
   }}}}
   return n,m,clipped
  }
  // Only exact mask equality at the fixed expected origin and X counts as matched.
  n,m,clipped:=hits(0,0);v.P.PixelChecks+=n;v.P.PixelErrors+=n-m+clipped
  if clipped>0{v.P.ClippedSpriteFrames++;v.P.ClippedSpritePixels+=clipped;v.P.ClippedSpriteObjects[o.Name]+=clipped}
  // Diagnostic best offset for each object's raw TIA color mask, computed only on directed trace.
  best,bx,by:=-1,0,0
  if n!=m{for dy:=-2;dy<=2;dy++{for dx:=-5;dx<=5;dx++{_,q,_:=hits(dx,dy);if q>best || (q==best && dx==0&&dy==0){best=q;bx=dx;by=dy}}}}
  v.P.PixelOffset[fmt.Sprintf("%s:%d,%d",o.Name,bx,by)]++
 }
 // Count train-color spill only in the two HUD bands. TIA y=24..59 and
 // y=208..247 map to captured RGB output rows 0..35 and 184..223.
 // Interior rails/stations intentionally reuse sprite colors and are not ghost pixels.
 if s.Screen==1 {
  spriteColors:=map[signal.ColorSignal]bool{engineColor:true}
  for _,band:=range [][2]int{{24,60},{208,248}} {
   for y:=band[0];y<band[1];y++{for x:=0;x<160;x++{k:=y*228+68+x;if k<len(v.Sig)&&!v.Sig[k].VBlank&&spriteColors[v.Sig[k].Color]{v.P.GhostPixels++;if !expected[k]{v.P.GhostErrors++}}}}
  }
 }
}
func main(){
 rom,graph,out,policy:=os.Args[1],os.Args[2],os.Args[3],os.Args[4]
 n,e:=strconv.Atoi(os.Args[5]);check(e)
 b,e:=os.ReadFile(rom);check(e);if len(b)!=16384{panic("wrong ROM size")}
 var g []Graph;d,e:=os.ReadFile(graph);check(e);check(json.Unmarshal(d,&g))
 tv,e:=television.NewTelevision("NTSC");check(e);defer tv.End();tv.SetFPSLimit(false)
 v,e:=hardware.NewVCS(environment.MainEmulation,tv,nil,nil);check(e);defer v.End();v.Env.Normalise()
 ld,e:=cartridgeloader.NewLoaderFromFilename(rom,"F6","AUTO",nil);check(e);defer ld.Close()
 check(v.AttachCartridge(ld,nil));check(v.RIOT.Ports.Plug(plugging.PortLeft,controllers.NewStick))
 check(os.MkdirAll(out,0755))
 f,e:=os.Create(filepath.Join(out,policy+".csv.gz"));check(e);z:=gzip.NewWriter(f);csvw:=csv.NewWriter(z)
 check(csvw.Write([]string{"frame","scanlines","screen","bank","level","phase","dest","cargo","score","high","lives","clock","flash","crash_kind","delivered","gate","instruction_cycles","h0","h1","h2","h3","h4","h5","h6","anim","crash_x","crash_y"}))
 p:=&Probe{V:v,G:g,Out:csvw,Raster:map[int]int{},Branch:map[string]int{},Policy:policy,MinSP:255,MinBlankTimer:255,MinOverTimer:255,RNG:20261129,PixelOffset:map[string]int{},VBlankTop:map[int]int{},AllRaster:map[int]int{},Boards:map[int]int{},Levels:map[int]int{},ClippedSpriteObjects:map[string]int{}}
 tv.AddFrameTrigger(p)
 var audio *Audio
 if os.Getenv("WT_VIDEO")!="" {vf,e:=os.Create(os.Getenv("WT_VIDEO"));check(e);defer vf.Close();tv.AddPixelRenderer(&Video{Out:vf,Pix:make([]byte,160*224*3),P:p})
 af,e:=os.Create(os.Getenv("WT_AUDIO"));check(e);defer af.Close();audio=&Audio{Out:bufio.NewWriter(af)};tv.AddAudioMixer(audio)
 }else{tv.AddPixelRenderer(&Video{Pix:make([]byte,160*224*3),P:p})}
 symPath:=filepath.Join(out,"hybrid.sym")
 if _,err:=os.Stat(symPath);err!=nil{symPath=filepath.Join(out,"bank0.sym");if _,e:=os.Stat(symPath);e!=nil{symPath=filepath.Join(filepath.Dir(out),"bank0.sym")}}
 sym:=readSymbols(symPath)
 // Derive every sprite-table base from the symbol files emitted by this exact
 // native build. No stale 99-byte or other handwritten data offsets.
 for bank:=0;bank<4;bank++{
  path:=filepath.Join(out,fmt.Sprintf("bank%d.sym",bank))
  table,err:=os.Stat(path)
  if err!=nil{path=filepath.Join(filepath.Dir(out),fmt.Sprintf("bank%d.sym",bank));table,err=os.Stat(path)}
  if err!=nil || table.IsDir(){if bank==0{path=symPath}else{p.Shape0Base[bank]=p.Shape0Base[0];p.Shape0VBase[bank]=p.Shape0VBase[0];p.Shape1Base[bank]=p.Shape1Base[0];p.ShapeMBase[bank]=p.ShapeMBase[0];continue}}
  q:=readSymbols(path)
  for _,name:=range []string{"Shape0","Shape0V","Shape1","ShapeM"}{if _,ok:=q[name];!ok{panic("missing current DASM sprite symbol: "+name)}}
  p.ExplosionA[bank]=int(q["ExplosionA"]&0xff);p.ExplosionB[bank]=int(q["ExplosionB"]&0xff);p.Shape0Base[bank]=int(q["Shape0"]&0xff);p.Shape0VBase[bank]=int(q["Shape0V"]&0xff);p.Shape1Base[bank]=int(q["Shape1"]&0xff);p.ShapeMBase[bank]=int(q["ShapeM"]&0xff)
  p.Sprite0[bank]=readSpriteRows(b,bank,q["Shape0"]);p.Sprite0V[bank]=readSpriteRows(b,bank,q["Shape0V"]);p.Sprite1[bank]=readSpriteRows(b,bank,q["Shape1"]);p.SpriteM[bank]=readSpriteRows(b,bank,q["ShapeM"])
  if bank==0{sym=q}
 }
 target:=n
 blankSeen,overSeen:=-1,-1
 for p.Active<target && p.Count<target+20000 {
  wasReady:=v.CPU.RdyFlg
  pcBefore:=uint64(v.CPU.PC.Value())
  if p.Count>12 {
   pc:=uint64(v.CPU.PC.Value())
   if pc==sym["WaitBlank"] && blankSeen!=p.Count {
    cur:=p.state();p.Rendered=cur;p.RenderSamples++
    idx:=p.read(0xe0);clock:=balanceClock(cur,p.read(0xb6),os.Getenv("WT_FORECAST")=="1")
    if clock>=p.read(0xb6){idx+=2;if clock>=cur.Gate{idx+=2}}
    lo,e:=v.Mem.Peek(uint16(sym["ColorOffsets"])+uint16(idx));check(e)
    hi,e:=v.Mem.Peek(uint16(sym["ColorHigh"])+uint16(idx));check(e)
    if cur.Screen==1&&(int(lo)!=p.read(0xf4)||int(hi)!=p.read(0xf5)){panic(fmt.Sprintf("balance signal mismatch frame %d",p.Count))}
    actual,e:=v.Mem.Peek(0xfff5);check(e);p.BankChecks++;if int(actual)!=cur.Bank{p.BankErrors++};if p.read(0xf9)!=0xa5{p.GuardErrors++};if cur.Screen==2&&os.Getenv("WT_AP")!="0"{p.verifyResult(cur)}else{p.verifyHUD(cur)}
    if cur.Screen==1{p.verifyRender(cur,cur)}else if cur.G0Ptr!=0||cur.G1Ptr!=0||cur.M0Ptr!=p.ShapeMBase[cur.Bank&3]||cur.M1Ptr!=p.ShapeMBase[cur.Bank&3]{p.PositionErrors++}
    if cur.Mode>0 && cur.Mode<128 {p.CopyFrames++} else if cur.Mode==128 {p.IndividualFrames++;if cur.Cargo>1 {p.FallbackFrames++}}
    val,e:=v.Mem.Peek(0x284);check(e);if int(val)<p.MinBlankTimer{p.MinBlankTimer=int(val)};p.BlankSamples++;blankSeen=p.Count
   }
   if pc==sym["WaitOver"] && overSeen!=p.Count {
    val,e:=v.Mem.Peek(0x284);check(e);if int(val)<p.MinOverTimer{p.MinOverTimer=int(val)};p.OverSamples++;overSeen=p.Count
   }
  }
  check(v.Step(nil))
  if v.CPU.Jammed {panic("CPU JAM")}
  // Capture the first gameplay execution of the lower-band boundary. Memory
  // exposes the actual last CPU bus write, while TV coordinates provide the
  // emulator's scanline/color-clock position after that write instruction.
  // This is independent of the source-level cycle estimate in the report.
  if wasReady && v.CPU.LastResult.Final && p.Active>0 && len(p.BoundaryWrites)<7 &&
     pcBefore>=sym["BottomFirst"] && pcBefore<sym["BottomPF1"]+12 {
   addr:=v.Mem.LastCPUAddressMapped&0x3f
   if v.Mem.LastCPUWrite && boundaryTIARegisters[addr] {
    c:=tv.GetCoords()
    p.BoundaryWrites=append(p.BoundaryWrites,TIAWriteEvent{Register:addr,Value:v.Mem.LastCPUData,InstructionPC:uint16(pcBefore),InstructionCycles:v.CPU.LastResult.Cycles,Frame:c.Frame,Scanline:c.Scanline,Clock:c.Clock})
   }
  }
  if p.Count>12 {
   if sp:=int(v.CPU.SP.Value());sp<p.MinSP {p.MinSP=sp}
   if wasReady && v.CPU.LastResult.Final {p.CPUCycles+=v.CPU.LastResult.Cycles}
  }
 }
 csvw.Flush();check(csvw.Error());check(z.Close());check(f.Close())
 tracePath:=filepath.Join(out,policy+".inputs.bin");check(os.WriteFile(tracePath,p.InputTrace,0644))
 inputHash:=sha256.Sum256(p.InputTrace)
 result:=map[string]any{"rom_sha256":fmt.Sprintf("%x",sha256.Sum256(b)),"policy":policy,"requested_active_frames":n,"active_frames":p.Active,"input_frames":len(p.InputTrace),"input_sha256":fmt.Sprintf("%x",inputHash),"raster_histogram":p.Raster,"temporal_checks":p.Checks,"phase_errors":p.PhaseErrors,"history_errors":p.HistoryErrors,"edge_errors":p.EdgeErrors,"state_errors":p.CargoErrors,"max_cargo":p.MaxCargo,"growth_events":p.Grows,"shrink_events":p.Shrinks,"deliveries_score_increase":p.Deliveries,"three_wagon_deliveries":p.LongDeliveries,"crashes":p.Crashes,"head_crashes":p.HeadCrashes,"wagon_crashes":p.WagonCrashes,"branches":p.Branch,"copy_frames":p.CopyFrames,"fallback_frames":p.FallbackFrames,"individual_frames":p.IndividualFrames,"position_checks":p.PositionChecks,"position_errors":p.PositionErrors,"render_samples":p.RenderSamples,"pixel_frames":p.PixelFrames,"pixel_checks":p.PixelChecks,"pixel_errors":p.PixelErrors,"pixel_best_offset_histogram":p.PixelOffset,"vblank_top_histogram":p.VBlankTop,"delay_checks":p.DelayChecks,"delay_errors":p.DelayErrors,"collision_checks":p.CollisionChecks,"collision_errors":p.CollisionErrors,"delivery_checks":p.DeliveryChecks,"delivery_errors":p.DeliveryErrors,"all_deliveries":p.AllDeliveries,"safe_deliveries":p.SafeDeliveries,"risk_deliveries":p.RiskDeliveries,"all_three_wagon_deliveries":p.AllLongDeliveries,"late_switch_input_frames":p.LateFrames,"max_dynamic_slots":p.MaxSlots,"min_sp":p.MinSP,"min_blank_timer":p.MinBlankTimer,"min_overscan_timer":p.MinOverTimer,"blank_timer_samples":p.BlankSamples,"overscan_timer_samples":p.OverSamples,"max_completed_instruction_cycles":p.MaxCPUCycles,"level9_same_bank_resets":p.Level9Resets}
 result["all_raster_histogram"]=p.AllRaster;result["screen_frames"]=p.ScreenFrames;result["starts"]=p.Starts;result["game_overs"]=p.GameOvers;result["level_changes"]=p.LevelChanges;result["boards"]=p.Boards;result["levels"]=p.Levels;result["bank_checks"]=p.BankChecks;result["bank_errors"]=p.BankErrors;result["guard_errors"]=p.GuardErrors;result["expected_collision_checks"]=p.ExpectedCollisionChecks;result["expected_collision_errors"]=p.ExpectedCollisionErrors;result["hud_checks"]=p.HudChecks;result["hud_errors"]=p.HudErrors;result["score_errors"]=p.ScoreErrors;result["pickup_checks"]=p.PickupChecks;result["pickup_errors"]=p.PickupErrors;result["ghost_pixels"]=p.GhostPixels;result["ghost_errors"]=p.GhostErrors;result["max_score"]=p.MaxScore;result["completed_survival_frames"]=p.SurvivalFrames;result["completed_survival_runs"]=p.SurvivalRuns;result["max_survival_frames"]=p.MaxSurvivalFrames;if p.SurvivalRuns>0{result["average_completed_survival_frames"]=p.SurvivalFrames/p.SurvivalRuns}
 result["pause_frames"]=p.PauseFrames;result["pause_errors"]=p.PauseErrors;result["crash_origin_checks"]=p.CrashOriginChecks;result["crash_origin_errors"]=p.CrashOriginErrors;result["result_buffer_checks"]=p.ResultChecks;result["result_buffer_errors"]=p.ResultErrors;result["explosion_frames"]=p.ExplosionFrames;result["explosion_pixels"]=p.ExplosionPixels;result["explosion_errors"]=p.ExplosionErrors
  result["tia_boundary_writes"]=p.BoundaryWrites
 result["clipped_sprite_pixels"]=p.ClippedSpritePixels;result["clipped_sprite_frames"]=p.ClippedSpriteFrames;result["clipped_sprite_objects"]=p.ClippedSpriteObjects
 if audio!=nil{check(audio.Out.Flush());result["audio_samples"]=audio.Samples;result["audio_nonzero"]=audio.Nonzero}
 boundaryOrder:=[]uint16{0x1b,0x1c,0x1d,0x1e,0x0d,0x0e,0x0f}
 boundaryPass:=len(p.BoundaryWrites)==len(boundaryOrder)
 if boundaryPass{
  first:=p.BoundaryWrites[0]
  for i,e:=range p.BoundaryWrites{
   if e.Register!=boundaryOrder[i] || e.Frame!=first.Frame || e.Scanline!=first.Scanline {boundaryPass=false}
   if i<5 && (e.Value!=0 || e.InstructionCycles!=3 || e.Clock>=0) {boundaryPass=false}
  }
 }
 result["tia_boundary_timing_pass"]=boundaryPass
 j,e:=json.MarshalIndent(result,"","  ");check(e);check(os.WriteFile(filepath.Join(out,policy+".json"),j,0644));fmt.Println(string(j))
 if p.PauseErrors+p.CrashOriginErrors+p.ResultErrors+p.ExplosionErrors!=0 || p.Active!=n || !boundaryPass || p.PhaseErrors+p.HistoryErrors+p.EdgeErrors+p.CargoErrors+p.PositionErrors+p.DelayErrors+p.CollisionErrors+p.DeliveryErrors+p.BankErrors+p.GuardErrors+p.ExpectedCollisionErrors+p.HudErrors+p.ScoreErrors+p.PickupErrors+p.GhostErrors!=0 || p.MinSP<249 || (os.Getenv("WT_AP")=="0" && p.MinSP<250) || p.Raster[262]!=p.Active || p.AllRaster[262]!=p.Active+p.ScreenFrames || p.PixelErrors!=0 || (p.Policy=="expert" && n>=20000 && (len(p.Levels)!=9 || p.GameOvers!=0)) || (p.Policy=="cautious" && p.RiskDeliveries!=0) || (p.Policy=="aggressive" && p.RiskDeliveries==0) || (p.Policy=="random" && (p.RiskDeliveries==0 || p.SafeDeliveries==0)) {os.Exit(2)}
}
