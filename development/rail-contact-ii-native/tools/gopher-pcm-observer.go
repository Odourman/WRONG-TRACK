package main

import (
	"bufio"
"crypto/sha256"
"hash"
"encoding/hex"
	"encoding/json"
	"fmt"
	"github.com/jetsetilly/gopher2600/cartridgeloader"
	"github.com/jetsetilly/gopher2600/debugger/govern"
	"github.com/jetsetilly/gopher2600/environment"
	"github.com/jetsetilly/gopher2600/hardware"
	"github.com/jetsetilly/gopher2600/hardware/riot/ports"
	"github.com/jetsetilly/gopher2600/hardware/riot/ports/plugging"
	"github.com/jetsetilly/gopher2600/hardware/television"
	"github.com/jetsetilly/gopher2600/hardware/television/frameinfo"
 "github.com/jetsetilly/gopher2600/hardware/television/signal"
	"os"
	"strconv"
)


// Passive renderer: raw emulated TIA color byte per visible clock.
type pixels struct{ w *bufio.Writer; p []byte; have bool }
func (r *pixels) Reset(){r.have=false}
func (r *pixels) EndRendering()error{return nil}
func (r *pixels) NewScanline(int)error{return nil}
func (r *pixels) NewFrame(f frameinfo.Current)error{
 if !r.have {return nil}; r.have=false; _,e:=r.w.Write(r.p);return e
}
func (r *pixels) SetPixels(s []signal.SignalAttributes,last int)error{
 for i:=range r.p {r.p[i]=255}
 for i:=0;i<=last&&i<len(s);i++{v:=s[i]; if v.Index==signal.NoSignal||v.VBlank||v.VSync{continue}
 y,x:=i/228,i%228
 if y<262&&x>=68 {r.p[y*160+x-68]=byte(v.Color)}}
 r.have=true;return nil
}

type audioCapture struct { h hash.Hash; n int; b []byte }
func (a *audioCapture) Reset(){ a.n=0; a.h.Reset() }
func (a *audioCapture) EndMixing()error{return nil}
func (a *audioCapture) SetAudio(samples []signal.AudioSignalAttributes) error {
 a.b=a.b[:0]
 for _,p:=range samples {a.b=append(a.b, p.AudioChannel0,p.AudioChannel1)}
 a.n+=len(samples)
 _,e:=a.h.Write(a.b);return e
}
type listener struct {
	console         *hardware.VCS
	out             *bufio.Writer
	count, length   int
	summary         bool
	guardErrors     int
	active, matches int
	previousLive    bool
	lines           map[int]int
}

