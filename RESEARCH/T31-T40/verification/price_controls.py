"""Parent exact controls for assumptions, cooperation and trusted infrastructure."""
from itertools import combinations, product
from functools import lru_cache
from math import comb


def all_sets(base):
    for r in range(len(base)+1):
        for c in combinations(base,r):
            yield frozenset(c)


def assumptions():
    routes = tuple(range(4))
    table = [[int(x==i) for i in routes]+[int(x<2)] for x in routes]
    def cell(x,js):
        return tuple(w for w in routes if all(table[w][j]==table[x][j] for j in js))
    suites = list(all_sets(range(5)))
    ok = [s for s in suites if all(len(cell(x,s))==1 for x in routes)]
    minima=[s for s in ok if not any(q<s for q in ok)]
    local=max(min(len(s) for s in suites if len(cell(x,s))==1) for x in routes)
    @lru_cache(None)
    def tree(ws):
        if len(ws)==1:
            return 0
        return 1+min(max(tree(tuple(x for x in ws if table[x][j]==b)) for b in (0,1))
                     for j in range(5) if len({table[x][j] for x in ws})>1)
    assert (len(ok),len(minima),local,tree(routes),min(map(len,ok)))==(14,8,1,2,3)
    assert not frozenset.intersection(*minima)
    print('T33 32 suites, 14 sufficient, 8 minima, prices 1/2/3')


def cooperation():
    total=0
    for k in range(4,10):
        for fee in range(1,k-2):
            for n in range(1,10):
                for h in range(k,4*k+2):
                    for g in range(1,min(n,h//k)+1):
                        limit=min(n,(h-g*k)//fee)
                        c=max(j for j in range(n+1) if (fee+2)*min(j,limit)+k*max(0,j-limit)<=h)
                        # Enumerate chosen order sizes and delivery counts by type.
                        q=max(t+s for m in range(n+1) if m*fee+g*k<=h
                              for t in range(m+1) for s in range(n-m+1)
                              if m*fee+2*t+k*s<=h)
                        assert q==c
                        total+=1
    for z in range(1,21):
        pairs={(g,max(t for t in range(5*z+1) if 5*t-min(t,(20*z-5*g)//2)<=20*z))
               for g in range(1,4*z+1)}
        pareto={(a,b) for a,b in pairs if not any(x>=a and y>=b and x+y>a+b for x,y in pairs)}
        assert pareto=={(4*z-2*j,4*z+j) for j in range(z+1)}
    print('T34',total,'allocation optima, 20 frontier families checked; conditional on the information bound')


def infrastructure():
    count=0
    for f,m in [(1,3),(1,4),(1,5),(2,5),(2,6)]:
        r=2*f+1
        infeasible=[]
        for size in range(m+1):
            images=[{out for out in product((0,1),repeat=size) if sum(y!=x for y in out)<=f} for x in (0,1)]
            assert bool(images[0] & images[1])==(size<r)
            infeasible.append(bool(images[0]&images[1]))
        choices=list(all_sets(range(m+1)))
        minimal=[]
        for s in choices:
            if m in s or not infeasible[len(s)]:
                if all(m not in s-{i} and infeasible[len(s)-1] for i in s):
                    minimal.append(s)
        assert len(minimal)==comb(m,r)+1
        assert min(4*len(s)+(4*r-3)*int(m in s) for s in minimal)==4*r
        count+=len(choices)
    print('T39',count,'priced single-block packages checked')


if __name__=='__main__':
    assumptions()
    cooperation()
    infrastructure()
