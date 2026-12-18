"""Post-lock audit. Never imports, runs or alters the primary solver."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import sys
from oracle import event, generate, world

if not __debug__:
    raise RuntimeError('Assertions must be enabled')
root=Path(__file__).resolve().parent
other=root.parent/'primary'
digest=lambda path: sha256(path.read_bytes()).hexdigest()
lock=(root/'LOCK.txt').read_text().splitlines()
for line in lock[1:]:
    sig,name=line.split()
    assert sig==digest((other if name=='PROTOCOL.md' else root)/name)
raw=(root/'forecast.json').read_bytes()
assert raw==(json.dumps(generate(),sort_keys=True,default=str,indent=1)+'\n').encode()
pred=json.loads(raw)
signatures={'run.py':digest(other/'run.py')}
count=Counter()

def primary(label):
    file=other/(label+'.json')
    packet=json.loads(file.read_text())
    assert packet['program']==signatures['run.py'] and packet['protocol']==digest(other/'PROTOCOL.md')
    signatures[file.name]=digest(file)
    return packet['results']

def vector(rows):
    return [max(t[0] for t in rows),min(t[1] for t in rows),min(t[2] for t in rows)]

def rescore(a,w):
    if isinstance(w,str):
        v=vector([event(4,x,w) for x in range(4)])
        return v if a=='E_universal' else v+v
    def run(x,y):
        t,d,s,_=event(4,x,w[y])
        return [t+1,d,s]
    full=vector([run(x,y) for x,y in product(range(4),range(5))])
    truth=vector([run(x,x) for x in range(4)])
    silent=vector([run(x,4) for x in range(4)])
    return dict(E_universal=full,S=silent,T=truth).get(a,full+truth)

for left,right in zip(pred['P'],primary('parcels'),strict=True):
    assert left['H']==right['H']
    assert set(right['arms'])==set(left['arms'])|{'E_universal'}
    for a,v in right['arms'].items():
        project=a=='E_universal'
        u=left['arms']['E' if project else a]
        scores=Counter()
        for point,n,_ in u['scores']:
            scores[tuple(point[:3] if project else point)]+=n
        assert scores=={tuple(r['score']):r['policies'] for r in v['vectors']}
        assert v['frontier']==u['front' if project else 'paired']
        assert (v['total'],v['support_winners'])==(u['total'],u['hard'])
        if not project and a not in 'ST':
            assert v['best_truth_cost_for_winner']==u['truth_cost_if_hard']
        for z in v['vectors']:
            assert rescore(a,z['witness'])==z['score']
            count['parcel_vectors']+=1
    assert len(right['traces'])==len(left['traces'])
    for record in right['traces']:
        name={'R':'reject','M':'manual'}.get(record['name'],record['name'])
        case=left['traces'][name]
        rows={(row['x'],row['y']):row for row in case['rows']}
        for y in record['outcomes']:
            x=rows.pop((y['x'],'-' if y['y'] is None else y['y']))
            assert x['plan']==y['plan'] and x['cost']==len(y['slots'])
            assert [x['cost'],x['service'],x['safe']]==y['score']
            assert [f"dispatch{x['dispatch']}"]*(x['dispatch'] is not None)==[j for j in y['slots'] if j.startswith('dispatch')]
            count['trace_rows']+=1
        assert not rows
        for kind,stats in record['stats'].items():
            selected=[x for x in case['rows'] if kind=='all' or x['y']==(x['x'] if kind=='truth' else '*')]
            assert stats==dict(paths=len(selected),dispatches=sum(x['dispatch'] is not None for x in selected),
                               unsafe=sum(1-x['safe'] for x in selected),deliveries=sum(x['service'] for x in selected),
                               nonservice=sum(1-x['service'] for x in selected),charged=sum(x['cost'] for x in selected),
                               worst=vector([(x['cost'],x['service'],x['safe']) for x in selected]))

front=primary('frontiers')
for f,h in zip(pred['F'],front['cases'],strict=True):
    K,r,n,H=(f[j] for j in ('K','r','n','H'))
    assert (K,r,n,H)==tuple(h[j] for j in ('K','r','n','H'))
    assert f['table']==[[a['x'],a['y'],a['d']] for a in front['service'][str(K)]]
    assert f['front']==h['sequential_frontier']
    for z,j in zip(f['batch'],h['batch'],strict=True):
        assert (z['m'],z['pair'],z['durations_by_result'])==(j['m'],j['pair'],j['duration_histogram'])
        count['batch_choices']+=1
    for z,j in zip(f['best'],h['values'],strict=True):
        assert z=={k:j[k] for k in z} and j['match'] and (j['B2'],j['B5'])==(z['batch'],z['sequential'])
        count['guarantees']+=1
    # Dual thresholds reconstruct the downward closure. Exact pairs may differ.
    thresholds={(a,b):t for a,b,t in f['thresholds']}
    nodes={(j,t,a,b):action for j,t,a,b,action in h['decisions']}
    for (j,t,a,b),act in nodes.items():
        assert 0<=a<=b<=j and thresholds[a,b]<=t
        if act=='stop':
            assert a==b==0
        elif act[0]=='manual':
            assert act[1]==[j-1,t-K,a-1,b-1] and tuple(act[1]) in nodes
        else:
            assert act[0]=='ask' and len(act[1])==K-1 and t>=r+2
            for d,child in enumerate(act[1],2):
                if d+r>t:
                    assert child is None
                else:
                    assert child[:2]==[j-1,t-r-d] and tuple(child) in nodes
            assert b==act[1][0][3]+1 and a==min(c[2]+1 if c else 0 for c in act[1])
        count['decision_witnesses']+=1
    pairs=h['sequential_pairs']
    assert sorted(pairs)==sorted([a,b] for j,t,a,b in nodes if j==n and t==H)
    assert all((t<=H)==any(i>=a and j>=b for i,j in pairs) for (a,b),t in thresholds.items())

def atom(x):
    return {'S0':'Z00','S1':'Z11'}.get(x,x)

def convert(mix):
    return {atom(k):F(y) for k,y in mix.items() if F(y)}

def vertices(src,lp,P,Q,floor=False):
    # Independent geometric intersection. A basic mixture projects from a
    # singleton, a cut through a segment, or a pair of cuts through a triangle.
    points={name:(F(p),F(q),F(c)) for name,(p,q,_),c in src}
    seen=set()
    for row in lp['vertices']:
        m=convert(row['mix'])
        assert sum(m.values())==1 and min(m.values())>0
        point=tuple(sum(z*points[k][i] for k,z in m.items()) for i in range(3))
        assert point==tuple(F(row[k]) for k in ('p','w','cost'))
        seen.add(point)
    cuts=[(1,0,P),(0,1,Q)]
    if floor:
        cuts.append((-1,5,F(1)))
    feasible=set()
    def include(point):
        p,q,c=point
        if p>=P and q<=Q and (not floor or 5*q-p>=1):
            feasible.add(point)
    for a in points.values():
        include(a)
    for a,b in combinations(points.values(),2):
        for x,y,t in cuts:
            top=t-x*a[0]-y*a[1]
            den=x*(b[0]-a[0])+y*(b[1]-a[1])
            if den and 0<=top/den<=1:
                include(tuple(u+(v-u)*top/den for u,v in zip(a,b)))
    det=lambda a,b:a[0]*b[1]-a[1]*b[0]
    for line1,line2 in combinations(cuts,2):
        den=det(line1,line2)
        p=(line1[2]*line2[1]-line1[1]*line2[2])/den
        q=(line1[0]*line2[2]-line1[2]*line2[0])/den
        for tri in combinations(points.values(),3):
            shifts=[(x-p,y-q) for x,y,c in tri]
            weights=[det(shifts[i-2],shifts[i-1]) for i in range(3)]
            if sum(weights) and (min(weights)>=0 or max(weights)<=0):
                include((p,q,sum(z*row[2] for z,row in zip(weights,tri))/sum(weights)))
    assert seen==feasible and len(seen)==len(lp['vertices'])
    assert lp['best']==(str(min(row[2] for row in feasible)) if feasible else None)
    count['vertex_sets']+=1
    count['projected_vertices']+=len(seen)

u=primary('utility')
forecast=pred['U']
assert u['thresholds']==forecast['thresholds']
for v,y in zip(forecast['samples'],u['cases'],strict=True):
    assert v['u']==y['u'] and v['P']==y['p_min']
    for floor,label,mode in [(False,'base','ZLH-'),(True,'extra','ZLH+')]:
        sol=v['cases'][mode]
        assert y[label]['best']==(sol and sol['cost'])
        vertices(forecast['tables'],y[label],F(v['P']),F(1,3),floor)
for labels,lp in u['classification'].items():
    vertices([z for z in forecast['tables'] if z[0][0] in labels.replace('S','Z')],lp,F(2,3),F(1,3))
for row in u['scores']:
    name=row['policy']
    sol=next(a['cases']['ZLH-' if name!='high_skip' else 'ZH-'] for a in forecast['samples']
             if a['P']==('2/3' if name=='high_skip' else name))
    mixture={k:F(v) for k,v in sol['policy'].items()}
    assert mixture==convert(u['policies'][name])
    data=world(mixture,row['k'],row['m'],F(row['beta']),F(row['theta']))
    for k,v in data.items():
        assert str(v)==str(row[{'issue':'issuance','t':'theta'}.get(k,k)])
    count['utility_worlds']+=1
assert count['utility_worlds']==192
for rule in u['tag_tables']:
    for t,(issue,joint,paid) in zip(map(F,u['bands']),rule['averaged'],strict=True):
        # When tags are averaged the two bit-specific rules enter equally.
        mix=Counter([atom(rule['v0']),atom(rule['v1'])])
        z=world({k:F(v,2) for k,v in mix.items()},'L',0,F(1,32),t)
        assert (F(issue),F(joint),F(paid))==(z['issue'],z['joint'],z['cost'])
        count['tag_cases']+=1
assert count['tag_cases']==400
assert {tuple(a['records']):(a['price'],a['certified']) for a in forecast['guard']}=={
    tuple(int(k in b['tests']) for k in ['ordinary','guard','full']):(b['cost'],b['certifies_good']) for b in u['setup']}

d=primary('regression')
base=pred['R']
assert {atom(x['table']):(x['p'],x['w'],x['cost']) for x in d['tables']}=={
    k:(p,q,c) for k,(p,q,_),c in base['tables']}
for x,y in zip(base['outcomes'],d['delta_checks'],strict=True):
    assert x['delta']==y['delta']
    delta=F(x['delta'])
    vertices(base['tables'],y['lp'],1-delta,delta)
    sol=x['solution']
    assert (sol and sol['cost'])==y['lp']['best']
    if sol:
        assert int(F(sol['cost'])>0)==y['support_charge']
        assert convert(y['mix'])=={k:F(v) for k,v in sol['policy'].items()}
        for a in y['outcomes']:
            k='p' if a['sign']=='+' else 'q'
            assert (a['q'],a['whole'],a['selective'])==(sol[k],sol[k+'_joint'],sol[k+'_selective'])
            assert a['utility']==a['q'] and F(a['safe_work'])==F(a['q'])-F(a['whole'])
            assert a['error']==x['delta'] and F(a['slack_needed'])==max(0,F(a['whole'])-F(2,5)*F(a['q']))
    count['regression_prices']+=1
for a in d['roc']:
    p,q=F(a['p']),F(a['w'])
    zero,one=F(a['accept_zero']),F(a['accept_one'])
    assert p==(3*zero+one)/4 and q==(zero+3*one)/4==max(p/3,3*p-2)
    assert F(a['min_slack'])==7*q/20 and F(a['joint'])==3*q/4
    assert a['selective']==('3/4' if q else None)
    count['roc_points']+=1
# Correction after lock. In D.12 r is base harm and a a Boolean proposal.
# Count primary adverse outcomes, then extra failures among the survivors.
carried=[]
for sign,bit in product('+-',(0,1)):
    failures=1 if sign=='+' else 3
    bad=sum(first<failures or (bit==1 and second==0) for first,second in product(range(4),repeat=2))
    q=F(2 if sign=='+' else 1,3)
    rate=F(bad,16)
    carried.append(dict(sign=sign,a=bit,q=str(q),selective=str(rate),whole=str(q*rate),safe_work=str(q*(1-rate))))
assert carried==d['carried']
summary=dict(primary_sha256=signatures,checked=count,comparable_differences=[],
             correction='Frozen R.carried used a different experiment. Replaced in this check only by D.12 physical risk.',
             corrected_carried=carried)
out=json.dumps(summary,sort_keys=True,indent=2)+'\n'
if sys.argv[1:]==['--record']:
    with (root/'comparison.json').open('xb') as file:
        file.write(out.encode())
else:
    assert out.encode()==(root/'comparison.json').read_bytes()
print(out,end='')
