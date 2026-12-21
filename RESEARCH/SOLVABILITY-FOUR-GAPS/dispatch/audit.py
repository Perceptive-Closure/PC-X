from pathlib import Path as P
import json,hashlib,csv,datetime,re
R=P(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256((R/p).read_bytes()).hexdigest()
def text(p):return (R/p).read_text('utf-8-sig')
def read(p):
 with (R/p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(p,rows):
 with (R/p).open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def stamp(p):return datetime.datetime.fromtimestamp((R/p).stat().st_mtime,datetime.timezone.utc).isoformat() if (R/p).is_file() else ''
def has(p):return (R/p).is_file()
d=json.loads(text('dispatch/queue.json'))
launched=set(text('dispatch/started.txt').split())
jobs=[]
for name,task,path in d:
 state='delivered' if has(path) else ('assigned' if name in launched else 'queued')
 jobs.append(dict(agent='/root/'+name if name in launched else '',label=name,task=task,expected=path,status=state,mtime_utc=stamp(path),digest=sha(path) if has(path) else ''))
write('JOBS.csv',jobs)
claims=[];reviews=[];deps=[]
for line in text('dispatch/core.sha256').splitlines():
 h,p=line.split('  ');assert sha(p)==h
def add(group,id,inputs,digest,isnew):
 version='v2' if group in ('repair','count') else 'v1'
 claims.append(dict(id=id,version=version,packet=group,input=inputs,digest=digest))
 for part in inputs.split():deps.append(dict(id=id,uses=part))
 for role,folder,who in [('PROVE','proof','prover'),('ATTACK','attack','attack'),('VERIFY','verify','verify'),('PRIOR','prior','prior')]:
  name='gap_'+('proof' if who=='prover' else who) if isnew else 'inherited_'+who
  if group=='repair' and role=='PROVE': name='repair_proof'
  path=folder+('/new/'+group+'.md' if isnew else '/'+group+'.csv')
  files=[path]
  if role=='ATTACK' and not isnew:files.append('attack/'+group+'-lines.csv')
  if id in ('N23','FBcolor','FBunit') and role=='ATTACK':files+=['attack/B-supplement.md']
  if isnew and role=='ATTACK':files+=['attack/new/'+group+'-first.md']
  if id=='U046-R' and role=='ATTACK':files+=['attack/new/four-carrier-first.md']
  done=all(has(f) and (isnew or not f.endswith(".csv") or id in ids.get(f,set())) for f in files)
  reviews.append(dict(id=id,version=version,digest=digest,role=role,agent='/root/'+name if name in launched else '',files=' '.join(files),scope='ID section/family' if isnew else 'exact CSV id',status='delivered' if done else ('assigned' if name in launched else 'queued'),exposure='dispatch/EXPOSURE.md#'+name,mtime_utc=stamp(files[-1])))
ids={}
for group in ['PC','T','L','B']:
 packet='locks/inherit-'+group+'.csv'
 h,files=text('locks/'+group+'.sha256').strip().split('  ')
 assert h==hashlib.sha256(b''.join((R/'locks'/n).read_bytes() for n in files.split())).hexdigest()
 for folder in ['proof','attack','verify','prior']:
  for kind in (['','-lines'] if folder=='attack' else ['']):
   path=folder+'/'+group+kind+'.csv'
   if has(path):
    data=read(path)
    ids[path]={a['id'] for a in data if len(a.get('report','').strip())>5}
    assert len(ids[path])==len(data),path
 for row in read(packet):
  add(group,row['id'],'locks/'+group+'.sha256 '+packet,h,False)
families={'bridge':'F1 F2 F3 R1 R2 R3','compose':'C1 C2 C3 C4 C5','access':'E1 E2 E3 E4 E5','integration':'J1 J2 J3 J4','open':'O1 O2 O3 O4 O5','held':'H1 H2 H3 H4 H5','count':'C3-exact','repair':'V6 V96 V210 V3 Vbatch VR U046-R'}
for group,parts in families.items():
 files=['locks/'+group+'.md']
 if group=='held':files.append('held/selector/secret.md')
 elif group=='count':files+=['locks/compose.md','locks/native.md']
 elif group=='repair':files+=['locks/open.md','locks/four-carrier.md']
 elif group=='integration':files+=['locks/'+x+'.md' for x in ('native','bridge','compose','access')]
 elif group!='open':files+=['locks/native.md']
 digest=hashlib.sha256(b''.join((R/n).read_bytes() for n in files)).hexdigest()
 for name in parts.split():add(group,name,' '.join(files),digest,True)
assert len({c['id'] for c in claims})==len(claims)==309
for child,parents in {
 'C3-exact':'C2 C3','F2':'F1','R3':'R1 R2','C1':'R1','C2':'C1','C3':'C2','C4':'C1','C5':'F1 F2','E2':'E1','E3':'E1 E2','E4':'E1','E5':'U199','J1':'R1 R3 C1 C4','J2':'J1 E2 E3','J3':'J1 C4 O3 H2 H5','J4':'E3 J1','O2':'O1','O4':'O1 O2','O5':'O2 O3','H2':'H1 H4','H3':'H1','H5':'H2','V6':'U006 R3','V96':'U096','V210':'U210','U046-R':'U046 N23','V3':'O1 O2','VR':'O1 O2 O3','Vbatch':'O1 O4'}.items():
 for parent in parents.split():deps.append(dict(id=child,uses=parent))
for c in read('sources/recovery.csv'):
 deps.append(dict(id=c['id'],uses=c['source']+' | '+c['dependencies']))
write('CLAIMS.csv',claims)
write('REVIEW-JOBS.csv',reviews)
write('DEPENDENCIES.csv',deps)
from collections import Counter
print('Assignments',Counter(j['status'] for j in jobs),'review coverage',Counter(j['status'] for j in reviews))
