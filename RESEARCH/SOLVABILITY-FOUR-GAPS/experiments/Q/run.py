import json
from itertools import product, permutations, combinations, combinations_with_replacement
from fractions import Fraction
from functools import cache
from time import monotonic
import sys


def subsets(xs):
    for size in range(len(xs)+1):
        yield from combinations(xs, size)


def relations():
    result = []
    for mask in range(256):
        def extends(scope, pattern):
            return any(mask >> v & 1 and v & scope == pattern for v in range(8))
        def valid(v, scope, pattern):
            return (scope in (6, 3) and v & scope == pattern
                    and not extends(scope, pattern))
        joined = sum(1 << v for v in range(8)
                     if all(extends(s, v & s) for s in (6, 3)))
        result.append(joined)
        if mask == joined:
            for v in range(8):
                if mask >> v & 1:
                    continue
                absent = [s for s in (6, 3) if valid(v, s, v & s)]
                assert absent
                for s in absent:
                    assert not valid(v, 7, v & s)
                    for w in range(8):
                        if w & s != v & s:
                            assert not valid(v, s, w & s)
    return result


def coupling():
    def choices(mask):
        return [divmod(i, 2) for i in range(4) if mask >> i & 1]
    def score(pairs):
        return [min((max(a+c, b+d) for (a,b),(c,d) in pairs), default=-1),
                min((max(a,b)+max(c,d) for (a,b),(c,d) in pairs), default=-1)]
    result = [score(list(product(choices(i),choices(j))))
              for i,j in product(range(16), repeat=2)]
    assert result[16*2+4] == result[16*6+6] == [1,2]
    assert score([(a,a) for a in choices(6)]) == [2,2]
    return result


def demands():
    result = []
    for t in range(11):
        n = t+2
        counts = [0]*(n+2)
        for a in product((0,1), repeat=n):
            failed = [j for j,v in enumerate(a+(not all(a),)) if not v]
            for omitted in range(-1,n+1):
                counts[omitted+1] += not failed or failed == [omitted]
        assert counts[0] == 0 and all(counts[1:])
        result.append(n+1)
        a,b = [None]*(t+1), [None]*t+['1']
        def extend(prefix, transcript):
            return not any(s and prefix.startswith(s) for s in transcript)
        for h in range(t+1):
            assert a[:h] == b[:h] and extend('1', b[:h])
        assert extend('1',a) and not extend('1',b)
        assert extend('0',a) and extend('0',b)
    return result


def receipt(n,r):
    worlds = list(product(range(n),range(r)))
    def stop(ws):
        return all(len({x==c for x,c in ws if c==i}) <= 1 for i in range(r))
    tests = [set(e) for e in combinations(range(n),2) if e[0]<r]
    hit = [{(x,c) for x,c in worlds if {x,c} == e} for e in tests]
    assert all(s and stop(s) and all(x != c for x,c in s) for s in hit)
    for labels in combinations(range(n),2):
        w = {(x,c) for x,c in worlds if x in labels}
        assert stop(w) or any(stop(w-s) and stop(w&s) for s in hit)
    for i in range(n):
        assert stop([(x,c) for x,c in worlds if x==i])
    feasible = []
    for s in subsets(hit):
        w = set(worlds).difference(*s)
        assert (0,0) in w
        if stop(w):
            feasible.append(len(s))
    assert feasible == [len(tests)]
    return min(feasible)


def joint(n,u,v):
    agents = range(n)
    orders = list(permutations(agents))
    def profile(code):
        a = []
        for i in range(2*n):
            code,d = divmod(code,len(orders))
            a.append(orders[d])
        assert code == 0
        return a
    ps = [profile(u),profile(v)]
    def stable(p,m):
        for i in agents:
            for j in p[i][:p[i].index(m[i])]:
                if i in p[n+j][:p[n+j].index(m.index(j))]:
                    return False
        return True
    ok = [{m for m in orders if stable(p,m)} for p in ps]
    assert all(ok)
    E = set.intersection(*[{e for m in side for e in enumerate(m)} for side in ok])
    def reduced(p,S):
        return [[j for j in p[i] if ((i,j) if i<n else (j,i-n)) in S]
                for i in range(2*n)]
    kept = max((S for S in subsets(sorted(E))
                if reduced(ps[0],S) == reduced(ps[1],S)), key=len)
    k = len(E)-len(kept)
    def weight(i,j):
        return [[-4,3],[2,1]][i][j] if n == 2 else (i-2*j)*(i+j+1)
    def cost(m):
        return sum(weight(i,j) for i,j in enumerate(m))
    pool = ok[0] & ok[1]
    if not pool:
        return [k,None]
    m = min(pool,key=cost)
    assert set(enumerate(m)) <= E and sorted(m) == list(agents)
    for p in ps:
        for i,j in product(agents,repeat=2):
            assert (p[i].index(m[i]) <= p[i].index(j)
                    or p[n+j].index(m.index(j)) <= p[n+j].index(i))
    return [k,cost(m)]


