#!/usr/bin/env python3
"""Recover the exact seven-byte B2 change from verified B1. Native build evidence is in Drive archive."""
from pathlib import Path
import hashlib, sys
a=bytearray(Path(sys.argv[1]).read_bytes())
assert len(a)==16384 and hashlib.sha256(a).hexdigest()=="9514010a28cc61c08fa62c14da1240e8aa8b86fbfaef1fd41cac7a573842baa8"
for offset, old, new in [[1370,195,203],[1374,195,203],[1376,195,203],[1380,195,203],[1884,207,195],[1890,207,203],[1892,195,203]]:
    assert a[offset]==old
    a[offset]=new
assert hashlib.sha256(a).hexdigest()=="f72254ec7cbb5555a77ecbc4ea644b45ee432569c777362304b25af1102afb70"
Path(sys.argv[2]).write_bytes(a)
