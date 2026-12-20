from pathlib import Path
import sys
p=Path(sys.argv[1])/'src/bank3.asm';s=p.read_text()
a="MotionSingle:\n        eor #$ff\nMotionHave:"
b="MotionSingle:\n        eor #$ff\n        cmp #$7f           ; return Z on the unsafe seam alias: caller keeps its coarse mask\nMotionHave:"
assert s.count(a)==1;p.write_text(s.replace(a,b))
