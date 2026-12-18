"""Replay the five-installation T33 counterexample. Python 3.9+."""
from functools import lru_cache
from itertools import combinations

rows = dict(zip((0, 1, 2, 5, 10), ("00000", "10001", "01001", "10101", "01011")))
Q = "abcde"
W = tuple(rows)
subsets = ["".join(j) for n in range(len(Q)+1) for j in combinations(Q, n)]


def fibers(worlds, reads):
    cells = {}
    for w in worlds:
        key = "".join(rows[w][Q.index(q)] for q in reads)
        cells.setdefault(key, []).append(w)
    return tuple(map(tuple, cells.values()))


@lru_cache(None)
def worst(worlds, reads):
    if len(worlds) == 1:
        return 0
    return min((1 + max(worst(c, reads.replace(q, "")) for c in fibers(worlds, q))
                for q in reads), default=float("inf"))


uniform = []
for j in subsets:
    cells = fibers(W, j)
    if len(cells) == len(W):
        uniform.append(j)
    print(j or "-", len(j), cells)
minimal = [j for j in uniform if not any(set(k) < set(j) for k in uniform)]
assert minimal == ["abcd", "acde", "bcde"]
print("fixed minima", minimal)
prices = []
for w in W:
    j = next(j for j in subsets if (w,) in fibers(W, j))
    prices.append(len(j))
    print("realized", w, j, len(j))
    trace = ""
    policy = {"": "e", "e1": "a", "e1a1": "c", "e1a0": "d"}
    while trace in policy:
        q = policy[trace]
        trace += q + rows[w][Q.index(q)]
    outcome = {"e0": 0, "e1a1c0": 1, "e1a0d0": 2, "e1a1c1": 5, "e1a0d1": 10}[trace]
    assert outcome == w
    print("adaptive", w, trace, "dispatch", outcome, "service", 1, "cost", (len(trace)//2, 1))
triple = max(prices), worst(W, Q), min(map(len, uniform))
assert triple == (2, 3, 4)
print("max realized, adaptive, fixed", triple)

# Smallest joint violation for binary unit reads and distinct routes.
rows = dict(zip(range(4), ("10000", "01000", "00101", "00011")))
worst.cache_clear()
W = tuple(rows)
uniform = [j for j in subsets if len(fibers(W, j)) == len(W)]
prices = [min(len(j) for j in subsets if (w,) in fibers(W, j)) for w in W]
triple = max(prices), worst(W, Q), min(map(len, uniform))
assert triple == (1, 2, 3)
print("four routes", rows, "prices", triple, "uniform sets", uniform)
