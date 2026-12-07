import zipfile,hashlib,json,re
from pathlib import Path
D=Path(__file__).parent;R=D.parent
sha=lambda x:hashlib.sha256(x).hexdigest()
files={ 'research':('WRONG_TRACK_FINAL_CONVERGENCE_RESEARCH_20261207.zip','2781c1642dc6e8c32cd4cfb3c3d494ad14e11a1bfbce3ccbac9bdc6c9df90339'), 'B5':('WT_Convergence_CI_B5.zip','9c14b9bcc324163ea108a1938d5ea626ebf910f42caaa3ce79e28bcb72193f08'), 'B4':('WT_Convergence_CI_B4_FAILED.zip','cf80bd496da8133cfef290da196bc79abcece83988b8f77422cddfdfbe59ca27'),'B1':('WT_Convergence_CI_B1.zip','2ea00f263e948b5b651fbcf37ba21d939f7f912693ecbdc8d1268c4b9d5f9cc2'),'G2K':('WT_Closure_CI_G2K.zip','898455f0d697aa1092d79de872a43ced894beee5c855581177dc641bd9eede5a'),'G2':('WT_Research_CI_G2.zip',None),'G1T':('WT_Research_CI_G1T.zip',None)}
result={};roms={}
for k,(f,exp) in files.items():
 p=R/f;data=p.read_bytes();assert exp is None or sha(data)==exp
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None
  entries=z.read('SHA256SUMS.txt').decode().splitlines();bad=[]
  for line in entries:
   h,n=line.split(maxsplit=1);n=n.lstrip('*');n=n.removeprefix('./')
   if sha(z.read(n))!=h:bad.append(n)
  assert not bad,(f,bad)
  result[k]={'archive_sha':sha(data),'manifest_entries':len(entries),'rom_sha':sha(z.read('rom.bin')) if 'rom.bin' in z.namelist() else None}
  if 'rom.bin' in z.namelist():roms[k]=z.read('rom.bin')
actual=(D/'build/production/romdev_v/build/WRONG_TRACK_ROMDEV_V_NTSC.bin').read_bytes();assert len(actual)==16384 and actual==roms['B5']
result['native']={'sha':sha(actual),'bank_sha':[sha(actual[i:i+4096]) for i in range(0,16384,4096)]}
for k in roms:
 result[k]['diff_by_bank_vs_B5']=[sum(a!=b for a,b in zip(actual[i:i+4096],roms[k][i:i+4096])) for i in range(0,16384,4096)]
(D/'intake.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
