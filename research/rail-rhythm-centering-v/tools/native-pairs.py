from pathlib import Path
import json
n=Path('/tmp/wt-motion-v-native');out={}
for a,b in [('G_MITT_GL_KNUT','F_MITT_REN_VAKT'),('K_JAMN_GL_KNUT','A_JAMN_RYTM'),('L_LUFTIG_GL_KNUT','B_LUFTIG_RYTM')]:
  pairs={}
  for ref in sorted(n.glob(a+'.*.gopher.json')):
    t=ref.name[len(a)+1:-len('.gopher.json')]; x=f'{a}.{t}'; y=f'{b}.{t}'
    if not ref.stat().st_size:continue
    for ext in ('.gopher.json','.gopher.log','.tsv','.tsv.tia','.stella/ram.tsv'):
      p,q=n/(x+ext),n/(y+ext)
      assert p.read_bytes()==q.read_bytes(),(p,q)
    s=json.loads(ref.read_bytes());assert s['guard_errors']==0 and set(s['scanlines'])=={'262'}
    pairs[t]={'ram_diagnostics_tia_beam_logs_byteidentical':True,'native':s}
  out[a]={'reference':b,'pairs':pairs}
Path('notes/NATIVE_JUNCTION_EQUIVALENCE.json').write_text(json.dumps(out,indent=2))
