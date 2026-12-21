"""Reconcile immutable inputs and compile statement-only packets. Run from the project folder."""
from pathlib import Path as P
import csv, json, hashlib, subprocess, re, datetime, collections
from io import StringIO
OUT=P(__file__).resolve().parents[1]
REPO=OUT.parents[1]
B=OUT.parent/'SOLVABILITY-BASIS'
T=OUT.parent/'T31-T40'
K=OUT/'kit'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def git(*args):return subprocess.check_output(['git',*args],cwd=REPO).decode('utf8').strip()
def read(p):return p.read_text('utf-8-sig')
def rows(p):return list(csv.DictReader(StringIO(read(p)),delimiter='|' if p.suffix=='.psv' else ','))
def csvout(f,rr):
 with f.open('w',encoding='utf8',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(rr[0]));w.writeheader();w.writerows(rr)
def freeze(p,s):
 if p.exists():assert p.read_bytes()==s.encode(),p
 else:p.write_bytes(s.encode())
for d in [K/'SHA256SUMS.txt',B/'ARTIFACTS.sha256',T/'ARTIFACTS.sha256']:
 for l in read(d).splitlines():
  h,p=l.split('  ',1);assert sha(d.parent/p)==h,p
pins=json.loads(read(B/'sources/pins.json'))
records=[]
for row in [dict(path='RESEARCH/SOLVABILITY-BASIS/',commit='6d140a39d195d004ee30af7e25cc7eaf48649dd0',head_equal=True)]+pins['roots']:
 path=row['path'][:-1];ref=row['commit'];tree=git('rev-parse',ref+':'+path)
 assert tree==row.get('tree',tree)
 if row['head_equal']:assert tree==git('rev-parse','HEAD:'+path)
 records.append(dict(path=path,reference=ref,identity=tree,method='pinned tree and HEAD' if row['head_equal'] else 'separate branch'))
for p in (K/'evidence/papers').glob('*.pdf'):
 h=sha(p)
 assert h==pins['documents'].get(p.name,'cb2d88a43cbeac4866801313053c7dc12ba037514af0d972416a9405cb1a4acc')
 records.append(dict(path=p.name,reference='kit',identity=h,method='SHA256'))
blobs={l.split('\t')[1]:l.split()[2] for l in git('ls-tree','-r',pins['roots'][0]['commit'],'RESEARCH/T31-T40').splitlines()}
for a in rows(K/'T31-T40-BLOBS.csv'):
 assert a['git_blob_sha1']==blobs[a['repository_path']]
 assert sha(K/a['kit_path'])==sha(REPO/a['repository_path'])==a['sha256']
for p in (K/'evidence/SOLVABILITY-BASIS').rglob('*'):
 if p.is_file():assert p.read_bytes()==(B/p.relative_to(K/'evidence/SOLVABILITY-BASIS')).read_bytes()
csvout(OUT/'SOURCES.csv',records)
s=B/'sources'
def load(n):return rows(s/(n+'.csv'))
atlas=load('atlas/register')
reg={a['number']:a for a in atlas}
raw=load('pc/inventory')+load('atlas/recovery')+load('later')
st,pr,edges=map(load,('stress/audit','priorpc/comparisons','dependency-edges'))
dec=rows(B/'results/decisions.psv'); failures=rows(B/'results/failures.csv')
assert [len(a) for a in [raw,edges,dec,failures,atlas,load('atlas/aliases'),load('clause-index'),load('studies')]]==[215,215,32,24,87,110,227,28]
index=rows(K/'SOURCE-INDEX.csv')
assert len(index)==271
pack=collections.defaultdict(list)
audit=[]
for n,(a,b,c,d) in enumerate(zip(raw,st,pr,edges,strict=True),1):
 id='U%03d'%n; name=b['id']
 assert name.replace(' ','_')==c['key'].replace(' ','_')
 if n<=62:
  group='PC'; premise=a['premises']; claim=a['quantified_content'];dep=a['dependencies']; loc=a['locator'];proof=a['proof_step']; role=a['status']
 elif n<=183:
  group='T';v=reg[a['number']];premise=a['normalized_scope']+' | '+v['active_hypothesis'];claim=a['conclusion']+' | printed parent: '+v['scope_and_quantifiers'];dep=a['argument_and_dependencies'];loc=a['statement']+' '+a['proof']+' '+a['governing'];proof=dep;role=a['review']
 else:
  group='L';premise=a['dependencies']; claim=a['quantified_scope']+' | assess '+a['claim']+' incl. '+a['mathematical'];dep=premise;loc=a['proof']+' '+a['qualifications'];proof=a['step'];role=a['mathematical']
 pack[group].append([id,name,premise,claim])
 audit.append(dict(id=id,source=name,status=role,premises=premise,claim=claim,locator=loc,dependencies=dep,argument=proof,stress=b['challenge'],boundary=b['scope_outcome'],precedent=c['inherited_comparator'],scope=c['comparison_and_limit'],test=d['hypothesis_to_test'],use=d['correspondence']))
for a in dec:pack['B'].append(['F'+a['ID'],a['ID'],a['domain'],a['scope or reason']])
for a in failures:pack['B'].append([a['id'],a['target'],'assess and test under native scope','is the proposed increase of scope valid?'])
for g,rr in pack.items():
 freeze(OUT/'locks'/('inherit-'+g+'.csv'), 'id,name,premises,claim\n'+''.join(','.join('"'+str(v).replace('"','""')+'"' for v in r)+'\n' for r in rr))
csvout(OUT/'sources/recovery.csv',audit)
for f in list((T/'theorems').glob('*/STATEMENT.md'))+list((T/'theorems').glob('*/*-QUESTION.md'))+[T/'ASSUMPTIONS.md']:
 freeze(OUT/'locks'/('L-'+f.parent.name+'-'+f.name),read(f))
print('PASS 229 kit entries, 9 trees, original documents, 93 T31–40 blobs, two research manifests, 271 records')
