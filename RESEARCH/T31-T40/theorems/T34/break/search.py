"""Blind T34 and U1 attacks. No filesystem access or third-party dependencies."""
from fractions import Fraction as F
from itertools import product
from collections import Counter

def baseline():
    # d, s, r give physical units indexed by (command, hidden world).
    # Each command costs 1+its index. Silent and reply outcomes are both possible.
    tables = list(product(range(3), repeat=4))
    mins = {t: (min(t[:2]), min(t[2:])) for t in tables}
    def score(v):
        return (1 if v[0] else 2 if v[1] else None, max(v))
    counts = Counter()
    first = {}
    for d,s in product(tables, repeat=2):
        dom = all(x >= y for x,y in zip(d,s))
        dc,du = score(mins[d])
        for r in tables:
            ec,eu = score([max(a,min(b,c)) for a,b,c in zip(mins[d],mins[s],mins[r])])
            counts['total'] += 1
            counts['dominance'] += dom
            counts['exact'] += d == s
            assert not dom or (dc,du)==(ec,eu)
            for key,bad in [('service', dc is None and ec is not None),
                            ('both_win_cost',dc is not None and dc>ec),
                            ('both_win_utility',dc is not None and du<eu)]:
                if bad:
                    counts[key] += 1
                    first.setdefault(key,(d,s,r,(dc,du),(ec,eu)))
    print('baseline',dict(counts))
    for k,v in first.items():
        print('lex first',k,'d,s,r,(D cost,units),(E cost,units)',v)

def utility():
    # Each pure rule includes a paid action and one decision per possible result.
    rules = [(p,w) for p in 'slh' for w in product((0,1),repeat=1+(p!='s'))]
    costs = dict(s=F(0),l=F(3,8),h=F(1))
    def issue(rule,t):
        p,w=rule
        if p=='s':
            return F(w[0])
        b=t if p=='h' else F(1,4)+t/2
        return (1-b)*w[0]+b*w[1]
    def metrics(plan,t,m,beta):
        stay = (1+(-1)**m*t*(1-t))/2
        q=c=j=F(0)
        for v,p in enumerate((stay,1-stay)):
            mass=p*issue(plan[v],t)
            q+=mass
            c+=p*costs[plan[v][0]]
            j+=mass*(t/4+F(m^v,16)+beta)
        return q,c,j
    T=F(1,4),F(3,4),F(7,8)
    for plan in product(rules, repeat=2):
        def average(t):
            a,b=(metrics(plan,t,m,F(1,32)) for m in (0,1))
            return tuple((x+y)/2 for x,y in zip(a,b))
        (x,c,j),(y,d,_),(z,e,_)=map(average,T)
        assert c==d==e and x-j==F(451,512)*x
        assert c>=(11*x-9*y-2)/4 and 3*x-y<=2 and 4*z==5*y-x
    print('U1: 100 bit-indexed pure plans per route pass endpoint bounds')
    checks=0
    for i in range(13):
        a=F(2,3)+F(i,108)
        weights=a-F(2,3),F(14,3)-6*a,5*a-3
        assert min(weights)>=0 and sum(weights)==1
        mix=tuple(zip(weights,[('s',(1,)),('l',(1,0)),('h',(1,0))]))
        for k,m,b,t in product('LR',(0,1),[F(j,128) for j in range(5)],
                               [F(j,64) for j in [*range(8,17),*range(48,57)]]):
            # L,R have the same law under their respective legal local probes.
            q,c,j = (sum(w*metrics((rule,rule),t,m,b)[n] for w,rule in mix)
                     for n in range(3))
            assert 0<q and j<=F(3,8)*q and c==(11*a-5)/4
            if t < F(1,2):
                assert q>=a and q-j>=F(451,512)*a
            else:
                assert q<=F(1,3)
                if t==F(7,8):
                    assert (q>=F(1,4))==(i==0)
            checks+=1
    print('U1 attaining family exact rational sample rows',checks)

if __name__=='__main__':
    baseline()
    utility()
