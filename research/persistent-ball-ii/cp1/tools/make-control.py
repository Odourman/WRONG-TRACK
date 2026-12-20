from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
src=root.parent/'wt-motion-v/variants/G_MITT_GL_KNUT'
for name,clear in [('A_WIDTH_DISABLED',False),('A_WIDTH_CLEAR_DISABLED',True)]:
 dst=root/name
 shutil.copytree(src/'src',dst/'src',dirs_exist_ok=True)
 shutil.copyfile(src/'build.sh',dst/'build.sh')
 p=dst/'src/bank0.asm';t=p.read_text()
 old='ArmInkReturn: lda #0\n        sta $0e\n        sta $0f\n        sta $0d\n        lda #1\n        sta $0a'
 new=old.replace('lda #1','lda #$21')
 if clear:new=new.replace('sta $0d','sta $1f')
 assert t.count(old)==1
 p.write_text(t.replace(old,new))
