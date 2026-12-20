import json,csv
from pathlib import Path as P
d=json.loads(P('dispatch.json').read_text())
states=json.loads(P('states.json').read_text())
with P('JOBS.csv').open('w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['assignment','version','question and role','path','state','agent','files'])
 for key,s in d.items():
  role,path=s.split(' | ')
  state=states.get(key,'queued')
  files=sorted(p.name for p in P(path).rglob('*') if p.is_file())
  w.writerow([key,'v2' if key in ['grid','anchor','prior_v2'] else 'v1+v2' if key in ['confirm','verify_ab','external'] else 'v1',role,path,state,'/root/'+key if state!='queued' else '',','.join(files)])
  print(key,state,len(files))
