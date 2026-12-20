from pathlib import Path
import json,sys
D=Path(sys.argv[1]); variant=sys.argv[2]; J=json.loads(Path(sys.argv[3]).read_text())
ref=(D/'old.G.tsv.tia').read_text().splitlines(); got=(D/f'old.{variant}.tsv.tia').read_text().splitlines()
assert [line.split()[:5] for line in ref]==[line.split()[:5] for line in got]
assert J['stella']['paired_pcm_match'] and not J['stella']['raster_errors']
assert J['gopher']['scanlines']=={'262':890} and J['gopher']['stack']==7
rows=J['stella']['target_raw']
expected=[(395,[72,72,73,74,75,75,76,77,78,78,78,79,80,81,81,82]),(718,[72,72,73,74,75,75,76,77,78,78,78])]
for start,exp in expected:
 for f,x in enumerate(exp,start):
  r=rows[str(f)]; assert r['candidate_ochre_row43'][:4]==list(range(x,x+4)),(f,r,x)
  if f==728: assert r['candidate_ochre_row43'][4:]==r['base_ochre_row43'][4:]==list(range(92,96)),(f,r)
print(json.dumps({'absolute_tia_audio_writes':len(got),'pass':True,'witnesses':expected},indent=2))
