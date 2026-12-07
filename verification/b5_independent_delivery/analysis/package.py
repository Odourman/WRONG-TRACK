import pathlib,zipfile,hashlib,json
D=pathlib.Path(__file__).parent;R=D.parent
sha=lambda x:hashlib.sha256(x).hexdigest()
files={}
# Exact raw CI artifacts; no duplicate extracted CI data or host cache.
for p in R.glob('WT_Independent_*.zip'):files[p.name]=p
for n in ['FINAL_REPORT_TO_MAIN_B5_INDEPENDENT.md','SOLUTION_MATRIX_48_B5_INDEPENDENT.md','SOLUTION_MATRIX_48_B5_INDEPENDENT.csv','SOLUTION_MATRIX_48_CONVERGENCE.csv','FINAL_CONVERGENCE_REPORT.md']:
 p=R/n;assert p.is_file();files[n]=p
for p in D.iterdir():
 if p.is_file() and p.suffix!='.pyc':files[str(p.relative_to(R))]=p
for sub in ['build','decoder_fixture0','decoder_fixture1','smoke']:
 for p in (D/sub).rglob('*'):
  if p.is_file() and 'home' not in p.relative_to(D).parts:files[str(p.relative_to(R))]=p
# Original dependencies for local replay scripts. Preserve exact paths.
for rel in ['convergence/logic_ext.c','convergence/B1/production/graphs.json','convergence/B1.bin']:
 p=R/rel;assert p.exists(),rel;files[rel]=p
for sub in ['convergence/CI_B5','convergence/CI_B1']:
 for p in (R/sub).rglob('*'):
  if p.is_file() and (p.name.endswith('.inputs.bin') or p.name=='pv-state.csv' or p.name in ['rom.bin','bank0.sym','bank1.sym','bank2.sym','bank3.sym']):files[str(p.relative_to(R))]=p
# local raw CI readback and reproduction notes
notes='''# Evidence layout\n\nExtract at an isolated root. Each exact CI ZIP has its original SHA256SUMS.txt. Expand WT_Independent_B5.zip to verification_b5/ci_B5, WT_Independent_B4.zip to verification_b5/ci_B4, WT_Independent_Fixtures_B5.zip to verification_b5/ci_Fixtures_B5, WT_Independent_Fixtures_B4.zip to verification_b5/ci_Fixtures_B4, WT_Independent_Natural.zip to verification_b5/CI_Natural, WT_Independent_Stress.zip to verification_b5/CI_Stress, WT_Independent_RESET.zip to verification_b5/CI_RESET. The two actual longplays are pv-nine/longplay.mp4 in B5 and RESET. Use exact original reference ZIPs in intake.json if rerunning audit_intake.py; source inputs for timing and model are retained under convergence/. Approved Atari toolchain V1 is external to this package, use the common Drive folder and original bootstrap. Host-specific absolute paths in shell scripts and historical stock debugger commands may need rebasing; cold/reset stock debugger attempt was not qualified. Diagnostic graph fixture binaries are NOT B5. No game code modified by verification.\n'''
# Archive source and small raw results separately in GitHub as text.
selected={}
for p in sorted(D.iterdir()):
 if p.is_file() and p.suffix in ['.py','.c','.json','.csv'] and p.stat().st_size<=200000:
  selected['analysis/'+p.name]=p.read_text(encoding='utf-8-sig')
selected['analysis/REPRODUCE.md']=notes
selected['analysis/RAW_CI_ARCHIVE_INDEX.json']=(D/'new_ci_manifest_audit.json').read_text()
# Include exact actual targeted CSV records and TIA windows, plus summaries in GitHub.
for sub,ns in [('CI_Natural',['natural-witness-results.csv','fixtures.log']),('CI_Stress',['stress-timer-results.csv','fixtures.log']),('CI_RESET/pv-nine',['pv-nine.json','tia_write_windows.json','alignment.json'])]:
 for n in ns:
  p=D/sub/n;selected['raw/'+sub.replace('/','_')+'/'+n]=p.read_text()
for sub in ['ci_B5','ci_B4']:
 for p in (D/sub).rglob('*.json'):
  selected['raw/'+str(p.relative_to(D))]=p.read_text()
(R/'B5_INDEPENDENT_GITHUB_SOURCE_TRANSFER.json').write_text(json.dumps(selected,ensure_ascii=False),encoding='utf-8')
manifest={k:sha(p.read_bytes()) for k,p in sorted(files.items())};manifest['REPRODUCE.md']=sha(notes.encode())
manifesttext=''.join(f'{v}  {k}\n' for k,v in sorted(manifest.items()))
zipout=R/'WRONG_TRACK_INTEGRATED_VERIFICATION_I_EVIDENCE.zip'
with zipfile.ZipFile(zipout,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for k,p in sorted(files.items()):z.write(p,k)
 z.writestr('REPRODUCE.md',notes);z.writestr('SHA256SUMS.txt',manifesttext)
with zipfile.ZipFile(zipout) as z:
 assert z.testzip() is None
 for k,v in manifest.items():assert sha(z.read(k))==v
(R/'WRONG_TRACK_INTEGRATED_VERIFICATION_I_EVIDENCE.sha256.txt').write_text(f'{sha(zipout.read_bytes())}  {zipout.name}\n')
print('archive',zipout.stat().st_size,'manifest entries',len(manifest),'sha',sha(zipout.read_bytes()),'source transfer',len(selected))
