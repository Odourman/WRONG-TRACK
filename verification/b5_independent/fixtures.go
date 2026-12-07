// Independent presentation verification fixtures. No ROM patches in positive tests.
// Every injected score/collision fixture is explicitly marked as such.
package main

import (
	"encoding/csv"
	"fmt"
	"github.com/jetsetilly/gopher2600/cartridgeloader"
	"github.com/jetsetilly/gopher2600/environment"
	"github.com/jetsetilly/gopher2600/hardware"
	"github.com/jetsetilly/gopher2600/hardware/peripherals/controllers"
	"github.com/jetsetilly/gopher2600/hardware/riot/ports"
	"github.com/jetsetilly/gopher2600/hardware/riot/ports/plugging"
	"github.com/jetsetilly/gopher2600/hardware/television"
	"os"
	"path/filepath"
	"strconv"
	"strings"
)

const (
	update   = 0xf36a
	waitover = 0xf302
	gs       = 0xae
	bank     = 0xaf
	lvl      = 0xb0
	del      = 0xb1
	hi       = 0xb2
	bestlo   = 0xb3
	besthi   = 0xb4
	gate     = 0xb5
	warn     = 0xb6
	sfx      = 0xb7
	timer    = 0xb8
	cx       = 0xc5
	cy       = 0xc6
	anim     = 0xc7
	hist     = 0xd4
	dest     = 0xdb
	phase    = 0xdc
	cargo    = 0xdd
	lo       = 0xde
	lives    = 0xdf
	armed    = 0xe0
	fireprev = 0xe1
	flash    = 0xe2
	clock    = 0xe3
	kind     = 0xe4
	guard    = 0xf9
)

var rows *csv.Writer
var fails, checks int

func must(e error) {
	if e != nil {
		panic(e)
	}
}
func record(name string, got, want any) {
	checks++
	a, b := fmt.Sprint(got), fmt.Sprint(want)
	pass := a == b
	if !pass {
		fails++
	}
	must(rows.Write([]string{name, a, b, strconv.FormatBool(pass)}))
	if !pass {
		fmt.Printf("FAIL %s: got %s want %s\n", name, a, b)
	}
}

type rig struct {
	v     *hardware.VCS
	tv    *television.Television
	close func()
	steps int
	minSP int
}

