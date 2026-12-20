from pathlib import Path
import gzip,json
out={}
for d,names in [('a',('A_WIDTH_DISABLED','A_WIDTH_CLEAR_DISABLED')),('pulse',('A_PULSE_OFF',)),('pose',('A_POSE_NOHMOVE','A_POSE_HMOVE'))]:
 source=Path('/tmp/wt-ball-ii-'+d)
 for r in sorted(set(p.name.split('.')[0] for p in source.glob('*.G.gopher.json'))):
  for v in names:
   def file(x):return source/f'{r}.{x}'
   eq={};g=json.loads(file('G.gopher.json').read_text())
   for ex in ('tsv','tsv.pixels','tsv.tia','gopher.json','stella/pixels.sha256','stella/ram.tsv'):
    f,g2=file('G.'+ex),file(v+'.'+ex)
    if f.exists() and g2.exists():eq[ex]=f.read_bytes()==g2.read_bytes()
   if d=='a' and r=='old':
    a=Path('evidence/old.G.tsv.tia.gz');b=Path(f'evidence/old.{v}.tsv.tia.gz')
    eq['all_traced_beam_audio_writes']=gzip.open(a,'rb').read()==gzip.open(b,'rb').read()
   if v=='A_POSE_HMOVE':assert [k for k in eq if not eq[k]]==['tsv.pixels']
   else:assert all(eq.values()),(v,r,eq)
   assert set(g['scanlines'])=={'262'} and g['guard_errors']==0
   out.setdefault(v,{})[r]={'frames_total':g['frames'],'frames_mature':g['scanlines']['262'],'stella_hashes':sum(1 for _ in file(v+'.stella/pixels.sha256').open()),'gopher_sampled_pixel_frames':file(v+'.tsv.pixels').stat().st_size//41924,'matching':eq}
Path('evidence/CONTROL_RESULTS.json').write_text(json.dumps(out,indent=2))
for k,v in out.items():print(k,[(f,sum(z[f] for z in v.values())) for f in ('frames_total','frames_mature','stella_hashes','gopher_sampled_pixel_frames')])
