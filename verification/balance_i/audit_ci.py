import csv,gzip,hashlib,io,json,zipfile,collections
from pathlib import Path
D=Path(__file__).parent
expected={'A1':'e51893e0d5fb920ac61fdbb8e6d038d89eadafcdab60ce6f31aaa1836457fac6','F2':'910b41c80f3d4b25973104e007ae7b9ef44bd27fd43daa3a6a2b96223ebb05ac'}
total=0
for p in sorted((D/'CI').glob('verification-i-*.zip')):
 v,policy=p.stem.removeprefix('verification-i-').split('-',1)
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None
  j=json.loads(z.read(policy+'.json'))
  assert hashlib.sha256(z.read('rom.bin')).hexdigest()==expected[v]==j['rom_sha256']
  assert hashlib.sha256(z.read(policy+'.inputs.bin')).hexdigest()==j['input_sha256']
  a=list(csv.DictReader(io.StringIO(gzip.decompress(z.read(policy+'.csv.gz')).decode())))
  active=[r for r in a if r['screen']=='1']; assert len(active)==j['active_frames']==18750
  assert collections.Counter(r['scanlines'] for r in active)=={'262':18750}
  assert max(int(r['score']) for r in active)==j['max_score']
  assert set(int(r['level']) for r in active)==set(map(int,j['levels']))
  assert all(x==0 for k,x in j.items() if k.endswith('_errors')) and j['tia_boundary_timing_pass']
  total+=len(active)
assert total==600000
print('PASS: 600,000 active frames, all 32 job artifacts')
