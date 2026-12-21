"""Finite primary checks, protocol v1 + regression. python run.py > raw.json"""
from datetime import datetime, timezone
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from fractions import Fraction
import json
import sys
from time import perf_counter

def log(*args):
    print(datetime.now(timezone.utc).isoformat(), *args, file=sys.stderr)

def R():
    out = []
    checked = mutated = 0
    for mask in range(256):
        rows = [t for t in range(8) if mask >> t & 1]
        projections = [{t >> 1 for t in rows}, {t & 3 for t in rows}]
        def pattern(t, s):
            return (t >> 1, t & 3)[s]
        def rejects(t, s, p):
            return s in (0, 1) and p == pattern(t, s) and p not in projections[s]
        joined = sum(1 << t for t in range(8)
                     if all(pattern(t, s) in projections[s] for s in range(2)))
        out.append(joined)
        if joined == mask:
            for t in set(range(8)) - set(rows):
                evidence = [(s, pattern(t, s)) for s in range(2)
                            if pattern(t, s) not in projections[s]]
                assert evidence
                checked += 1
                for s, p in evidence:
                    assert rejects(t, s, p)
                    for q in set(range(4)) - {p}:
                        assert not rejects(t, s, q)
                        mutated += 1
                    if p != pattern(t, 1-s) or p in projections[1-s]:
                        assert not rejects(t, 1-s, p)
                        mutated += 1
    log("R faithful", sum(i == x for i, x in enumerate(out)), "excluded", checked, "mutations", mutated)
    return out

def C():
    def pareto(mask):
        rows = [divmod(t, 2) for t in range(4) if mask >> t & 1]
        return [p for p in rows if not any(q != p and q[0] <= p[0] and q[1] <= p[1] for q in rows)]
    def costs(choices):
        return [
            min(col) for col in zip(*[(max(a[0]+b[0], a[1]+b[1]), max(a)+max(b)) for a,b in choices])]
    fronts = list(map(pareto, range(16)))
    assert costs(product(fronts[2], fronts[4])) == [1, 2]
    assert costs(product(fronts[6], repeat=2)) == [1, 2]
    assert costs((a,a) for a in fronts[6]) == [2, 2]
    return [costs(product(a,b)) if a and b else [-1,-1] for a,b in product(fronts, repeat=2)]

def E():
    out = []
    for t in range(11):
        n = t+2
        full = (1 << n)-1
        failures = []
        for s in range(1 << (n+1)):
            # Minimal model sets exactly the demanded variables. A forbidden
            # conjunction true here persists in every larger model.
            ones = s & full
            if s >> n and ones == full:
                failures.append(s.bit_count())
        assert failures == [n+1]
        out.append(min(failures))
    for h in range(11):
        always = [None]*(h+1)
        delayed = [None]*h + ['1']
        assert all(always[:t] == delayed[:t] for t in range(h+1))
        def extendible(stream, prefix):
            return not any(word and prefix.startswith(word) for word in stream)
        assert extendible(always, '1') and not extendible(delayed, '1')
        assert all(extendible(stream, '0') for stream in [always, delayed])
    return out

def center(n, r):
    worlds = list(product(range(n), range(r)))
    def mask(pred):
        return sum(1<<i for i,(x,c) in enumerate(worlds) if pred(x,c))
    tests = [mask(lambda x,c: tuple(sorted((x,c))) == pair)
             for pair in combinations(range(n),2) if pair[0] < r]
    conflicts = [(mask(lambda x,c: c==j and x==j), mask(lambda x,c: c==j and x!=j))
                 for j in range(r)]
    @cache
    def tree(s):
        if all(not (s & yes and s & no) for yes,no in conflicts):
            return 0
        return 1 + min(max(tree(s & t),tree(s & ~t)) for t in tests if s & t and s & ~t)
    for k in (1,2):
        for labels in combinations(range(n), k):
            assert tree(mask(lambda x,c: x in labels)) <= k-1
    value = tree((1<<len(worlds))-1)
    assert all(tree(t) == 0 for t in tests)
    tree.cache_clear()
    return value

def O():
    values = {(n,r):center(n,r) for n in range(2,7) for r in range(1,n)}
    assert values[6,3] == 12
    return list(values.values())

