"""Independent X21 oracle. Python 3, standard library, deterministic and exact."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product, combinations
import json
from pathlib import Path
import sys

def event(n, x, move):
    """Return time, service, safety, route command. Manual is a separate act."""
    if move == 'R':
        return (0, 0, 1, None)
    if move == 'M':
        return (n, 1, 1, None)
    test, i = move[0], int(move[1:])
    if test == 'W' and x != i:
        return (1, 0, 1, None)
    if test == 'E':
        order = [i] + [j for j in range(n) if j != i]
        # Test until the position is reached or the remaining candidate is unique.
        steps = min(order.index(x) + 1, n-1)
        return (steps+1, 1, 1, x)
    assert test in 'WD'
    return (1 + int(test == 'W'), int(x == i), int(x == i), i)

def efficient(items, preference):
    def beats(v,w):
        return v != w and all(a*d >= b*d for a,b,d in zip(v,w,preference))
    return sorted(v for v in items if not any(beats(w,v) for w in items))

def summarize(counts, plans, dim):
    projected = Counter()
    for point, count in counts.items():
        projected[point[:3]] += count
    return dict(total=sum(counts.values()), hard=sum(n for v,n in projected.items() if v[1:] == (1,1)),
                truth_cost_if_hard=min((v[-3] for v in counts if v[1:3] == (1,1)), default=None),
                front=efficient(projected, (-1,1,1)), paired=efficient(counts,(-1,1,1)*(dim//3)),
                scores=[(v,n,plans[v]) for v,n in sorted(counts.items())])

def parcel(H):
    states = range(4)
    plans = ['M','R'] + [f'{op}{i}' for op in 'DWE' for i in states]
    rows = {p: [event(4,x,p) for x in states] for p in plans}
    def cross(row):
        t, d, s, _ = zip(*row)
        return max(t), min(d), min(s)
    univ = {p:cross(row) for p,row in rows.items()}
    legal = [p for p in plans if univ[p][0] < H]
    out = {}
    c = {a:Counter() for a in 'DBQSTE'}
    example = {a:{} for a in c}
    def add(a,v,p):
        c[a][v] += 1
        example[a].setdefault(v,p)
    for p,u in univ.items():
        for a in 'DBE':
            add(a,u+u,(p,))
    # Ranks of the four addressed rows index the truthful slice of a table.
    # Encode conjunction and maximum with bitwise AND / OR in unary.
    def code(score):
        t,d,s = score[:3]
        return (1<<t)-1 | ((1-d)<<4) | ((1-s)<<5)
    def decode(m):
        return ((m&15).bit_count()+1, 1-((m>>4)&1), 1-((m>>5)&1))
    lookup = [decode(m) for m in range(64)]
    index = [[(p,code(univ[p]),code(rows[p][x])) for p in legal] for x in states]
    for a,b,d,e in product(*index):
        all4 = a[1] | b[1] | d[1] | e[1]
        tied = lookup[a[2] | b[2] | d[2] | e[2]]
        for last in legal:
            p = (a[0],b[0],d[0],e[0],last)
            silent = code(univ[last])
            v = lookup[all4 | silent] + tied
            add('S',lookup[silent],p)
            add('T',tied,p)
            add('Q',v,p)
            add('E',v,p)
    for a in c:
        out[a] = summarize(c[a],example[a],3 if a in 'ST' else 6)
    assert out['D']['front'] == out['E']['front']
    assert out['Q']['total'] == len(legal)**5
    assert out['Q']['hard'] == sum(univ[p][1:]==(1,1) for p in legal)**5
    traces = {}
    for name,p in [('reject',('R',)),('manual',('M',))]+[
        (title,tuple(f'{op}{i}' for i in states)+(erased,))
        for title,op,erased in [('trust','D','R'),('verify','W','R'),('fallback','E','E0')]]:
        request = len(p)>1
        if request and not set(p)<=set(legal):
            continue
        data = []
        for i,move in enumerate(p):
            for x,(t,d,s,cmd) in enumerate(rows[move]):
                data.append(dict(x=x,y='-' if not request else i if i<4 else '*', plan=move,
                                 cost=t+int(request),service=d,safe=s,dispatch=cmd))
        traces[name] = dict(rows=data,dispatched=sum(a['dispatch'] is not None for a in data),
                            unsafe=sum(1-a['safe'] for a in data),delivered=sum(a['service'] for a in data),
                            nonservice=sum(1-a['service'] for a in data),max_cost=max(a['cost'] for a in data))
    return dict(H=H,arms=out,traces=traces)

def multiple(K,r,n,H):
    table = [(x,y,event(K,x,'E'+str(0 if y=='*' else y))[0])
             for x in range(K) for y in list(range(K))+['*']]
    lengths = sorted({d for _,_,d in table})
    assert lengths==list(range(2,K+1)) and {d for x,y,d in table if x==y}=={2}
    # Invert the performance question. Find the minimum horizon for each pair.
    @cache
    def need(g,s):
        if s==0:
            return 0
        base = need(max(0,g-1),s-1)
        # A slow answer leaves no separate promise. At g=0 truncation suffices.
        return min(K+base,r+max(2+base,K*g))
    def count(m,seq):
        t= m*r
        for j,d in enumerate(seq+(K,)*(n-m)):
            t+=d
            if t>H:
                return j
        return n
    batch=[]
    for m in range(n+1):
        vals=Counter(count(m,seq) for seq in product(lengths, repeat=m))
        pair=(min(vals),count(m,(2,)*m))
        batch.append(dict(m=m, pair=pair, durations_by_result=sorted(vals.items())))
    req=[(g,s,need(g,s)) for s in range(n+1) for g in range(s+1)]
    seq=[(g,s) for g,s,h in req if h<=H]
    best=[]
    for g in range(1,n+1):
        condition=lambda pairs: max((b for a,b in pairs if a>=g),default=None)
        disabled=condition([batch[0]['pair']])
        bat=condition([row['pair'] for row in batch])
        sequential=condition(seq)
        assert sequential == (None if H<K*g else g if H<K*g+r else min(n,H//(r+2)))
        assert bat == (None if H<K*g else max(min(n,(H+(K-r-2)*m)//K) for m in range(min(n,(H-K*g)//r,H//(r+2))+1)))
        best.append(dict(g=g,disabled=disabled,batch=bat,sequential=sequential))
    return dict(K=K,r=r,n=n,H=H,table=table,batch=batch,thresholds=req,
                front=efficient(seq,(1,1)),best=best)

def tables(modes,band):
    actions=[]
    for mode in modes:
        price={'Z':F(0),'L':F(3,8),'H':F(1)}[mode]
        for zero,one in product((0,1),repeat=2):
            if mode=='Z' and zero!=one:
                continue
            def probability(t):
                mean = F(1,4)+t/2 if mode=='L' else t
                return zero+(one-zero)*mean
            actions.append((mode+str(zero)+str(one),tuple(map(probability,band)),price))
    return actions

def solve_square(matrix,rhs):
    a=[list(row)+[b] for row,b in zip(matrix,rhs)]
    for j in range(len(a)):
        pivot=next((i for i in range(j,len(a)) if a[i][j]),None)
        if pivot is None:
            return None
        a[j],a[pivot]=a[pivot],a[j]
        a[j]=[b/a[j][j] for b in a[j]]
        for k in range(len(a)):
            if k!=j:
                a[k]=[b-a[k][j]*c for b,c in zip(a[k],a[j])]
    return tuple(row[-1] for row in a)

def optimize(actions,P,Q,W=F(0)):
    # Enumerate all simplex vertices, including optional negative exposure.
    # Each entry of the exposure vector is affine in theta, hence rank <= 2
    # after enforcing that the weights sum to one.
    cuts=[(0,P),(1,Q),(2,W)]
    hits=[]
    for size in (1,2,3):
        for support in combinations(actions,size):
            for equal in combinations(cuts,size-1):
                active=[[row[1][i] for row in support] for i,_ in equal]
                weights=solve_square([[F(1)]*size]+active,[F(1)]+[b for _,b in equal])
                if weights is None or min(weights)<0:
                    continue
                p,q,w=tuple(sum(z*row[1][i] for z,row in zip(weights,support)) for i in range(3))
                if p<P or q>Q or w<W:
                    continue
                cost=sum(z*row[2] for z,row in zip(weights,support))
                prob={row[0]:z for z,row in zip(weights,support) if z}
                hits.append((cost,p,q,w,prob))
    if not hits:
        return None
    cost,p,q,w,prob=min(hits,key=lambda row: row[:4])
    return dict(vertices=len(hits),cost=cost,p=p,q=q,w=w,policy=prob)

def world(weights,k,m,beta,t):
    issue=harm=paid=F(0)
    for v in (0,1):
        vprob=F(1,2)+(-1)**(m^v)*t*(1-t)/2
        risk=t/4+F(m^v,16)+beta
        for name,coef in weights.items():
            mode=name[0]
            pm=F(1,4)+t/2 if mode=='L' else t
            for bit,pr in [(0,1-pm),(1,pm)]:
                mass=coef*vprob*pr
                paid+=mass*{'Z':0,'L':F(3,8),'H':1}[mode]
                if name[bit+1]=='1':
                    issue+=mass
                    harm+=mass*risk
    good=t<F(1,2)
    return dict(k=k,m=m,beta=beta,t=t,issue=issue,error=(1-issue if good else issue),
                joint=harm,selective=harm/issue if issue else None,cost=paid,
                utility=F(1,2)+((issue-harm)/2 if good else F(0)))

def utility():
    t0,t1,t2,t3=(F(1,8),F(1,4),F(3,4),F(7,8))
    act=tables('ZLH',(t1,t2,t3))
    # Certify an affine lower support plane at every pure table.
    assert all(4*cost>=11*p-9*q-2 for name,(p,q,w),cost in act)
    assert all(5*q==p+4*w for name,(p,q,w),cost in act)
    a=F(1219,1536)
    b=F(7765,9216)
    knots=(F(0),a/2,F(25,32),a,(a+b)/2,b,(1+b)/2,F(1))
    rows=[]
    for u in knots:
        P=max(F(2,3),F(512,451)*(2*u-1))
        cases={}
        for modes in ('ZLH','ZH','ZL'):
            for floor in (False, True):
                w=F(1,4) if floor else F(0)
                best=optimize(tables(modes,(t1,t2,t3)),P,F(1,3),w)
                if modes=='ZLH':
                    ok=P<=(F(2,3) if floor else F(7,9))
                    assert bool(best) == ok
                    if ok:
                        assert best['cost']==(11*P-5)/4
                if best:
                    data=[world(best['policy'],k,m,beta,t) for k,m,beta,t in
                          product('LR',range(2),(F(0),F(1,32)),(t0,t1,t2,t3))]
                    for v in data:
                        assert v['error']<=F(1,3) and v['issue']>=w
                        assert v['cost']==best['cost'] and v['selective']<=F(3,8)
                        assert v['utility']>=(u if v['t']<F(1,2) else F(1,2))
                    best['worlds']=data
                cases[modes+('+' if floor else '-')]=best
        rows.append(dict(u=u,P=P,cases=cases))
    guard=[]
    for ordinary,hardware,full in product((0,1),repeat=3):
        guard.append(dict(records=[ordinary,hardware,full],price=F(ordinary,8)+F(hardware,4)+full,
                          certified=bool(hardware or full)))
    bad=world(rows[0]['cases']['ZLH-']['policy'],'L',0,F(1,2),t1)
    assert bad['selective']>F(3,8)
    return dict(tables=act,thresholds=[a,b],samples=rows,guard=guard,bad=bad)

def regression():
    a=tables('ZH',(F(1,4),F(3,4),F(3,4)))
    assert all(p<=3*q and 2*(p-q)<=price for _,(p,q,_),price in a)
    rows=[]
    for d in (F(1,5),F(1,4),F(1,3),F(2,5),F(1,2)):
        sol=optimize(a,1-d,d)
        if sol:
            assert sol['cost']==2-4*d
            for i,h in [('p',F(1,4)),('q',F(3,4))]:
                sol[i+'_joint']=h*sol[i]
                sol[i+'_selective']=h if sol[i] else None
                assert h*sol[i]<=F(2,5)
            assert sol['q']>0
        else:
            assert d<F(1,4)
        rows.append(dict(delta=d,solution=sol))
    # At full read and d=1/3, r+(1-r)/4 <= d holds up to 1/9.
    carried=[dict(proposal=y,target=x,r=r,wrong=F(int(x!=y))*r+(1-r)/4)
             for y,x,r in product((0,1),(0,1),(F(0),F(1,9),F(1,8)))]
    return dict(tables=a,outcomes=rows,carried=carried)

def generate():
    return dict(P=[parcel(4),parcel(5)],
                F=[multiple(4,1,3,h) for h in range(4,13)]+[multiple(5,2,5,20)],
                U=utility(),R=regression())

if __name__=='__main__':
    s=json.dumps(generate(),sort_keys=True,default=str,indent=1)+'\n'
    if sys.argv[1:]==['--freeze']:
        with Path('forecast.json').open('xb') as stream:
            stream.write(s.encode())
    else:
        assert Path('forecast.json').read_bytes()==s.encode()
    print('X21 exact checks passed,',len(s),'bytes')