def sequential():
    start = monotonic()
    # Encode a row by two disjoint live sets. Completed rows need no future tests.
    bits = [1<<i for i in range(6)]
    edges = [a|b for a,b in combinations(bits,2)]
    def row(a,b):
        return tuple(sorted((a,b))) if a and b else ()
    conflicts = {}
    for assignment in product(range(3),repeat=6):
        state = row(*(sum(b for b,x in zip(bits,assignment) if x==i) for i in (1,2)))
        if state:
            a,b = state
            conflicts[state] = {e:(row(a&~e,b),row(a,b&~e))
                                for e in edges if e&a and e&b}

    @cache
    def phase(rows, budget):
        # Highest priority live row until finished. Its paid edges are a forest:
        # each edge retires an endpoint permanently from the current row.
        if not rows:
            return True
        if not budget:
            return False
        cap = sum(a.bit_count()+b.bit_count()-1 for a,b in rows)
        if cap <= budget:
            return True
        def count(e):
            return sum(e in conflicts[r] for r in rows)
        for e in sorted(conflicts[rows[0]], key=count, reverse=True):
            transitions = [conflicts[r].get(e,(r,)) for r in rows]
            def children():
                for new in product(*transitions):
                    child = tuple(r for r in new if r)
                    remaining = sum(a.bit_count()+b.bit_count()-1 for a,b in child)
                    assert remaining + count(e) <= cap
                    assert all(e not in conflicts[r] for r in child)
                    yield phase(child,budget-1)
            if all(children()):
                return True
        return False

    checked = 0
    for codes in combinations_with_replacement(range(32),3):
        rows = [row(x,63-x) for x in codes]
        assert phase(tuple(r for r in rows if r),12), codes
        checked += 1
        if monotonic()-start > 180:
            raise TimeoutError(codes)
    assert checked == 5984
    print('D seconds',monotonic()-start,phase.cache_info(),file=sys.stderr)
    return [checked,12]


def probes():
    # V6: two alternative worlds. A refinement splits both the current
    # ambiguous block (if present) and the auxiliary pool.
    def closes(groups,frozen):
        if not frozen:
            groups = [(h,) for g in groups for h in g]
        current, = [g for g in groups if 0 in g]
        return {h%2 for h in current} == {0}
    for freeze in (False,True):
        assert closes([(0,),(1,),(2,3)],freeze)
        assert closes([(0,1),(2,3)],freeze) == (not freeze)
    for x in range(31):
        def valid(t,y):
            return Fraction(x,t)+t*y >= 1
        assert not valid(x+1,0)
        if x:
            assert all(valid(t,Fraction(1,4*x)) for t in range(1,101))

    def price(prices,d):
        worlds = list(product((0,1),repeat=len(prices)))
        def target(w):
            return w[d+sum(w[j]<<j for j in range(d))]
        def done(ws):
            return len({(w[:d],target(w)) for w in ws}) == len({w[:d] for w in ws})
        @cache
        def adaptive(ws):
            if done(ws):
                return 0
            return min(p+max(adaptive(tuple(w for w in ws if w[j]==b)) for b in (0,1))
                       for j,p in enumerate(prices) if len({w[j] for w in ws})==2)
        def fixed(cols):
            buckets = {}
            for w in worlds:
                buckets.setdefault(tuple(w[j] for j in cols),[]).append(w)
            return all(done(ws) for ws in buckets.values())
        return adaptive(tuple(worlds)), min(sum(prices[j] for j in cols)
                                          for cols in subsets(range(len(prices))) if fixed(cols))
    assert price([1,1,1],1) == (2,2)
    assert price([1,2,2],1) == (3,4)
    assert price([1]*6,2) == (3,4)
    partitions = set()
    faithful = []
    for a in product(range(4),repeat=4):
        block = tuple(a.index(z) for z in a)
        partitions.add(block)
    for b in sorted(partitions):
        targets = [{j%2 for j in range(4) if b[j]==i} for i in b]
        if targets == [{0,1},{0,1},{0},{1}]:
            faithful.append(b)
    assert len(partitions)==15 and len(faithful)==1 and not any(b[0]!=b[1] for b in faithful)
    return [1]*4

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    start = monotonic()
    data = dict(R=relations(), C=coupling(), E=demands())
    data['O'] = [receipt(n,r) for n in range(2,7) for r in range(1,n)]
    assert data['O'][12] == 12
    data['H'] = [joint(2,i,j) for i,j in product(range(16),repeat=2)]
    data['H'] += [joint(3,t,(127*t+8071)%46656) for t in range(60)]
    data['D'] = sequential()
    data['V'] = probes()
    print(json.dumps(data,separators=(',',':')))
    print('Elapsed seconds',monotonic()-start,file=sys.stderr)
