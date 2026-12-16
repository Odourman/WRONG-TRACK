from pathlib import Path
import subprocess, shutil, hashlib, difflib, json
R=Path(__file__).parent
S=R/'base/W2d'; D=R/'evidence'; DASM=R/'kit/kit/bin/dasm'

def replace(s,old,new):
 assert s.count(old)==1, (old,s.count(old))
 return s.replace(old,new)

def build(name,arm):
 d=D/name;d.mkdir(exist_ok=True)
 s=(S/'bank0.asm').read_text()
 # Preserve original all addresses outside explicitly replaced regions.
 s=replace(s,'TouchCount=$d7\nEnvCount=$d8','TouchCount=$d7\nEnvCount=$d8\nRailPtr=$d7 ; phase-local alias, after ArtPtr to last board row')
 s=replace(s,'''        lda Lives
        and #$40
        beq Open
        lda #>Closed
        bne SetRail
Open:   lda #>Rail1
SetRail:sta From+1
        bne Wait
ArtPtr:''','''        jmp AGSelectRail
        org $f135
ArtPtr:''')
 s=replace(s,'''WEvenPre: lda (Ptr0),y
        sta $02
        sta $1b
        lda (Ptr1),y
        sta $1c
        lda #$2a
        sta $08
        lda (From),y''','''WEvenPre: lda (Ptr0),y
        sta $02
        sta $1b
        lda (Ptr1),y
        sta $1c
        lda #$2a
        sta $08
        lda (RailPtr),y''')
 # Existing From low zeroed before ArtPtr. Only the special band reads From.
 orig=(S/'bank0.bin').read_bytes()
 a=s.index('        org $f51c\n');b=s.index('WEvenTail:',a)
 s=s[:a]+'''        org $f51c
AGSelectRail:
        lda #0
        sta RailPtr
        lda #>Closed
        sta RailPtr+1
        bit Lives
        bvc AGOpen
        bit Joy1
        bpl AGSetRail
        lda #6
        sta From
AGOpen: lda #>Rail1
AGSetRail:sta From+1
        jmp Wait
; Side is toggled once, and only on a real closed -> open transition.
AGOpenGate:
        bit Lives
        bvc AGOpenDone
        lda Joy1
        eor #$80
        sta Joy1
        lda Lives
        and #$bf
        sta Lives
AGOpenDone:rts
        org $f55a
        .byte '''+','.join('$%02x'%x for x in orig[0x55a:0x564])+f'''
        org $f564
AGOuterMask: .byte $fb,${arm:02x},$fb,$08,$cb,$08
        org $f56a
; All phase12 gate-hit consumers normalize B via XOR2, no changes to history.
AGGateEvents:
        lda Hist0+4
        bit Joy1
        bpl AGEA0
        eor #2
AGEA0:  cmp #66
        beq AGEHit0
        cmp #72
        bne AGECheck1
AGEHit0:inc Tmp0
AGECheck1:lda Hist1+4
        bit Joy1
        bpl AGEA1
        eor #2
AGEA1:  cmp #66
        beq AGEHit1
        cmp #72
        bne AGEDone
AGEHit1:lda Tmp0
        ora #2
        sta Tmp0
AGEDone:jmp UEFresh
        org $f5a4
'''+s[b:]
 s=replace(s,'''        org $f7c0
        org $f7c0''','''        org $f7b0
LengthSum: .byte 0,1,2,3,1,2,3,4,2,3,4,5,3,4,5,6
        org $f7c0''')
 a=s.index('        lda Hist0+4\n',s.index('UEGateTest:'));b=s.index('UEFresh:',a)
 s=s[:a]+'''        jmp AGGateEvents
        org $fc5e
'''+s[b:]
 s=replace(s,'''GateOpen:lda Lives
        and #$bf
        sta Lives
        rts
GateGuard:
        lda Lives
        and #$bf
        sta Lives''','''GateOpen:jmp AGOpenGate
GateGuard:
        ; count=13 is only reached from open count=12. No need to clear closed.
        lda #0
        bit Joy1
        bpl AGGuardMask
        lda #2
AGGuardMask:sta Tmp3''')
 # exact original guard coverage including all reserved nodes
 a=s.index('GateSeat0:');b=s.index('GateClose:',a)
 guard=s[a:b]
 for label in ('        lda Hist0+4','GateScan0:lda Hist0,x','        lda Hist1+4','GateScan1:lda Hist1,x'):
  assert guard.count(label)==1
  guard=guard.replace(label,label+'\n        eor Tmp3')
 s=s[:a]+guard+s[b:]
 s=replace(s,'''GateClose:lda Lives
        ora #$40
        sta Lives
GateBlocked:rts
; Cold ready screen: 3 VSYNC + 37 blank + 192 visible + 30 overscan.
; All waits are WSYNC based; sample fire after the complete ready frame.
LengthSum: .byte 0,1,2,3,1,2,3,4,2,3,4,5,3,4,5,6''','''GateClose:lda Lives
        ora #$40
        sta Lives
        rts
GateBlocked:
        ; Restore count12, preserve low event bits. Retry on next legal commit.
        lda Delay
        sec
        sbc #8
        sta Delay
        rts
; Cold ready screen: 3 VSYNC + 37 blank + 192 visible + 30 overscan.
; All waits are WSYNC based; sample fire after the complete ready frame.''')
 (d/'bank0.asm').write_text(s)
 for i in [1,2]:shutil.copyfile(S/f'bank{i}.asm',d/f'bank{i}.asm')
 s=(S/'bank3.asm').read_text()
 s=replace(s,'''CanAttach:sta CGNode
        lda Lives
        and #$40
        beq CGCheck0
        lda CGNode
        cmp #66''','''CanAttach:sta CGNode
        bit Lives
        bvc CGCheck0
        bit Joy1
        bpl CGGateA
        eor #2
CGGateA:cmp #66''')
 # Keep all indexed tables except small length LUT at original page locations.
 s=replace(s,'''SlotMask:
        .byte $01,$02,$04,$08,$10,$20,$40,$80,$80,$40,$20,$10,$08,$04,$02,$01
        align 256''','''SlotMask:
        .byte $01,$02,$04,$08,$10,$20,$40,$80,$80,$40,$20,$10,$08,$04,$02,$01
        org $f2ea
CGCountLUT:
        .byte $00,$00,$01,$02,$00,$01,$02,$03,$01,$02,$03,$04,$02,$03,$04,$05
        align 256''')
 s=replace(s,'''CGCountLUT:
        .byte $00,$00,$01,$02,$00,$01,$02,$03,$01,$02,$03,$04,$02,$03,$04,$05
CGClearLo:''','''        org $fe55
CGClearLo:''')
 (d/'bank3.asm').write_text(s)
 for i in range(4):
  p=subprocess.run([str(DASM),f'bank{i}.asm','-f3',f'-obank{i}.bin',f'-lbank{i}.lst',f'-sbank{i}.sym'],cwd=d,capture_output=True,text=True)
  (d/f'build{i}.log').write_text(p.stdout+p.stderr)
  if p.returncode:raise RuntimeError((name,i,p.stdout,p.stderr))
  assert (d/f'bank{i}.bin').stat().st_size==4096
 rom=b''.join((d/f'bank{i}.bin').read_bytes() for i in range(4));(d/'game.bin').write_bytes(rom)
 diff=[]
 for i in range(4):diff.extend(difflib.unified_diff((S/f'bank{i}.asm').read_text().splitlines(True),(d/f'bank{i}.asm').read_text().splitlines(True),f'FR1-W/bank{i}.asm',f'{name}/bank{i}.asm'))
 (d/'FR1-W_delta.diff').write_text(''.join(diff))
 result={'name':name,'sha256':hashlib.sha256(rom).hexdigest(),'size':len(rom),'bank_diff':[sum(x!=y for x,y in zip((S/f'bank{i}.bin').read_bytes(),(d/f'bank{i}.bin').read_bytes())) for i in range(4)]}
 (d/'identity.json').write_text(json.dumps(result,indent=2));print(result)
if __name__=='__main__':
 import sys
 build('AG1-M',0x78)
 # full-width variant not built until native mirror proof, per binding G2
 if '--full' in sys.argv:build('AG1-F',0xf8)
