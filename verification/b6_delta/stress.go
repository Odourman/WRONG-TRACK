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

func main(){
 rom,out:=os.Args[1],os.Args[2];must(os.MkdirAll(out,0755))
 f,e:=os.Create(filepath.Join(out,"stress-timer-results.csv"));must(e);rows=csv.NewWriter(f);must(rows.Write([]string{"test","observed","expected","pass"}))
 // Maximum observed bounded C-core witness, deliberately injected; no ROM changes.
 for _,l:=range []int{3,4,5,6,7,8,9}{
  for _,n:=range []int{9998,9999,9990}{
 for _,load:=range []int{1,2,3}{
 for _,flashState:=range []int{0,1}{
   r:=newRig(rom,0);r.at(update);r.fire(true);r.tick();r.fire(false);b:=(l-1)&1;r.active(b)
   r.put(lvl,l);r.put(gate,gates[l]);r.put(warn,gates[l]-32);r.put(del,quota[l]-1);r.put(cargo,load);r.put(phase,7);r.put(dest,142);r.put(clock,127);r.put(0xf8,1);r.put(0xc4,1);r.put(flash,flashState);r.put(fireprev,0);r.put(armed,0);r.put(sfx,0);r.put(timer,0);r.put(kind,0);r.put(cx,0);r.put(cy,0);r.put(anim,0);r.put(lives,3)
   for i,x:=range []int{35,34,50,66,82,98,114}{r.put(hist+i,x)};r.setscore(n,n);r.fire(true)
   c0:=r.tv.GetCoords();r.at(waitover);c1:=r.tv.GetCoords();t:=r.read(0x284)
   tag:=fmt.Sprintf("injected-stress/L%d/score%d/load%d/flash%d",l,n,load,flashState);nl:=l+1;if nl>9{nl=9}
   record(tag+"/score",r.score(),9999);record(tag+"/best",r.best(),9999);record(tag+"/level",r.read(lvl),nl);record(tag+"/guard",r.read(guard),165);record(tag+"/timer_positive",t>0&&t<35,true)
   record(tag+"/glyph",glyph(r),wantGlyph(nl,quota[nl]))
   fmt.Printf("%s INTIM=%d start=%+v end=%+v minSP=%02x\n",tag,t,c0,c1,r.minSP)
   r.at(update);record(tag+"/mapped_bank",r.read(0xfff5),(nl-1)&1);record(tag+"/stack",r.minSP,251);r.close()
  }
  }
  }
 }
 rows.Flush();must(rows.Error());must(f.Close());fmt.Printf("STRESS checks=%d fails=%d\n",checks,fails);if fails>0{os.Exit(2)}
}
