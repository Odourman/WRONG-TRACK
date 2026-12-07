import zipfile,hashlib,pathlib,json
D=pathlib.Path(__file__).parent;R=D.parent
expected='781de24c3de965c562c24aef6789fe7092062b85e766f327e2194eb7ee577a48';negative='dd00404a4385de85387361a57bd1856c7b9fd98a3ff09e017cb0cdcd3ad0950f'
out={}
for p in sorted(R.glob('WT_Independent_*.zip')):
 z=zipfile.ZipFile(p);assert z.testzip() is None;rows=z.read('SHA256SUMS.txt').decode().splitlines();
 for row in rows:
  h,f=row.split(maxsplit=1);f=f.strip().lstrip('*').removeprefix('./');assert hashlib.sha256(z.read(f)).hexdigest()==h,f
 sha=hashlib.sha256(z.read('rom.bin')).hexdigest();assert sha==(negative if 'B4' in p.name else expected)
 out[p.name]={'archive_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'entries':len(rows),'rom_sha256':sha}
(D/'new_ci_manifest_audit.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2));print('total',sum(r['entries'] for r in out.values()))