def H():
    out = []
    for n in [2,3]:
        agents = range(n)
        orders = list(permutations(agents))
        def profile(i):
            ranks = []
            for _ in range(2*n):
                i,d = divmod(i,len(orders))
                ranks.append([orders[d].index(j) for j in agents])
            assert i == 0
            return ranks
        pairs = (list(product(range(16),repeat=2)) if n==2
                 else [(t,(127*t+8071)%46656) for t in range(60)])
        assert len(set(pairs)) == len(pairs)
        costs = [[-4,3],[2,1]] if n==2 else [[(i-2*j)*(i+j+1) for j in agents] for i in agents]
        def search(profiles, allowed, forced=()):
            # Traverse allowed edges only. Reject a partial assignment once
            # any original pair with both partners fixed blocks in one list pair.
            def branch(left,right):
                if any(p[i][j]<p[i][left[i]] and p[n+j][i]<p[n+j][right[j]]
                       for p in profiles for i in left for j in right):
                    return
                if len(left)==n:
                    yield tuple(left[i] for i in agents)
                    return
                i = next(a for a in agents if a not in left)
                for j in agents:
                    if j not in right and (i,j) in allowed:
                        yield from branch({**left,i:j},{**right,j:i})
            left,right = dict(forced), {j:i for i,j in forced}
            if len(left)==len(right)==len(forced):
                yield from branch(left,right)
        all_edges = set(product(agents,repeat=2))
        for a,b in pairs:
            ps = [profile(a),profile(b)]
            common = all_edges.copy()
            for p in ps:
                common &= {e for w in search([p],all_edges) for e in enumerate(w)}
            conflicts = []
            for e,f in combinations(sorted(common),2):
                for side in (0,1):
                    if e[side] == f[side]:
                        if len({p[side*n+e[side]][e[1-side]] < p[side*n+e[side]][f[1-side]]
                                for p in ps}) > 1:
                            conflicts.append({e,f})
            cover = next(set(d) for size in range(len(common)+1)
                         for d in combinations(sorted(common),size)
                         if all(c.intersection(d) for c in conflicts))
            best = None
            for k in range(len(cover)+1):
                for forced in combinations(sorted(cover),k):
                    for w in search(ps,common-cover,forced):
                        assert set(w)==set(agents) and set(enumerate(w)) & cover == set(forced)
                        for p in ps:
                            for i,j in all_edges:
                                assert p[i][w[i]] <= p[i][j] or p[n+j][w.index(j)] <= p[n+j][i]
                        cost = sum(costs[i][j] for i,j in enumerate(w))
                        if best is None or cost < best[0]:
                            best = cost,w
            out.append([len(cover),None if best is None else best[0]])
    log("H infeasible", sum(cost is None for _,cost in out), "max k", max(k for k,_ in out))
    return out

def D():
    start = perf_counter()
    bits = [1<<i for i in range(6)]
    def live(z,o):
        return (z,o) if z and o else (0,0)
    inputs = [live(63^o,o) for o in range(0,64,2)]
    def split(row,a,b):
        z,o = row
        return bool(z&a and o&b or z&b and o&a)
    @cache
    def win(rows,t):
        if perf_counter()-start >= 180:
            raise TimeoutError("D exceeded 180s")
        if sum(max(0,(z|o).bit_count()-1) for z,o in rows) <= t:
            return True
        if t==0:
            return False
        pairs = sorted(combinations(bits,2), key=lambda p: -sum(split(row,*p) for row in rows))
        for a,b in pairs:
            if not any(split(row,a,b) for row in rows):
                break
            outcomes = [[live(z&~d,o&~d) for d in (a,b)] if split((z,o),a,b) else [(z,o)]
                        for z,o in rows]
            if all(win(tuple(sorted(child)),t-1) for child in product(*outcomes)):
                return True
        return False
    count = 0
    for rows in combinations_with_replacement(inputs,3):
        assert win(tuple(sorted(rows)),12),rows
        count += 1
    lower = center(6,3)
    assert (count,lower)==(5984,12)
    log("D", win.cache_info(), "seconds",perf_counter()-start)
    return [count,lower]

def V():
    # States are partitions of four singleton-compatible histories.
    def closed(p,h):
        return len({i%2 for i in range(4) if p[i]==p[h]}) == 1
    p = (0,0,1,2)
    q = (0,1,2,3)
    def viable(actual, frozen):
        return closed(p,actual) or (not frozen and closed(q,actual))
    for h,after in ((0,False),(2,True)):
        assert h%2 == 0 and viable(h,False) and viable(h,True)==after
    for x in range(31):
        assert any(Fraction(x,t)<1 for t in range(1,101))
        if x:
            assert all(Fraction(x,t)+Fraction(t,4*x)>=1 for t in range(1,101))
    def prices(d,fees):
        # Address is disclosed for free only after stopping. A paid read
        # can acquire each address bit or data cell before stopping.
        rows = list(product(range(2),repeat=len(fees)))
        address = [sum(b<<i for i,b in enumerate(row[:d])) for row in rows]
        answer = [row[d+address[k]] for k,row in enumerate(rows)]
        def done(S):
            return len({(address[k],answer[k]) for k in S}) == len({address[k] for k in S})
        @cache
        def adaptive(S):
            if done(S):
                return 0
            return min(fee+max(adaptive(tuple(k for k in S if rows[k][j]==bit)) for bit in (0,1))
                       for j,fee in enumerate(fees) if len({rows[k][j] for k in S})==2)
        fixed = sum(fees)
        for mask in range(1<<len(fees)):
            taken = [j for j in range(len(fees)) if mask>>j & 1]
            pools = {}
            for k,row in enumerate(rows):
                pools.setdefault(tuple(row[j] for j in taken),[]).append(k)
            if all(done(S) for S in pools.values()):
                fixed = min(fixed,sum(fees[j] for j in taken))
        return adaptive(tuple(range(len(rows)))),fixed
    price_list = [prices(1,[1,1,1]), prices(1,[1,2,2]), prices(2,[1]*6)]
    assert price_list == [(2,2),(3,4),(3,4)]
    def partitions(p):
        if len(p)==4:
            yield p
        else:
            for label in range(max(p)+2):
                yield from partitions(p+(label,))
    parts = list(partitions((0,)))
    faithful = [s for s in parts if [closed(s,h) for h in range(4)]==[False,False,True,True]]
    assert len(parts)==15 and faithful == [(0,0,1,2)] and not any(s[0]!=s[1] for s in faithful)
    log("V prices",price_list,"faithful",faithful)
    return [1,1,1,1]

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("requires assertions")
    data = {}
    log(sys.version)
    for f in (R,C,E,O,H,D,V):
        start = perf_counter()
        log("starting",f.__name__)
        data[f.__name__] = f()
        log("completed",f.__name__,"seconds",perf_counter()-start)
    print(json.dumps(data,separators=(',',':')))