func (l *listener) NewFrame(f frameinfo.Current) error {
	if l.count == l.length {
		return nil
	}
	ram := l.console.Mem.RAM.RAM
	live := (ram[75]&3) != 0 && (ram[75]&12) != 0
	if l.count >= 5 {
		l.lines[f.TotalScanlines]++
		for _, x := range ram[111:116] {
			if x != 0xa5 {
				l.guardErrors++
				break
			}
		}
		if live {
			l.active++
		}
		if l.previousLive && !live {
			l.matches++
		}
	}
	var err error
	if !l.summary || l.count%1024 == 0 || l.previousLive != live {
		_, err = fmt.Fprintf(l.out, "%d\t%d\t%x\n", l.count, f.TotalScanlines, ram)
	}
	l.previousLive = live
	l.count++
	return err

}
func must(e error) {
	if e != nil {
		panic(e)
	}
}
func main() {
	if len(os.Args) != 4 {
		panic("gopher-paired ROM INPUT_AB TRACE")
	}
	tape, e := os.ReadFile(os.Args[2])
	must(e)
	if len(tape)%2 != 0 || len(tape) == 0 {
		panic("input must be nonempty pairs")
	}
	output, e := os.Create(os.Args[3])
	must(e)
	defer output.Close()
	buf := bufio.NewWriterSize(output, 1<<20)
	defer buf.Flush()
	beam, _ := strconv.Atoi(os.Getenv("WT_BEAM_FROM"))
	var tia *bufio.Writer
	if os.Getenv("WT_TIA") == "1" {
		f, e := os.Create(os.Args[3] + ".tia")
		must(e)
		defer f.Close()
		tia = bufio.NewWriterSize(f, 1<<20)
		defer tia.Flush()
	}
	tv, e := television.NewTelevision("NTSC")
	must(e)
	tv.SetFPSLimit(false)
 audio:=&audioCapture{h:sha256.New()}
 tv.AddAudioMixer(audio)
	vcs, e := hardware.NewVCS(environment.MainEmulation, tv, nil, nil)
	must(e)
	cart, e := cartridgeloader.NewLoaderFromFilename(os.Args[1], "F6", "AUTO", nil)
	must(e)
	must(vcs.AttachCartridge(cart, nil))
	l := &listener{console: vcs, out: buf, length: len(tape) / 2, summary: os.Getenv("WT_SUMMARY") == "1", lines: make(map[int]int)}
	tv.AddFrameTrigger(l)
 if os.Getenv("WT_PIXELS")=="1" {
  f,e:=os.Create(os.Args[3]+".pixels");must(e);defer f.Close()
  wr:=bufio.NewWriterSize(f,1<<20);defer wr.Flush()
  tv.AddPixelRenderer(&pixels{w:wr,p:make([]byte,160*262)})
 }
	previous := [2]byte{}
	frame := -1
	var minSP byte = 255
	ready := false
	owner := [2]plugging.PortID{plugging.PortLeft, plugging.PortRight}
	send := func(who plugging.PortID, key ports.Event, data ports.EventData) error {
		handled, e := vcs.Input.HandleInputEvent(ports.InputEvent{Port: who, Ev: key, D: data})
		if e == nil && !handled {
			return fmt.Errorf("unhandled event %v", key)
		}
		return e
	}
	type binding struct {
		flag byte
		key  ports.Event
	}
	bindings := []binding{{1, ports.Fire}, {16, ports.Up}, {32, ports.Down}, {64, ports.Left}, {128, ports.Right}}
	panel := []binding{{4, ports.PanelReset}, {8, ports.PanelSelect}}
	banks := map[string]int{}
	bank := vcs.Mem.Cart.GetBank(0x1000).Number
	waitPc, _ := strconv.ParseUint(os.Getenv("WT_WAIT_PC"), 16, 16)
	overPc, _ := strconv.ParseUint(os.Getenv("WT_OS_PC"), 16, 16)
	lastCount := map[uint16]int{}
	rv, ro := map[byte]int{}, map[byte]int{}
	vblank, vsync := map[int]int{}, map[int]int{}
	must(vcs.Run(func() (govern.State, error) {
		if tia != nil && vcs.Mem.LastCPUWrite {
			a := vcs.Mem.LastCPUAddressMapped
			if (a >= 0x15 && a <= 0x1a) || (beam > 0 && l.count >= beam && (a <= 2 || (a >= 0x294 && a <= 0x297))) {
				at := tv.GetCoords()
				fmt.Fprintf(tia, "%d\t%d\t%d\t%02x\t%02x\t%04x\n", at.Frame, at.Scanline, at.Clock, a, vcs.Mem.LastCPUData, vcs.CPU.LastResult.Address)
			}
		}
		if waitPc != 0 && l.count >= 5 {
			r := vcs.CPU.LastResult.Address
			addr := vcs.Mem.LastCPUAddressMapped
			value := vcs.Mem.LastCPUData
			if !vcs.Mem.LastCPUWrite && addr == 0x284 && (r == uint16(waitPc) || r == uint16(overPc)) && lastCount[r] != l.count {
				lastCount[r] = l.count
				if r == uint16(waitPc) {
					rv[value]++
				} else {
					ro[value]++
				}
			}
			if r==0xffd8 && vcs.Mem.Cart.GetBank(0x1000).Number==3 && os.Getenv("WT_POSE")=="1" && lastCount[0xffd8]!=l.count {
                lastCount[0xffd8]=l.count
                m:=vcs.Mem.RAM.RAM
                fmt.Fprintf(os.Stderr,"POSE\t%d\t%x\t%x\t%x\t%x\t%x\n",l.count,m[57:67],m[98:107],m[67:69],m[74:75],m[89:98])
            }
            if vcs.Mem.LastCPUWrite && addr==1 && value==0 && r==uint16(waitPc+6) {
                at:=tv.GetCoords()
                m:=vcs.Mem.RAM.RAM
                if os.Getenv("WT_MOTIONLOG")=="1" && at.Scanline<60 {
                   fmt.Fprintf(os.Stderr,"MOTION\t%d\t%d\t%02x\t%02x\t%x\t%x\t%x\n",l.count,at.Scanline,m[69],m[75],m[0:19],m[19:38],m[38:57])
                }
                if os.Getenv("WT_FAIRLOG")=="1" {
                  fmt.Fprintf(os.Stderr,"FAIR\t%d\t%d\t%02x\t%02x\t%02x\t%02x\t%02x\t%02x\t%02x\t%02x\t%02x\t%02x\t%02x\t%02x\n", l.count,at.Scanline,m[75],m[81],m[82],m[83],m[84],m[85],m[86],m[68],m[91],m[92],m[93],m[94])
                }
            }
            if vcs.Mem.LastCPUWrite && (addr == 0 || addr == 1) {
				at := tv.GetCoords()
				if addr == 0 && value == 2 && lastCount[0] != l.count {
					vsync[at.Scanline]++
					lastCount[0] = l.count
				}
				if addr == 1 && value == 0 && at.Scanline < 60 && lastCount[1] != l.count {
					vblank[at.Scanline]++
					lastCount[1] = l.count
				}
			}
		}
		now := vcs.Mem.Cart.GetBank(0x1000).Number
		if now != bank {
			r := vcs.CPU.LastResult
			if r.InstructionData != uint16(0xfff6+now) || r.Defn == nil || (r.Defn.Operator.String() != "bit" && r.Defn.Operator.String() != "lda" && r.Defn.Operator.String() != "sta") {
				return govern.Ending, fmt.Errorf("nonstandard F6 transition %d:%04x -> %d from %04x", bank, r.Address, now, r.InstructionData)
			}
			banks[fmt.Sprintf("%d:%04x>%d", bank, r.Address, now)]++
			bank = now
		}
		sp := vcs.CPU.SP.Value()
		if sp == 255 {
			ready = true
		}
		if ready && sp < minSP {
			minSP = sp
		}
		if vcs.CPU.Jammed {
			return govern.Ending, fmt.Errorf("jam at frame %d", l.count)
		}
		if l.count == l.length {
			return govern.Ending, nil
		}
		if frame == l.count {
			return govern.Running, nil
		}
		frame = l.count
		for i := range previous {
			new := tape[2*frame+i]
			for _, b := range bindings {
				if (new^previous[i])&b.flag == 0 {
					continue
				}
				on := new&b.flag != 0
				var value ports.EventData = on
				if b.flag != 1 {
					value = ports.DataStickFalse
					if on {
						value = ports.DataStickTrue
					}
				}
				if e := send(owner[i], b.key, value); e != nil {
					return govern.Ending, e
				}
			}
			if i == 0 {
				for _, b := range panel {
					if (new^previous[i])&b.flag != 0 {
						if e := send(plugging.PortPanel, b.key, new&b.flag != 0); e != nil {
							return govern.Ending, e
						}
					}
				}
			}
			previous[i] = new
		}
		return govern.Running, nil
	}))
	fmt.Fprintf(os.Stderr,"TIA_AUDIO_SAMPLE_PAIRS %d SHA256 %s\n",audio.n,hex.EncodeToString(audio.h.Sum(nil)))
 must(json.NewEncoder(os.Stdout).Encode(map[string]any{"frames": l.count, "stack": 255 - int(minSP), "gateways": banks, "scanlines": l.lines, "guard_errors": l.guardErrors, "active": l.active, "matches": l.matches, "vblank_initial_intim": rv, "overscan_initial_intim": ro, "vblank_clear_lines": vblank, "vsync_rise_lines": vsync}))
}
