package main

import (
	"bufio"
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
	"os"
)

type listener struct {
	console       *hardware.VCS
	out           *bufio.Writer
	count, length int
}

func (l *listener) NewFrame(f frameinfo.Current) error {
	if l.count == l.length {
		return nil
	}
	ram := l.console.Mem.RAM.RAM
	_, err := fmt.Fprintf(l.out, "%d\t%d\t%x\n", l.count, f.TotalScanlines, ram)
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
	tv, e := television.NewTelevision("NTSC")
	must(e)
	tv.SetFPSLimit(false)
	vcs, e := hardware.NewVCS(environment.MainEmulation, tv, nil, nil)
	must(e)
	cart, e := cartridgeloader.NewLoaderFromFilename(os.Args[1], "F6", "AUTO", nil)
	must(e)
	must(vcs.AttachCartridge(cart, nil))
	l := &listener{console: vcs, out: buf, length: len(tape) / 2}
	tv.AddFrameTrigger(l)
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
	must(vcs.Run(func() (govern.State, error) {
		now := vcs.Mem.Cart.GetBank(0x1000).Number
		if now != bank {
			r := vcs.CPU.LastResult
			if r.InstructionData != uint16(0xfff6+now) || r.Defn == nil || (r.Defn.Operator.String() != "bit" && r.Defn.Operator.String() != "lda") {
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
	must(json.NewEncoder(os.Stdout).Encode(map[string]any{"frames": l.count, "stack": 255 - int(minSP), "gateways": banks}))
}
