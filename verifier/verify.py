#!/usr/bin/env python3
"""Black-box verifier: reads only public contract files/markers, not game internals beyond contract."""
import pathlib,sys,csv,json,re
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '.')
checks=[]
def ck(name,ok):checks.append((name,bool(ok)));print(('PASS' if ok else 'FAIL'),name)
html=(root/'solution/index.html').read_text() if (root/'solution/index.html').exists() else ''
ck('solution_exists',len(html)>2000)
ck('seed_20261227','20261227' in html)
ck('three_levels_12_waves',all(s in html for s in ['S01','S02','S03']) and len(re.findall(r'waves:4(?=,hp)',html))==3)
ck('four_towers',all(s in html for s in ['pulse','frost','rail','nova']))
ck('economy_and_upgrade','gold' in html and 'upgrade' in html)
ck('local_save','localStorage' in html and 'starport-save-v1' in html)
idx=list(csv.DictReader(open(root/'index.csv'))) if (root/'index.csv').exists() else []
ck('index_rows_v1_scenes',len(idx)>=3 and all(r['version']=='v1.0' for r in idx))
traj=json.loads((root/'trajectory/trajectory.json').read_text()) if (root/'trajectory/trajectory.json').exists() else {}
ck('trajectory_aligned',traj.get('version')=='v1.0' and len(traj.get('frames',[]))>=3 and all('t' in f and 'action' in f and 'result' in f for f in traj['frames']))
rev=(root/'reviews/review.md').read_text() if (root/'reviews/review.md').exists() else ''
ck('review_locatable','v1.0' in rev and 'S01' in rev)
lic=(root/'LICENSE-NOTICE.md').read_text() if (root/'LICENSE-NOTICE.md').exists() else ''
ck('license_notice','AI' in lic and '原创' in lic)
print('RESULT','PASS' if all(v for _,v in checks) else 'FAIL',f"{sum(v for _,v in checks)}/{len(checks)}")
sys.exit(0 if all(v for _,v in checks) else 1)
