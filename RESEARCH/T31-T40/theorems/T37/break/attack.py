"""Finite G0 game, Python 3. No input or dependencies."""
import itertools as it
import json
from collections import Counter

def acts(mask, count):
    return [i for i in range(count) if mask >> i & 1]

def runs(rows, query, plan):
    # Slot one = forced wait (None) or compulsory charged read of a set-valued bit.
    for world, row in enumerate(rows):
        support = 1 if query is None else query[world]
        for bit in acts(support, 2):
            cmd = plan[bit]
            yield dict(spec=world, observed=["start", "wait" if query is None else bit],
                       act=cmd, accepted=bool(row >> cmd & 1),
                       spent=[int(query is not None), 1], end="absorbed")

def solve(rows, width, query):
    return [p for p in it.product(range(width), repeat=1 if query is None else 2)
            if all(r["accepted"] for r in runs(rows, query, p))]

def intersect(masks, full):
    for m in masks:
        full &= m
    return full

counts = Counter()
# Exhaust all nonempty acceptance rows and all nonempty binary response supports.
for rows in it.product(range(1, 8), repeat=3):
    base = solve(rows, 3, None)
    assert bool(base) == bool(intersect(rows, 7))
    pair_ok = all(a & b for a, b in it.combinations(rows, 2))
    counts["pairwise_only"] += int(pair_ok and not base)
    for q in it.product(range(1, 4), repeat=3):
        win = solve(rows, 3, q)
        by_cell = all(intersect([a for a,b in zip(rows,q) if b & bit], 7) for bit in (1,2))
        assert bool(win) == by_cell
        counts["price_0" if base else "price_1" if win else "impossible"] += 1

fixtures = []
for rows,q,width in [((1,2),None,2), ((5,6),None,3), ((6,5,3),None,3),
                     ((1,3,2),(1,3,2),2), ((1,3,2),(1,3,3),2)]:
    plans = it.product(range(width), repeat=1 if q is None else 2)
    fixtures.append(dict(rows=rows, supports=q, width=width, winning=solve(rows,width,q),
                         policies=[dict(plan=p, paths=list(runs(rows,q,p))) for p in plans]))
print(json.dumps(dict(counts=counts, fixtures=fixtures), indent=2, sort_keys=True))
