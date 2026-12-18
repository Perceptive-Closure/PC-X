"""Post-lock challenges to T39 v1. Run python audit.py."""
from itertools import product, combinations
from functools import reduce
from operator import and_

def subsets(n):
    return [s for j in range(n+1) for s in combinations(range(n),j)]

def conflicts():
    count = 0
    for p in product(range(8), repeat=3):
        blockers = []
        for s in subsets(3)[1:]:
            if not reduce(and_,(p[i] for i in s)) and all(not b <= set(s) for b in blockers):
                blockers.append(set(s))
        for q in product(range(4), repeat=3):
            edges = [reduce(int.__or__, (q[i]^q[min(b)] for i in b)) for b in blockers]
            for d in range(4):
                groups = {}
                for i in range(3):
                    t = d & q[i]
                    groups[t] = groups.get(t,7) & p[i]
                assert all(groups.values()) == all(e & d for e in edges)
                count += 1
    return count

def sensor(f):
    r = 2*f+1
    m = r+2
    bases = []
    for s in subsets(m+1):
        k = len(s) - (m in s)
        words = [set(),set()]
        for x,b in product(range(2),repeat=2):
            for bits in product(range(2),repeat=k):
                if sum(y!=x for y in bits)<=f:
                    words[x].add((x^b,b if m in s else None,bits))
        win = words[0].isdisjoint(words[1])
        assert win == (m in s or k>=r)
        if win and not any(b<set(s) for b in bases):
            bases.append(set(s))
    prices = [20+sum(4*r+1 if i==m else 4 for i in s) for s in bases]
    for k in [r,m]:
        broken = any(sum(bits)*2>k and sum(bits)<=f+1 for bits in product(range(2),repeat=k))
        assert broken == (k==r)
    return len(bases),min(prices),max(prices)

print('policy intersections tested', conflicts())
for f in [1,2]:
    print('f, bases, minimum price, maximum basis price', f,*sensor(f))
