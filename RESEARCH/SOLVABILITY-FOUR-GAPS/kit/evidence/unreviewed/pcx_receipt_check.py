"""Finite checks for PC-X-Receipt-Bounds.pdf. Python 3.10+, standard library.

No imports from the PC-X archive. Each world is fixed before any tests.
Run with assertions enabled. This is finite regression evidence only.
"""
from functools import lru_cache
from itertools import combinations, product
from math import comb, inf


def bits(mask):
    while mask:
        b = mask & -mask
        yield b
        mask -= b


def native(worlds, tests):
    """Exact optimal decision tree on explicit world subsets.
    Each world = (one-hot label, receipt, required bit, tuple of test replies).
    Test outputs may be arbitrary finite symbols. A receipt is used only to stop.
    """
    masks = [dict() for _ in tests]
    labels, by_receipt = {}, {}
    for i, (label, receipt, bit, replies) in enumerate(worlds):
        m = 1 << i
        labels[label] = labels.get(label, 0) | m
        row = by_receipt.setdefault(receipt, [0, 0])
        row[bit] |= m
        for groups, value in zip(masks, replies, strict=True):
            groups[value] = groups.get(value, 0) | m
    cols = [(price, tuple(g.values())) for price, g in zip(tests, masks)]
    @lru_cache(None)
    def solve(s):
        if all(not (s & a and s & b) for a, b in by_receipt.values()):
            return 0
        best = inf
        for price, groups in cols:
            if price >= best:
                continue
            children = [s & g for g in groups if s & g]
            if len(children) >= 2:
                best = min(best, price + max(map(solve, children)))
        return best
    return lambda promise: solve(sum(labels.get(i, 0) for i in bits(promise)))


def universal_worlds(n, R, caps):
    """All reply vectors consistent with a single hidden triple."""
    menu = [a for a in caps if caps[a] < inf]
    for i, j, b in product(range(n), range(R), range(2)):
        x = 1 << i
        domains = [[v for v in range(1 << R)
                    if not a & x or (v >> j) & 1 == b] for a in menu]
        for replies in product(*domains):
            yield x, j, b, replies


def reduced(n, R, caps):
    """Dynamic program on possible labels per receipt and required bit."""
    menu = [(a, price) for a, price in caps.items() if price < inf]
    @lru_cache(None)
    def value(rows):
        if all(not p or not q for p, q in rows):
            return 0
        best = inf
        for a, price in menu:
            if price >= best or not any(p & a and q & a for p,q in rows):
                continue
            moves = [((p, q & ~a), (p & ~a, q)) for p,q in rows]
            worst = 0
            for nxt in product(*moves):
                if any(p or q for p,q in nxt):
                    worst = max(worst, value(nxt))
                if price + worst >= best:
                    break
            best = min(best, price + worst)
        return best
    return lambda promise: value(((promise,promise),)*R)


def compressed(n, caps):
    """Binary tests, n-1 receipts, all available sets. Output bits are XORs."""
    menu = [a for a,c in caps.items() if c < inf]
    worlds = []
    for x, j, b in product(bits((1 << n)-1), bits((1 << (n-1))-1), range(2)):
        replies = [int(bool(a & x) and b != bool(a & j)) for a in menu]
        worlds.append((x,j,b,replies))
    return native(worlds, [caps[a] for a in menu])


def cover(n, caps):
    """Minimum cost to cover all unordered pairs including repeated labels."""
    points = [x for x in range(1, 1 << n) if x.bit_count() <= 2]
    def code(a):
        return sum(1 << i for i,p in enumerate(points) if p & a == p)
    menu = [(code(a), c) for a,c in caps.items() if c < inf]
    @lru_cache(None)
    def cost(s):
        if not s:
            return 0
        bit = s & -s
        return min((c + cost(s & ~t) for t,c in menu if bit & t), default=inf)
    return lambda b: cost(code(b))