func newRig(rom string, startbank int) *rig {
	tv, e := television.NewTelevision("NTSC")
	must(e)
	tv.SetFPSLimit(false)
	v, e := hardware.NewVCS(environment.MainEmulation, tv, nil, nil)
	must(e)
	v.Env.Normalise()
	ld, e := cartridgeloader.NewLoaderFromFilename(rom, "F6", "AUTO", nil)
	must(e)
	must(v.AttachCartridge(ld, nil))
	must(v.RIOT.Ports.Plug(plugging.PortLeft, controllers.NewStick))
	must(v.Mem.Cart.SetBank(strconv.Itoa(startbank)))
	r := &rig{v: v, tv: tv, minSP: 255, close: func() { v.End(); tv.End(); ld.Close() }}
	return r
}
func (r *rig) read(a int) int { v, e := r.v.Mem.Peek(uint16(a)); must(e); return int(v) }
func (r *rig) put(a, b int)   { must(r.v.Mem.Poke(uint16(a), uint8(b))) }
func (r *rig) at(pc int) {
	for n := 0; n < 2000000; n++ {
		if r.v.CPU.RdyFlg && int(r.v.CPU.PC.Value()) == pc {
			return
		}
		must(r.v.Step(nil))
		if r.v.CPU.Jammed {
			panic("CPU jam")
		}
		r.steps++
		sp := int(r.v.CPU.SP.Value())
		if sp < r.minSP {
			r.minSP = sp
		}
	}
	panic(fmt.Sprintf("timeout at %04x", pc))
}
func (r *rig) fire(on bool) {
	_, e := r.v.Input.HandleInputEvent(ports.InputEvent{Port: plugging.PortLeft, Ev: ports.Fire, D: on})
	must(e)
}
func (r *rig) reset(on bool) {
	_, e := r.v.Input.HandleInputEvent(ports.InputEvent{Port: plugging.PortPanel, Ev: ports.PanelReset, D: on})
	must(e)
}
func (r *rig) neutral() {
	_, e := r.v.Input.HandleInputEvent(ports.InputEvent{Port: plugging.PortLeft, Ev: ports.Centre, D: nil})
	must(e)
}
func (r *rig) tick() { r.at(waitover); r.at(update) }
func bc(n int) int   { return n/10*16 + n%10 }
func dec(n int) int  { return n/16*10 + n%16 }
func (r *rig) setscore(n, h int) {
	r.put(lo, bc(n%100))
	r.put(hi, bc(n/100))
	r.put(bestlo, bc(h%100))
	r.put(besthi, bc(h/100))
}
func (r *rig) score() int { return 100*dec(r.read(hi)) + dec(r.read(lo)) }
func (r *rig) best() int  { return 100*dec(r.read(besthi)) + dec(r.read(bestlo)) }
func (r *rig) vals(addrs ...int) string {
	p := []string{}
	for _, a := range addrs {
		p = append(p, fmt.Sprintf("%02x", r.read(a)))
	}
	return strings.Join(p, " ")
}
func (r *rig) active(b int) {
	r.put(gs, 1)
	r.put(lvl, b+1)
	r.put(anim, 0)
	r.put(flash, 0)
	r.put(lives, 3)
	r.put(del, 0)
	r.put(cargo, 0)
	r.put(phase, 0)
	r.put(armed, 0)
	r.put(fireprev, 0)
	r.put(clock, 0)
	r.put(gate, 128)
	r.put(warn, 96)
	r.fire(false)
	r.neutral()
	r.tick()
	if r.read(0xfff5) != b {
		panic("fixture wrong physical bank")
	}
}
func (r *rig) delivery(b int, risk bool, c, n, h int) {
	label := fmt.Sprintf("injected-delivery/bank%d/risk%t/cargo%d/score%d/best%d", b, risk, c, n, h)
	r.put(gs, 1)
	r.put(lvl, b+1)
	r.put(del, 0)
	r.put(lives, 3)
	r.put(flash, 0)
	r.put(anim, 0)
	r.put(clock, 0)
	r.put(gate, 128)
	r.put(warn, 96)
	r.put(phase, 7)
	r.put(cargo, c)
	r.put(dest, 0x5d)
	if risk {
		r.put(dest, 0x8e)
	}
	for i, x := range []int{0x5c, 0x5b, 0x5a, 0x59, 0x58, 0x48, 0x38} {
		r.put(hist+i, x)
	}
	r.setscore(n, h)
	r.at(waitover)
	award := 10 * c * c
	if risk {
		award += 10 * c
	}
	want := n + award
	if want > 9999 {
		want = 9999
	}
	best := h
	if want > best {
		best = want
	}
	record(label+"/score", r.score(), want)
	record(label+"/best", r.best(), best)
	record(label+"/cargo", r.read(cargo), 0)
	record(label+"/delivery", r.read(del), 1)
	record(label+"/decimal_flag", r.vals(hi, lo), fmt.Sprintf("%02x %02x", bc(want/100), bc(want%100)))
	record(label+"/guard", r.read(guard), 165)
	r.at(update)
}

