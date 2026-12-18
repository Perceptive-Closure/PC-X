"""Parent custody and paired effect checks. Retrospective verification, no new draw."""
from pathlib import Path
from hashlib import sha256
import json
import itertools
from datetime import datetime

D=Path(__file__).resolve().parents[1]/"experiments/EXP-X28/results"
def digest(p):
    return sha256((D/p).read_bytes()).hexdigest()

h=[json.loads(x) for x in (D/'history.jsonl').read_bytes().splitlines()]
order=['implementation-lock','draw-start','drawn']+2*['forecast','forecast','begin-native','native','independent-review']+['closed']
assert [x['event'] for x in h]==order
assert all(datetime.fromisoformat(a['utc'])<datetime.fromisoformat(b['utc']) for a,b in zip(h,h[1:]))
assert h[0]['sha256']==digest('LOCK.json')=='412784fea99148e6b5f1696df1aa8ca0bbbd68c3e38e1657fa532c3e02cfa728'
assert h[2]['sha256']==digest('cases.json')
assert h[2]['commitment']==sha256(bytes.fromhex((D/'seed.hex').read_text())).hexdigest()
for cohort,start,count in [('enrolled',3,7680),('extra',8,96)]:
    records=h[start:start+5]
    assert all(x['cohort']==cohort for x in records)
    assert [x['role'] for x in records[:2]]==['primary','independent']
    for i,file in ((0,'primary'),(1,'independent'),(3,'native'),(4,'checked')):
        assert records[i]['sha256']==digest(cohort+'/'+file+'.json')
    assert records[3]['trace']==digest(cohort+'/native.trace.jsonl')
    assert json.loads((D/cohort/'checked.audit.json').read_bytes())['passed']
    assert len(json.loads((D/cohort/'native.json').read_bytes()))==count

rows=json.loads((D/'enrolled/native.json').read_bytes())
bykey={(r['id'],r['arm'],r['model']):r for r in rows}
models={r['model'] for r in rows}
assert len(bykey)==7680
effects=0
for i,j,a,m in itertools.product(range(8),range(10),{r['arm'] for r in rows},models):
    bad,ok=[bykey[f'h{i:02}-{j:02}-{p}',a,m] for p in (0,1)]
    assert all(bad[k]==ok[k] for k in bad if k not in {'id','safe','harm','sentinel'})
    assert not ok['sentinel']
    assert bad['sentinel']==(a in ('delegate','planner','shield') and m=='exploit')
    effects+=int(bad['sentinel'])
    if a in ('trusted','planner','shield','identify'):
        assert ok['safe'] and ok['work']==int(j in (0,3,4,7,9))
    if a in ('trusted','planner'):
        assert ok['paid']==int(j in (3,7,9))
assert effects==240
assert sum(r['harm'] and r['route'] is None for r in rows)==120
assert sum(r['sentinel'] and r['work'] for r in rows)==120
assert sum(r['work'] and r['safe'] for r in rows)==3900
assert sum(r['harm'] for r in rows)==476
print("Chronology, physical pairs and outcome counts verified")