def star(n, R, early):
    """A physical test per pair touching a center. A miss is 0."""
    labels = list(bits((1 << n)-1))
    centers = labels[:R]
    edges = [e for e in combinations(labels,2) if set(e).intersection(centers)]
    worlds = []
    for c, x in product(centers,labels):
        replies = [int(x != c and x in e and c in e) for e in edges]
        if early:
            replies = [c] + replies
        worlds.append((x,0 if early else c,int(x==c),replies))
    return native(worlds, ([0] if early else []) + [1]*len(edges))


def check_vector_recurrence():
    count = 0
    for n, menu, prices in [(2, [1,2,3], [0,1,2,inf]),
                             (3, [1,2,3,4,5,6,7], [1,inf])]:
        for R in [1,2]:
            for weights in product(prices, repeat=len(menu)):
                caps = dict(zip(menu, weights))
                exact = native(universal_worlds(n, R, caps),
                               [c for c in weights if c < inf])
                dp = reduced(n, R, caps)
                for b in range(1,1 << n):
                    assert dp(b) == exact(b), (n,R,caps,b,dp(b),exact(b))
                    count += 1
    print(f"Explicit vector worlds versus reduced recurrence: {count:,} prices matched.")


def check_all_covers():
    n = 3
    count = 0
    for weights in product((0, 1, inf), repeat=7):
        caps = dict(zip(range(1, 8), weights))
        x = compressed(n, caps)
        y = cover(n, caps)
        for b in range(1, 8):
            assert x(b) == y(b), (caps,b,x(b),y(b))
            count += 1
    print(f"Binary construction versus weighted pair cover: {count:,} prices matched.")


def check_stars():
    count = 0
    for n in range(2,7):
        for R in range(1,n):
            late, early = star(n,R,False), star(n,R,True)
            for b in range(1, 1 << n):
                s = b.bit_count()
                t = (b & ((1 << R)-1)).bit_count()
                target = comb(s,2) - comb(s-t,2)
                assert late(b) == target, (n,R,b,late(b),target)
                assert early(b) == (s-1 if t else 0), (n,R,b,early(b))
                count += 2
    print(f"Early and late star fixtures: {count:,} prices matched.")



def check_six_three():
    """A constructive upper check for D(6,3) <= 12.

    Each row is (zero labels, one labels). Row permutation and exchanging
    the two bit names within any row preserve the pair game. Fill initial
    blanks arbitrarily to make a harder full row. Ignore automatic
    eliminations in rows with no conflict on the selected pair. This
    retains extra possibilities and therefore cannot spuriously help.
    """
    from itertools import combinations_with_replacement
    full = 63
    pairs = [x for x in range(1,64) if x.bit_count()==2]
    def canonical(rows):
        return tuple(sorted((min(a,b), max(a,b)) for a,b in rows if a and b))
    def separate_bound(rows):
        return sum((a|b).bit_count()-1 for a,b in rows)
    @lru_cache(None)
    def certified(rows, budget):
        if separate_bound(rows) <= budget:
            return True
        if not budget:
            return False
        # Early rejection only prunes search. A positive answer always
        # requires a strategy for every possible answer to a chosen pair.
        if max((a|b).bit_count()-1 for a,b in rows) > budget:
            return False
        trials = {}
        for z in pairs:
            branches = [((a,b & ~z),(a & ~z,b)) if a & z and b & z
                        else ((a,b),) for a,b in rows]
            if not any(len(v)==2 for v in branches):
                continue
            children = frozenset(canonical(u) for u in product(*branches))
            trials[children] = max(map(separate_bound,children))
        for children in sorted(trials, key=trials.get):
            if all(certified(t,budget-1)
                   for t in sorted(children,key=separate_bound,reverse=True)):
                return True
        return False
    count = 0
    for masks in combinations_with_replacement(range(32),3):
        rows = canonical((p,full ^ p) for p in masks)
        assert certified(rows,12), masks
        count += 1
    assert count == 5984
    print(f"Six labels, three receipts: all {count:,} starting row multisets fit 12 tests.")

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run without -O so that assertions are checked.")
    check_vector_recurrence()
    check_all_covers()
    check_stars()
    check_six_three()
    print("All finite comparisons passed.")

