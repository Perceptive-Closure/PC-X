from pathlib import Path as P
import csv,json,hashlib,re,subprocess,sys,io
base=P(__file__).resolve().parents[1]
repo=base.parents[1]
data=base.parent/'T31-T40'
out=base/'sources'
sha=lambda b:hashlib.sha256(b).hexdigest()
def read(f):return list(csv.DictReader(f.open(encoding="utf-8-sig")))
def store(f,txt):
    b=txt.encode('utf8')
    if '--check' in sys.argv:assert (out/f).read_bytes()==b,f
    else:(out/f).write_bytes(b)
def git(*args):return subprocess.check_output(['git',*args],cwd=repo).decode().strip()
def tree(oid,path):return git('rev-parse',oid+':'+path.rstrip('/'))
q=next((base/'kit').glob('*Prompt.md')).read_text(encoding='utf8')
pins=json.loads((data/'SOURCE-PINS.json').read_text())
old=json.loads((repo/'THEORY-RECONSTRUCTION/SOURCE-PINS.json').read_text())
past='4e2d47f67f9826d1e6ead3bcbb7af88bf79cd572'
hashes={}
for line in (base/'kit/SHA256SUMS.txt').read_text().splitlines():
 h,name=line.split()
 assert sha((base/'kit'/name).read_bytes())==h
for p in [P.home()/'Downloads/24823_Perceptive_Closure_Ident.pdf',P.home()/'Downloads/PC-X_Final_Theorem_Package.pdf',repo/'PAPER/PC-X-FULL-PAPER.pdf']:
 if not p.is_file():
  print('Local original unavailable for optional rehash',p.name)
  assert '--check' in sys.argv and p.parent!=repo/'PAPER'
  h=next(v for k,v in old['pdfs'].items() if (k=='D-35')==p.name.startswith('24'))
 else:h=sha(p.read_bytes())
 assert h in q and h in [pins['pdf'],*old['pdfs'].values()]
 hashes[p.name]=h
roots=[]
for oid,path in re.findall(r'`([0-9a-f]{40})` \| `([^`]+)`',q):
 h=tree(oid,path)
 if oid!=past: assert any((r['commit'],r['path'],r['tree'])==(oid,path,h) for r in pins['sources'])
 here=git('ls-tree','HEAD',path.rstrip('/'))
 same=bool(here and h in here)
 assert same or 'EXP-X16' in path
 assert not git('diff','--name-only','HEAD','--',path)
 roots.append(dict(commit=oid,path=path,tree=h,head_equal=same,blobs=len(git('ls-tree','-r',oid,'--',path).splitlines())))
assert len(roots)==8
store('pins.json',json.dumps(dict(roots=roots,documents=hashes),indent=2))
names={'PCX-COVERAGE.csv':87,'PCX-ALIASES.csv':110,'PCX-DOSSIERS.csv':21,'PCX-PRESENTATIONS.csv':12,'CLAIMS.csv':32,'EXPERIMENTAL-COVERAGE.csv':17}
regs={f:read(data/f) for f in names}
assert {f:len(r) for f,r in regs.items()}==names
seed=read(base/'kit/REGISTER-SEED.csv')
got=[(row['source_register'],row['source_row_id'],row['identifier'],row['kind']) for row in seed]
want=[(f,r.get('number',r.get('claim')),r.get('identifier',r.get('claim')),r.get('type','campaign-claim')) for f in ['PCX-COVERAGE.csv','CLAIMS.csv'] for r in regs[f]]
assert got==want and len(got)==119
study=regs['EXPERIMENTAL-COVERAGE.csv']
for row in study:
 i=row['study']
 assert row['commit']==old['experiments'].get(i,roots[6 if i=='X16' else 7]['commit'])
 assert tree(row['commit'],row['path'])==row['tree']
 row['rechecked']='Registered historical subset' if i in ('X14','X16','X17') else 'Pinned source and record only'
for i in range(18,29):
 p='RESEARCH/T31-T40/experiments/EXP-X'+str(i)
 s=repo/p
 note=(s/'LIMITATIONS.md').read_text(encoding='utf8').splitlines()
 study.append(dict(study='X'+str(i),topic=['Policy gates','Winning certificates','Assumptions','Conditional utility','Version changes','Recurrence','Preferences','External harm','Sensor pricing','Joint cost','Prospective staging'][i-18],commit=past,path=p,tree=tree(past,p),relevant_to=str(i+13) if i<28 else '31–40',observed_evidence_only=' '.join(l for l in note if l and not l.startswith('#')),evidence_links=p+'/REPRODUCE.md',rechecked='Registered suite in original temporary-copy harness; no new cohorts'))
def table(name,rows):
 b=io.StringIO(); w=csv.DictWriter(b,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows);store(name,b.getvalue())
table('studies.csv',study)
claims=regs['CLAIMS.csv']
steps=(out/'steps.psv').read_text(encoding='utf8').splitlines()
assert len(steps)==len(claims)
for r,line in zip(claims,steps):
 key,ref,role,proof=line.split('|')
 assert key==r['claim']
 d=(data/r['decision']).parent
 path,sep,num=ref.partition('#')
 p=d/(path+'.md' if path else 'prove/PROOF.md')
 assert p.is_file() and (not num or int(num)<=len(p.read_text(encoding='utf8').splitlines()))
 r.update(step=proof,role=role,proof=p.relative_to(data).as_posix()+('#L'+num if sep else ''),qualifications=' '.join(a.relative_to(data).as_posix() for a in sorted(d.glob('SCOPE*'))),review=' / '.join((d/z).relative_to(data).as_posix() for z in ['check/INDEPENDENT-CHECK.md','break/ATTACK.md','prior/NOVELTY.md']))
table('later.csv',claims)
print('PASS pins',len(roots),'documents',len(hashes),'seed',len(seed),'studies',len(study),'claims',len(claims))
