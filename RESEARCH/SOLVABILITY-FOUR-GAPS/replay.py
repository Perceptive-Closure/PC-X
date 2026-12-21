"""Local verification of the research package. Run without -O. No network needed."""
from pathlib import Path as P
import csv, collections, hashlib, json, os, re, subprocess, sys, tempfile
if not __debug__: raise RuntimeError('Assertions are required')
R=P(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return p.read_text(encoding='utf-8-sig')
def table(p):
 with (R/p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def command(cwd,cmd,extra=None):
 p=subprocess.run(cmd,cwd=cwd,encoding='utf8',errors='strict',capture_output=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1',**(extra or {})),timeout=4500)
 if p.returncode:raise RuntimeError((cmd,p.returncode,p.stdout[-1800:],p.stderr[-1500:]))
 return p.stdout
py=[sys.executable,'-I','-B','-X','utf8']
def check_manifest(base,fn):
 pairs=[s.split('  ',1) for s in read(base/fn).splitlines()]
 assert len({x[1] for x in pairs})==len(pairs)
 for h,p in pairs:assert sha(base/p)==h,p
 return {p for h,p in pairs}
def files():
 return {p.relative_to(R).as_posix() for p in R.rglob('*') if p.is_file() and p!=R/'ARTIFACTS.sha256' and '__pycache__' not in p.parts}
def integrity():
 entries=check_manifest(R,'ARTIFACTS.sha256')
 assert entries==files(),entries^files()
 assert len(check_manifest(R/'kit','SHA256SUMS.txt'))==229
 check_manifest(R,'dispatch/core.sha256')
 assert sha(R/'held/selector/secret.md')=='db38eb21d59980ad3aa230136c4135102a0d17d2f5090daa8e9007f601d1367e'
 assert sha(R/'held/prediction.md')=='d49af809a099ca735e0a3227ac8f2b67c7b23aa229cad409278c426d9c46c304'
 print('PASS manifest',len(entries),'kit 229, core, held question and prediction',flush=True)
def ledgers():
 jobs=table('JOBS.csv')
 assert len(jobs)==len(set(j['agent'] for j in jobs))==17
 for j in jobs:assert j['status']=='delivered' and j['digest']==sha(R/j['expected'])
 claims=table('CLAIMS.csv')
 assert len(claims)==len(set(c['id'] for c in claims))==309
 reviews=table('REVIEW-JOBS.csv')
 assert len(reviews)==1236 and all(x['status']=='delivered' for x in reviews)
 ids={c['id'] for c in claims}
 assert ids=={c['id'] for c in table('sources/MATRIX.csv')+table('DECISIONS.csv')}
 assert len(table('sources/MATRIX.csv'))==271 and len(table('DECISIONS.csv'))==38
 for c in claims:
  group=c['packet']
  paths=c['input'].split()
  if group in ('PC','T','L','B'):
   exp,names=read(R/paths[0]).strip().split('  ')
   assert exp==c['digest']
   paths=['locks/'+s for s in names.split()]
  assert hashlib.sha256(b''.join((R/p).read_bytes() for p in paths)).hexdigest()==c['digest'],c
  assignments=[a for a in reviews if a['id']==c['id']]
  assert len(assignments)==len({a['agent'] for a in assignments})==4
  assert {a['role'] for a in assignments}=={'PROVE','ATTACK','VERIFY','PRIOR'}
  for a in assignments:
   assert a['digest']==c['digest'] and a['version']==c['version'] and a['agent'] in {j['agent'] for j in jobs}
   for fn in a['files'].split():
    assert (R/fn).stat().st_size>90
    if fn==a['files'].split()[0] and fn.endswith('.md'):assert c['id'].split('-')[0] in read(R/fn),(c['id'],fn)
    if fn.endswith('.csv'):
     matches=[v for v in table(fn) if v['id']==c['id']]
     assert len(matches)==1 and matches[0]['report'].strip()
 for x in table('DECISIONS.csv'):
  for col in ['evidence','proof','attack','verification','comparison']:assert (R/x[col]).is_file(),x[col]
 print('PASS 17 assignments, 309 locked records, 1236 role links, four agent IDs per record. Coverage only.',flush=True)
def fresh():
 answers=[]
 with tempfile.TemporaryDirectory(prefix='fg-check-') as temp:
  for role in 'PQ':
   d=R/'experiments'/role
   v=json.loads(command(temp,py+[str(d/'run.py')]))
   assert v==json.loads(read(d/'raw.json')),role
   answers.append(v)
 assert answers[0]==answers[1]
 z=answers[0]
 assert set(z)==set('RCEODHV') and [len(z[k]) for k in 'RCEOH']==[256,256,11,15,316]
 assert sum(i==x for i,x in enumerate(z['R']))==100
 assert sum(x<y for x,y in z['C'])==28
 assert z['E']==list(range(3,14)) and z['V']==[1]*4
 assert z['O']==[r*(2*n-r-1)//2 for n in range(2,7) for r in range(1,n)]
 assert z['D']==[5984,12] and sum(v is None for k,v in z['H'])==141
 print('PASS two reimplementations, seven blocks, exact saved outputs and pairwise match',flush=True)
 lean=command(R,['lean','+leanprover/lean4:v4.21.0','formal/Core.lean'])
 assert not re.search(r'\b(sorry|admit|axiom|unsafe)\b',read(R/'formal/Core.lean'))
 assert 'sorry' not in lean and lean.count("'Gaps.")==8 and lean.splitlines()==read(R/'logs/formal.txt').splitlines()
 print('PASS eight Lean declarations with recorded axioms',flush=True)
def archive():
 command(R,['git','merge-base','--is-ancestor','5b6b49608166fbea0de0ed45739d1f2484a9e356','HEAD'])
 for row in table('SOURCES.csv'):
  if row['reference']=='kit': assert sha(R/'kit/evidence/papers'/row['path'])==row['identity']
  else:assert command(R,['git','rev-parse',row['reference']+':'+row['path']]).strip()==row['identity']
 print(command(R,py+['sources/crosswalk/replay.py']).strip(),flush=True)
 with tempfile.TemporaryDirectory(prefix='fg-early-') as tmp:
  result=command(R,py+['sources/history_early.py'],{'FG_LOGS':str(tmp)})
  logs=list(P(tmp).glob('X*-final.txt'))
  assert len(logs)==14,result
  n=0
  for p in logs:
   codes=re.findall(r'^exit (-?\d+)',read(p),re.M)
   assert codes==re.findall(r'^exit (-?\d+)',read(R/'logs'/p.name),re.M) and set(codes)=={'0'} and 'TIME LIMIT' not in read(p),p.name
   n+=len(codes)
  assert n==24,n
  print('PASS 14 early packages, 24 commands',flush=True)
 h=command(R.parent/'SOLVABILITY-BASIS',py+['verification/replay.py'])
 assert 'PASS replay full' in h,h[-600:]
 print(h.strip(),flush=True)
if __name__=='__main__':
 integrity()
 ledgers()
 fresh()
 if '--history' in sys.argv:archive()
 integrity()
 print('PASS checked package' + (' and pinned local archive' if '--history' in sys.argv else ''))
