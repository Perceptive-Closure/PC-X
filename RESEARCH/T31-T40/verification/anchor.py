"""Intersect linear information fibers directly, without symbolic elimination."""
from functools import lru_cache
from itertools import product, combinations
from math import inf


def optimum(worlds, fields, revision, target):
    # Each bit of every posterior is an actual possible world.
    whole=(1<<len(worlds))-1
    def mask(fn):
        return sum(1<<i for i,w in enumerate(worlds) if fn(w))
    queries=[mask(q) for q in fields]
    competing=[]
    for i,w in enumerate(worlds):
        row=mask(lambda v: revision(w)==revision(v) and target(w)!=target(v))
        if row:
            competing.append((1<<i,row))

    def wins(belief):
        return all(not (belief&one and belief&others) for one,others in competing)

    @lru_cache(None)
    def adaptive(belief):
        if wins(belief):
            return 0
        return min((1+max(adaptive(left),adaptive(belief^left)) for q in queries
                    if 0<(left:=belief&q)<belief),default=inf)

    def fixed():
        # Every pair with the same eventual revision and different targets must split.
        edges=set()
        for bit,row in competing:
            while row:
                other=row & -row
                edges.add(sum(1<<k for k,q in enumerate(queries) if bool(q&bit)!=bool(q&other)))
                row-=other
        for size in range(len(fields)+1):
            for suite in combinations(range(len(fields)),size):
                purchased=sum(1<<k for k in suite)
                if all(purchased & e for e in edges):
                    return size
        return inf
    return adaptive(whole),fixed()


def test_shared():
    # All linear subspaces in the binary plane. Translate by all possible common points.
    subspaces=[(0,), (0,1), (0,2), (0,3), (0,1,2,3)]
    rows=[lambda w,r=r:(w[0]&r).bit_count()%2 for r in [1,2,3]]
    n=0
    for origin,u,v,a,b,menu in product(range(4),subspaces,subspaces,range(4),range(4),range(8)):
        worlds=[(x^origin,e) for e,space in enumerate([u,v]) for x in space]
        queries=[fn for j,fn in enumerate(rows) if menu&(1<<j)]
        aa,ff=optimum(worlds,queries,lambda w:w[1],lambda w:(w[0] & [a,b][w[1]]).bit_count()%2)
        if aa!=ff:
            raise AssertionError((origin,u,v,a,b,menu,aa,ff))
        n+=1
    print(n,'translated paired linear supports with common origin checked; optima agree')


def test_address():
    for r in [1,2]:
        m=2**r
        worlds=list(product(range(m),range(1<<m)))
        fields=[lambda w,i=i: w[0]&(1<<i) for i in range(r)]
        fields.extend(lambda w,i=i:w[1]&(1<<i) for i in range(m))
        prices=optimum(worlds,fields,lambda w:w[0],lambda w:(w[1]>>w[0])&1)
        assert prices==(r+1,m)
        print('selector width',r,'adaptive, fixed',prices)


if __name__=='__main__':
    test_shared()
    test_address()
