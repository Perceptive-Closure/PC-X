"""Check the finite examples in "The cost of a common answer".

Run with Python 3.10+ and no external packages:
    python3 pcx_cost_check.py

This checks finite decision tables, not the general proof. A bit mask encodes a
subset.  Tests are deterministic and passive. The receipt is free at stopping
and a new test cannot be chosen after it.
"""
from functools import lru_cache
from itertools import combinations, product
from math import inf

def bitset(items):
    return sum(1 << x for x in set(items))

def groups(keys):
    ans = {}
    for i, key in enumerate(keys):
        ans[key] = ans.get(key, 0) | (1 << i)
    return ans

def decision_dag(labels, receipts, allowed, tests, n):
    """Build exact minimax recurrences without using a covering formula.

    Vertices are sets of physical worlds. Stopping succeeds if some action
    works across the remaining worlds for each possible receipt. Useless or
    repeated tests can be deleted, even if they cost zero.
    """
    by_receipt = list(groups(receipts).values())
    actions = [bitset(i for i, a in enumerate(allowed) if a & (1 << j))
               for j in range(max(allowed).bit_length())]
    nodes = [()]  # node 0 has value zero
    @lru_cache(None)
    def node(s):
        if all(any((s & r) & ~a == 0 for a in actions) for r in by_receipt):
            return 0
        options = []
        for q, ones in enumerate(tests):
            t = s & ones
            if t != 0 and t != s:
                options.append((q, node(t), node(s ^ t)))
        nodes.append(tuple(options))
        return len(nodes)-1
    roots = [node(bitset(i for i, x in enumerate(labels) if b & (1 << x)))
             for b in range(1, 1 << n)]
    def prices(cost):
        v = [0]
        for ops in nodes[1:]:
            v.append(min((cost[j]+max(v[l], v[r]) for j,l,r in ops), default=inf))
        return tuple(v[i] for i in roots)
    return prices

def challenge(n, k):
    worlds = [(t,j) for t in product(range(n), repeat=k) for j in range(k)]
    labels = [t[j] for t,j in worlds]
    receipts = [t for t,_ in worlds]
    allowed = [((1 << k)-1) ^ (1 << j) for _,j in worlds]
    tests = [bitset(i for i,(t,j) in enumerate(worlds)
                    if j == 0 and all(a & (1 << x) for x in t))
             for a in range(1, 1 << n)]
    return labels,receipts,allowed,tests

def cover_lists(n,k):
    """Enumerate irredundant covers of all nonempty subsets of size at most k."""
    sets = list(range(1, 1 << n))
    result = []
    for b in sets:
        needs = [s for s in sets if s & ~b == 0 and s.bit_count() <= k]
        good = []
        for size in range(1,len(sets)+1):
            for choice in combinations(range(len(sets)),size):
                if any(set(prev).issubset(choice) for prev in good):
                    continue
                if all(any(s & ~sets[i] == 0 for i in choice) for s in needs):
                    good.append(choice)
        result.append(good)
    return result

def cover_prices(covers,cost):
    return tuple(min(sum(cost[i] for i in ids) for ids in choices) for choices in covers)

def check_profiles(n,k):
    covers = cover_lists(n,k)
    solve = decision_dag(*challenge(n,k),n)
    total = fixed = 0
    for cost in product((0,1,2,inf),repeat=(1 << n)-1):
        predicted, observed = cover_prices(covers,cost), solve(cost)
        if predicted != observed:
            raise AssertionError((n,k,cost,predicted,observed))
        total += 1
        fixed += (predicted == cost)
    print(f'n={n}, k={k}: {total:,} menus, {total*((1<<n)-1):,} price comparisons, '
          f'{fixed:,} distinct fixed cost tables')

def check_general_tasks():
    """All 4-world binary target assignments/3-valued exclusion assignments,
    128 menus of binary cuts up to complementation, and 3 receipt maps.
    Worlds 0 and 1 share a label. Branches can respond to earlier tests.
    """
    n = 3
    labels = (0,0,1,2)
    covers = cover_lists(n,2)
    count = 0
    for k in (2,3):
        for forbidden in product(range(k),repeat=4):
            allowed = [((1 << k)-1) ^ (1 << j) for j in forbidden]
            for receipt in [(0,0,0,0),(0,1,0,1),(0,0,1,1)]:
                solve = decision_dag(labels,receipt,allowed,range(1,8),n)
                for menu in range(128):
                    cost = tuple(1 if menu & (1 << i) else inf for i in range(7))
                    v = solve(cost)
                    if k == 2:
                        valid = v == cover_prices(covers,v)
                    else:
                        # With k=n the cover condition reduces to monotonicity.
                        valid = all(v[a-1]<=v[b-1] for a in range(1,8)
                                    for b in range(1,8) if a & ~b == 0)
                    if not valid:
                        raise AssertionError((k,forbidden,receipt,menu,v))
                    count += 1
    print(f'General four-world checks: {count:,} tasks')

