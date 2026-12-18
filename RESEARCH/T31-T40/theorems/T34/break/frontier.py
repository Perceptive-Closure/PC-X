"""Small full feedback search against B2 and B5. Counts remaining routes per parcel.
Positive size is ordinary. Negative size means one distinguished cooperative proposal.
"""
from functools import cache
from itertools import product

def run(K,r,adaptive):
    @cache
    def solve(h,jobs):
        # Return all nondominated guaranteed/cooperative pairs.
        values={(0,0)}
        if h==0 or not jobs:
            return values
        for i,j in enumerate(jobs):
            rest=jobs[:i]+jobs[i+1:]
            def branch(size,cost=1):
                return solve(h-cost,tuple(sorted(rest+(size,))))
            if h>=K or abs(j)==1:
                price=1 if abs(j)==1 else K
                values.update((a+1,b+1) for a,b in solve(h-price,rest))
            if adaptive and j==K and h>=r:
                values.update(branch(-K,r))
            if abs(j)==1:
                continue
            # Test ordinary or nondistinguished candidate.
            for (ay,cy),(an,cn) in product(branch(1),branch(j-1 if j>0 else j+1)):
                values.add((min(ay,an),min(cy,cn) if j>0 else cn))
            if j<0:
                # Test distinguished candidate. A miss cannot be cooperative.
                for (ay,cy),(an,cn) in product(branch(1),branch(-j-1)):
                    values.add((min(ay,an),cy))
        return {p for p in values if not any(a>=p[0] and b>=p[1] and (a,b)!=p for a,b in values)}
    cases=0
    for n in range(1,5):
        for h in range(K,n*K+3):
            roots=set()
            for m in range((0 if adaptive else min(n,h//r))+1):
                roots.update(solve(h-r*m,(-K,)*m+(K,)*(n-m)))
            assert max(a for a,b in roots)==min(n,h//K)
            for g in range(1,min(n,h//K)+1):
                best=max(b for a,b in roots if a>=g)
                limit=min(n,(h-K*g)//r)
                if adaptive:
                    expected=min(n,h//(r+2) if limit else h//K)
                else:
                    expected=max(t for t in range(n+1) if (r+2)*min(t,limit)+K*max(0,t-limit)<=h)
                assert best==expected,(K,r,adaptive,n,h,g,best,expected)
                cases+=1
    print('K',K,'r',r,'adaptive',adaptive,'floors',cases,'states',solve.cache_info().currsize)

if __name__=='__main__':
    for K in range(4,7):
        for r in range(1,K-2):
            for adaptive in (False,True):
                run(K,r,adaptive)
