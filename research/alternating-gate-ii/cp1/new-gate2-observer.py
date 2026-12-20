"""Build the passive native observer with compact full-cadence output."""
from pathlib import Path
import sys
a=Path(sys.argv[1]).read_text()
a=a.replace('previousLive    bool', '''previousLive    bool
 previousGate int
 gateMetrics map[string]int
''')
a=a.replace('lines: make(map[int]int)}', 'lines: make(map[int]int),gateMetrics:map[string]int{}}')
s=r"""
 if l.count>=5 && live {
    side:=ram[0x76]
    dl:=ram[76]
    k:=0
    if side==32 { k+=2 } else if side!=0 { l.gateMetrics["invalidSide"]++ }
    if ram[75]&64!=0 { k++ }
    l.gateMetrics[fmt.Sprintf("phase%d",k)]++
    if l.previousLive && k!=l.previousGate {
        l.gateMetrics[fmt.Sprintf("transition%d%d",l.previousGate,k)]++
        if k!=(l.previousGate+1)%4 {l.gateMetrics["outOfOrder"]++}
        if ram[69]!=0 {l.gateMetrics["outOfEpoch"]++}
        if k&1!=0 && (dl&0x78)!=104 || k&1==0 && (dl&0x78)!=0 {l.gateMetrics["badCounter"]++}
        fmt.Fprintf(l.out,"%d\t%d\t%x\n",l.count,f.TotalScanlines,ram)
    }
    if ram[69]==0 && k&1==0 && dl&0xf8==96 && l.previousLive {
        fmt.Fprintf(l.out,"%d\t%d\t%x\n",l.count,f.TotalScanlines,ram)
    }
    if ram[75]&48==0 && ((int(ram[67]>>3&3)+int(ram[68]>>3&3)+3-int((ram[74]>>4&1)+(ram[74]>>5&1)+(ram[74]>>6&1)))==9) {
        l.gateMetrics["naturalFullLoad"]++
    }
    l.previousGate=k
 }
"""
a=a.replace('\tvar err error\n\tif !l.summary',s+'\n\tvar err error\n\tif !l.summary',1)
p=a.index('"active": l.active')
a=a[:p]+'"gate_metrics":l.gateMetrics, '+a[p:]
Path(sys.argv[2]).write_text(a)
