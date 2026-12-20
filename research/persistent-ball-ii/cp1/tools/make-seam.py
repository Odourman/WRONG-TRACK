from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root/'PERSISTENT_OVERLAY_NOT_REPLACEMENT'
for pixel in range(71,81):
 dst=root/f'PULSE_SEAM_{pixel}'
 shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True);shutil.copyfile(src/'build.sh',dst/'build.sh')
 p=dst/'src/bank0.asm';t=p.read_text()
 t=t.replace('BallPose2:\n        lda #75','BallPose2:\n        lda #'+str(pixel))
 t=t.replace('ArmInkReturn: lda #0\n        sta $0e\n        sta $0f\n        sta $1f','ArmInkReturn: lda #0\n        sta $2a\n        sta $0e\n        sta $0f')
 p.write_text(t)
