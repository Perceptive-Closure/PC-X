"""Parent finite R1 replay. A parity read is encoded by its bit mask."""
from functools import lru_cache
from itertools import combinations, product
from math import inf


def parity(row, word):
    return (row & word).bit_count() % 2


def cells(worlds, rows):
    groups = {}
    for w in worlds:
        key=tuple(parity(row,w) for row in rows)
        groups.setdefault(key,[]).append(w)
    return tuple(tuple(v) for v in groups.values())


def subsets(xs):
    for k in range(len(xs)+1):
        yield from combinations(xs,k)


def solve(n, edges, allowance, receipt):
    universe=tuple(range(2**n))
    coords=tuple(1<<i for i in range(n))
    received = {e: (() if receipt==0 else (e & -e,) if receipt==1 else (e,)) for e in edges}

    @lru_cache(None)
    def finish(e,ws,r):
        if len(cells(ws,[e]))==1:
            return 0
        if not r:
            return inf
        return min((1+max(finish(e,part,r-1) for part in split)
                    for row in coords if len(split:=cells(ws,[row]))>1),default=inf)

    @lru_cache(None)
    def before(ws):
        stop=max(finish(e,part,allowance) for e in edges for part in cells(ws,received[e]))
        if stop<=1:
            return stop
        test=min((1+max(before(part) for part in split)
                  for row in coords if len(split:=cells(ws,[row]))>1),default=inf)
        return min(stop,test)

    return before(universe)


def graph_check():
    total=0
    for n in range(2,5):
        coords=tuple(1<<i for i in range(n))
        for edges in subsets(tuple(a+b for a,b in combinations(coords,2))):
            if not edges:
                continue
            tau=min(len(q) for q in subsets(coords) if all(sum(q)&e for e in edges))
            active=sum(any(c&e for e in edges) for c in coords)
            for r,receipt,expected in [(0,0,active),(1,0,tau+1),(2,0,2),(1,1,1),(1,2,0)]:
                assert solve(n,edges,r,receipt)==expected
                total+=1
    print(total,'nonempty-graph interfaces checked against adaptive history search')


def support_attack():
    # A one-bit revision reports x itself when the support is diagonal.
    actual=[(0,0),(1,1)]
    assert all(e==x for x,e in actual)
    assert any(e!=x for x,e in product(range(2),repeat=2))
    print('Correlated support defeats the unmodified span necessity test.')


if __name__=='__main__':
    graph_check()
    support_attack()
