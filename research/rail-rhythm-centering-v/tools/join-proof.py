from pathlib import Path
import json,hashlib
expected={0x500+y:m for y,m in ((32,0x40),(80,0x41),(112,0x41),(160,0x40))}
expected.update({x+0x200:m for x,m in tuple(expected.items())})
pairs=[('F_MITT_REN_VAKT','G_MITT_GL_KNUT'),('E_MITT_VAKT','H_MITT_GL_KNUT'),('A_JAMN_RYTM','K_JAMN_GL_KNUT'),('B_LUFTIG_RYTM','L_LUFTIG_GL_KNUT')]
res={}
for x,y in pairs:
 a,b=[(Path('variants')/i/'build/WRONG_TRACK_NTSC_F6.bin').read_bytes() for i in (x,y)]
 actual={i:(m^n) for i,(m,n) in enumerate(zip(a,b)) if m!=n}
 assert len(a)==len(b)==16384 and actual==expected and all(b[i]==a[i]&~m for i,m in actual.items())
 # Keep target four-clock cell on the same axis used by the centered loco
 # and by the existing narrow car; only printed junction shoulders disappear.
 for base in (0x500,0x700):
  for row in (32,80,112,160):
   assert b[base+row]&0xc0==0x80
   if row in (80,112):assert b[base+row]&3==2
 res[y]={'sha256':hashlib.sha256(b).hexdigest(),'parent_sha':hashlib.sha256(a).hexdigest(),'rom_diff':[[f'{i+0xf000:04x}',m] for i,m in sorted(actual.items())]}
print(res);Path('notes/JUNCTION_ROM_PROOF.json').write_text(json.dumps(res,indent=2))