func glyph(r *rig) string { return r.vals(0xbe,0xbf,0xc0,0xc1,0xc2) }
var quota=[]int{0,3,3,3,4,4,5,5,6,6}
var gates=[]int{0,128,124,120,116,112,108,100,92,84}
func wantGlyph(l,remaining int) string {
 font:=[][]int{{7,5,5,5,7},{2,6,2,2,7},{6,1,7,4,7},{6,1,3,1,6},{5,5,7,1,1},{7,4,6,1,6},{3,4,7,5,7},{7,1,2,2,2},{7,5,7,5,7},{7,5,7,1,6}}
 p:=[]string{};for k:=0;k<5;k++{p=append(p,fmt.Sprintf("%02x",(font[l][k]<<5)|(font[remaining][k]<<1)))};return strings.Join(p," ")
}
func main() {
 rom,out:=os.Args[1],os.Args[2];must(os.MkdirAll(out,0755))
 f,e:=os.Create(filepath.Join(out,"fixture-results.csv"));must(e);rows=csv.NewWriter(f);must(rows.Write([]string{"test","observed","expected","pass"}))
 for b:=0;b<4;b++{
  r:=newRig(rom,b);label:=fmt.Sprintf("cold-bank%d",b)
  record(label+"/before",r.read(0xfff5),b)
  r.at(update);record(label+"/title-bank",r.read(0xfff5),3);record(label+"/state",r.vals(gs,lvl,lo,hi,bestlo,besthi,lives,guard),"00 01 00 00 00 00 03 a5")
  r.fire(true);r.at(waitover);record(label+"/fire-start",r.read(gs),1);record(label+"/start-glyph",glyph(r),wantGlyph(1,3))
  r.at(update);record(label+"/play-bank",r.read(0xfff5),0);r.close()
 }
 r:=newRig(rom,0);defer r.close();r.at(update)
 for l:=1;l<=9;l++{
  b:=(l-1)&1;r.active(b)
  for _,risk:=range []bool{false,true}{
   for c:=1;c<=3;c++{
    for d:=0;d<quota[l];d++{
     for _,n:=range []int{0,89,999,9899,9998,9999}{
      tag:=fmt.Sprintf("injected-delivery/L%d/R%t/C%d/D%d/S%d",l,risk,c,d,n)
      // Return to gameplay bank appropriate to level before each case.
      r.active(b)
      r.put(lvl,l);r.put(gate,gates[l]);r.put(warn,gates[l]-32)
      r.put(del,d);r.put(cargo,c);r.put(phase,7);r.put(anim,0);r.put(flash,0);r.put(clock,0)
      r.put(dest,0x5d);if risk{r.put(dest,0x8e)}
      for i,x:=range []int{0x5c,0x5b,0x5a,0x59,0x58,0x48,0x38}{r.put(hist+i,x)}
      r.setscore(n,n);r.at(waitover)
      award:=10*c*c;if risk{award+=10*c};want:=n+award;if want>9999{want=9999}
      credit:=1;if l>=3{credit=c};nd:=d+credit;nl:=l;advanced:=nd>=quota[l]
      if advanced{nd=0;if l<9{nl++}}
      record(tag+"/score",r.score(),want);record(tag+"/best",r.best(),want);record(tag+"/cargo",r.read(cargo),0)
      record(tag+"/progress",r.read(del),nd);record(tag+"/level",r.read(lvl),nl)
      record(tag+"/gate",r.read(gate),gates[nl]);record(tag+"/glyph",glyph(r),wantGlyph(nl,quota[nl]-nd))
      record(tag+"/guard",r.read(guard),165);record(tag+"/sp",int(r.v.CPU.SP.Value()),255)
      if advanced{record(tag+"/cue",r.read(sfx),6)}
      r.at(update);record(tag+"/next-bank",r.read(0xfff5),(nl-1)&1)
     }
    }
   }
  }
 }
 // Each hazardous consist position is explicitly injected, not claimed natural.
 for b:=0;b<2;b++{for index:=0;index<4;index++{for _,haz:=range []int{0x2c,0x8a}{
  r.active(b);tag:=fmt.Sprintf("injected-crash/b%d/i%d/h%02x",b,index,haz)
  r.setscore(1234,5678);r.put(lives,1);r.put(cargo,3);r.put(phase,0);r.put(flash,0);r.put(anim,0);r.put(clock,90);r.put(gate,64);r.put(warn,32);r.put(dest,0x24)
  for i,x:=range []int{0x23,0x22,0x32,0x42,0x52,0x62,0x72}{r.put(hist+i,x)}
  r.put(hist+index*2,haz);r.fire(true);r.at(waitover)
  record(tag+"/impact",r.vals(lives,cargo,kind,anim,gs),fmt.Sprintf("00 00 %02x 18 01",index+1));record(tag+"/sfx",r.read(sfx),4)
  r.at(update);for a:=23;a>=0;a--{r.at(waitover);record(tag+fmt.Sprintf("/pause%d",a),r.read(anim),a);r.at(update)}
  record(tag+"/over-bank",r.read(0xfff5),2);r.fire(false);r.tick();r.fire(true);r.at(waitover)
  record(tag+"/restart",r.vals(gs,lvl,cargo,lo,hi,lives),"01 01 00 00 00 03");record(tag+"/restart-glyph",glyph(r),wantGlyph(1,3));record(tag+"/best",r.best(),5678);r.at(update);r.fire(false)
 }}}
 for _,state:=range []int{0,1,2,3}{
  r.active(0);r.setscore(123,456);r.put(gs,state%3);if state==3{r.put(gs,1);r.put(anim,17)}
  r.fire(true);r.reset(true);r.at(waitover)
  record(fmt.Sprintf("reset/state%d",state),r.vals(gs,bank,lo,hi,lives,anim,fireprev),"00 03 00 00 03 00 01");record(fmt.Sprintf("reset/state%d/best",state),r.best(),456)
  r.reset(false);r.at(update);r.tick();record(fmt.Sprintf("reset/state%d/held",state),r.read(gs),0);r.fire(false);r.tick();r.fire(true);r.at(waitover);record(fmt.Sprintf("reset/state%d/repress",state),r.read(gs),1);record(fmt.Sprintf("reset/state%d/glyph",state),glyph(r),wantGlyph(1,3));r.at(update);r.fire(false)
 }
 rows.Flush();must(rows.Error());must(f.Close());fmt.Printf("FIXTURE checks=%d fails=%d steps=%d minSP=%02x\n",checks,fails,r.steps,r.minSP)
 if fails>0{os.Exit(2)}
}
