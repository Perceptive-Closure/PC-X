"""Retrospective parent check of R4. Enumeration of arbitrary batches, no front rule."""
from itertools import product,combinations
from functools import lru_cache
from fractions import Fraction
from math import inf

def full(q,d,caps,prices):
    nodes=[v for j in range(d) for v in product(range(q),repeat=j)]
    n=len(nodes)
    def success(t):
        # A partial assignment succeeds when each possible receipt already has its value.
        for j,v in enumerate(nodes):
            if t[j]!=-1: continue
            if all(t[nodes.index(v[:i])] in (-1,s) for i,s in enumerate(v)): return False
        return True
    @lru_cache(None)
    def solve(t,i):
        if success(t): return (0,Fraction(0))
        if i==len(caps): return (inf,inf)
        free=[x for x in range(n) if t[x]==-1]
        worst=mean=inf
        for m in range(min(caps[i],len(free))+1):
            cost=m*prices[i]
            if cost>=max(worst,mean): continue
            for b in combinations(free,m):
                outcomes=[]
                for a in product(range(q),repeat=m):
                    u=list(t)
                    for j,x in zip(b,a): u[j]=x
                    outcomes.append(solve(tuple(u),i+1))
                worst=min(worst,cost+max(x[0] for x in outcomes))
                mean=min(mean,cost+sum(x[1] for x in outcomes)/len(outcomes))
        return worst,mean
    return solve((-1,)*n,0)

def formula(q,d,caps,prices):
    size=lambda k:(q**k-1)//(q-1)
    feasible=[sum(size(k)*p for k,p in zip(v,prices)) for v in product(range(d+1),repeat=len(caps))
              if sum(v)==d and all(size(k)<=c for k,c in zip(v,caps))]
    return min(feasible,default=inf)

if __name__=='__main__':
    for q,d in [(2,1),(2,2),(2,3),(3,2)]:
        for r in range(1,d+1):
            n=(q**d-1)//(q-1)
            g=full(q,d,[n]*r,[1]*r)
            f=formula(q,d,[n]*r,[1]*r)
            assert g==(f,f),(q,d,r,g,f)
            print('q, depth, rounds, worst, uniform mean',q,d,r,*g)
    count=0
    for cap in product(range(4),repeat=2):
        for prices in [(1,1),(1,9),(4,1),(3,0)]:
            g=full(2,2,cap,prices)[0]
            assert g==formula(2,2,cap,prices),(cap,prices,g)
            count+=1
    print('variable schedules', count)
