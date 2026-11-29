from pathlib import Path
import sys, hashlib
p=Path(sys.argv[1]); b=Path(sys.argv[2]).read_bytes()
assert len(b)==4096,len(b)
rom=b''.join(b[:0xff5]+bytes([i])+b[0xff6:] for i in range(4))
assert len(rom)==16384
p.write_bytes(rom)
print(hashlib.sha256(rom).hexdigest(),p)
