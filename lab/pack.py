from pathlib import Path
p=Path('lab/evidence')
b=(p/'bank.bin').read_bytes()
assert len(b)==4096,len(b)
banks=[]
for i in range(4):
    a=bytearray(b)
    a[0xff5]=i
    banks.append(a)
rom=b''.join(banks)
assert len(rom)==16384 and len(set(map(bytes,banks)))==4
(p/'WRONG_TRACK_GRID_NTSC.bin').write_bytes(rom)