def check_bit_blocks():
    """Expand some weighted tests into separate parity blocks of unit cost.
    Zero entries become free bits in the receipt. Infinite entries are absent.
    """
    jobs = [(2,(1,1,1,1,1,1,3)),(2,(0,0,2,0,1,1,inf)),
            (3,(1,1,1,1,1,1,4)),(3,(0,0,0,0,0,0,3))]
    for k,cost in jobs:
        x,r,a,q = challenge(3,k)
        labels,receipts,allowed,rows = [],[],[],[]
        for w in range(len(x)):
            free = tuple((col>>w)&1 for col,c in zip(q,cost) if c==0)
            blocks = []
            for col,c in zip(q,cost):
                if c in (0,inf):
                    continue
                value = (col>>w)&1
                blocks.append([v for v in range(1<<c) if v.bit_count()%2==value])
            for vals in product(*blocks):
                row = shift = 0
                for val,c in zip(vals,[z for z in cost if z not in (0,inf)]):
                    row |= val << shift
                    shift += c
                rows.append(row)
                labels.append(x[w])
                receipts.append((r[w], free))
                allowed.append(a[w])
        bits = [bitset(i for i,v in enumerate(rows) if (v>>j)&1)
                for j in range(sum(c for c in cost if c != inf))]
        actual = decision_dag(labels,receipts,allowed,bits,3)((1,)*len(bits))
        if actual != cover_prices(cover_lists(3,k),cost):
            raise AssertionError((k,cost,actual))
    print(f'Explicit unit-bit expansions: {len(jobs)} menus, {len(jobs)*7} prices')

def check_lines():
    """Exact table for x=b, y=b, x+y=2b+1. Every point satisfying any
    compatible equations has a substitute on the integer grid [-1,3]^2.
    Any intersection of two nonparallel lines is already on that grid.
    """
    grid = list(product(range(-1,4),repeat=2))
    for m in range(1,9):
        worlds = [(b,s,i) for b in range(2) for s in range(1 << m)
                  for i in ((0,) if s.bit_count()%2 else (1,2))]
        allowed = [bitset(t for t,(x,y) in enumerate(grid)
                          if (x==b,y==b,x+y==2*b+1)[i]) for b,s,i in worlds]
        tests = [bitset(t for t,(b,s,i) in enumerate(worlds) if ((2*s+b)>>j)&1)
                 for j in range(m+1)]
        sol = decision_dag([i for b,s,i in worlds],[0]*len(worlds),allowed,tests,3)
        actual = sol([1]*(m+1))
        if actual != (1,1,1,1,1,1,m+1):
            raise AssertionError((m,actual))
    print('Line family: 8 sizes, 56 prices')

def check_modes():
    """Check the coloring construction on all monotone prices in a small grid.
    Possible subsets A are vertices, an underpriced cover is a forbidden edge.
    """
    n,k = 3,2
    sets = tuple(range(1,1 << n))
    covers = cover_lists(n,k)
    solve = decision_dag(*challenge(n,k),n)
    counts = [0,0]
    for f in product((0,1,2,inf),repeat=len(sets)):
        if any(f[a-1]>f[b-1] for a in sets for b in sets if (a & ~b) == 0):
            continue
        edges = [choice for i,choices in enumerate(covers) for choice in choices
                 if sum(f[a] for a in choice) < f[i]]
        for coloring in range(1 << len(sets)):
            if any(len({(coloring>>a)&1 for a in edge}) == 1 for edge in edges):
                continue
            vals = [solve([v if ((coloring>>i)&1) == col else inf
                           for i,v in enumerate(f)]) for col in (0,1)]
            got = tuple(map(min,*vals))
            if got != f:
                raise AssertionError((coloring,f,got))
            counts[bool(edges)] += 1
            break
        else:
            raise AssertionError(('no two-mode coloring found',f))
    print('Three-label monotone tables by minimum menus:', counts)

def check_ramsey():
    """Count all two-colorings. For each survivor, solve every promise using
    the actual two test menus, including one fallback bit of price four.
    """
    for n in (5,6):
        pairs = list(combinations(range(n),2))
        triples = [bitset(pairs.index(e) for e in combinations(t,2))
                   for t in combinations(range(n),3)]
        good = 0
        labels,receipts,allowed,tests = challenge(n,2)
        for color in range(1<<len(pairs)):
            if any((color & t) in (0,t) for t in triples):
                continue
            good += 1
            menus = []
            for j in (0,1):
                cols = [tests[bitset(p)-1] for e,p in enumerate(pairs)
                        if ((color>>e)&1) == j]
                solve = decision_dag(labels,receipts,allowed,cols+[tests[-1]],n)
                menus.append(solve([1]*len(cols)+[4]))
            prices = tuple(map(min,*menus))
            target = tuple(1 if i.bit_count() <= 2 else 4 for i in range(1,1<<n))
            if prices != target:
                raise AssertionError((color,prices,target))
            # Verify the same construction with the four-price test expanded
            # into four separate unit reads. The receipt still reveals only t.
            rows = [(w,u) for w in range(len(labels)) for u in range(16)
                    if u.bit_count()%2 == ((tests[-1] >> w)&1)]
            xl = [labels[w] for w,u in rows]
            xr = [receipts[w] for w,u in rows]
            xa = [allowed[w] for w,u in rows]
            blocks = [bitset(i for i,(_,u) in enumerate(rows) if (u >> j)&1)
                      for j in range(4)]
            expanded = []
            for j in (0,1):
                chosen = [tests[bitset(p)-1] for e,p in enumerate(pairs)
                          if ((color>>e)&1) == j]
                cols = [bitset(i for i,(w,u) in enumerate(rows) if (test >> w)&1)
                        for test in chosen]
                solve = decision_dag(xl,xr,xa,cols+blocks,n)
                expanded.append(solve([1]*(len(cols)+4)))
            if tuple(map(min,*expanded)) != target:
                raise AssertionError(('unit costs',color))
        if good != {5:12,6:0}[n]:
            raise AssertionError((n,good))
        print(f'K{n}: {good} of {1<<len(pairs):,} two-colorings avoid monochrome '
              f'triangles, {good*((1<<n)-1)} prices checked in each of two encodings')

if __name__=='__main__':
    for k in (2,3):
        check_profiles(3,k)
    check_general_tasks()
    check_bit_blocks()
    check_lines()
    check_modes()
    check_ramsey()
    print('All comparisons passed.')
