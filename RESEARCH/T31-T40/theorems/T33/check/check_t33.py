"""T33. Independent exhaustive finite checks. Run python -B check_t33.py."""
from functools import lru_cache
from itertools import product
from math import inf


def masks(n):
    return range(1 << n)


def contains(s, t):
    return s & t == t


def minimal(sets):
    return {s for s in sets if not any(t != s and contains(s, t) for t in sets)}


def verify(n, actions, tests, costs):
    # Bit i of a dispatch mask means that the command delivers in world i.
    full = (1 << n) - 1
    menu = (1 << len(tests)) - 1
    bits = [1 << i for i in range(n)]
    ready = {s for s in masks(n) if s and any(contains(a, s) for a in actions)}
    blockers = minimal(set(masks(n)) - ready - {0})
    js = list(masks(len(tests)))
    price = [sum(c for q, c in enumerate(costs) if j >> q & 1) for j in js]
    fixed = set()
    local = [set() for _ in bits]

    def edge(l, r=None):
        return sum(1 << q for q, t in enumerate(tests)
                   if (0 < l & t < l if r is None else l & (~t if t & r else t)))

    # Direct dispatch check for every physical transcript versus P4.
    for j in js:
        cells = {}
        for i, w in enumerate(bits):
            key = tuple(bool(t & w) for q, t in enumerate(tests) if j >> q & 1)
            cells[key] = cells.get(key, 0) | w
        for cell in cells.values():
            for i, w in enumerate(bits):
                if w & cell:
                    assert (cell in ready) == all(j & edge(l, w) for l in blockers)
                    if cell in ready:
                        local[i].add(j)
        if all(c in ready for c in cells.values()):
            fixed.add(j)
        assert (j in fixed) == all(j & edge(l) for l in blockers)

    # Construct success sets of all trees of worst *syntactic* price <= b.
    # Fill impossible answer branches by a free dummy leaf. At each root the
    # success mask is the union of the two masked continuation success sets.
    @lru_cache(None)
    def success(available, b):
        result = {0, *actions}
        for q, t in enumerate(tests):
            if available >> q & 1 and costs[q] <= b:
                children = success(available ^ (1 << q), b - costs[q])
                result.update((a & t) | (d & ~t) for a in children for d in children)
        return result

    @lru_cache(None)
    def predicted(s):
        if s in ready:
            return 0
        return min((costs[q] + max(predicted(s & t), predicted(s & ~t))
                    for q, t in enumerate(tests) if 0 < s & t < s), default=inf)

    for s in range(1, full + 1):
        actual = next((b for b in range(sum(costs) + 1)
                       if any(contains(a, s) for a in success(menu, b))), inf)
        assert actual == predicted(s)
    cheapest = lambda suites: min((price[j] for j in suites), default=inf)
    prices = max(map(cheapest, local)), predicted(full), cheapest(fixed)
    assert prices[0] <= prices[1] <= prices[2]
    return prices, len(fixed), minimal(fixed), [minimal(v) for v in local]


four = verify(4, [1, 2, 4, 8], [1, 2, 4, 8, 3], [1] * 5)
assert four[:2] == ((1, 2, 3), 14) and len(four[2]) == 8
five = verify(5, [1, 2, 4, 8, 16], [10, 20, 8, 16, 30], [1] * 5)
assert five[0] == (2, 3, 4) and five[2] == {15, 29, 30} and five[3][0] == {3, 16}
print('C1', four, 'five ports', five)
# All antichains of nonempty success sets on three worlds. Every nonconstant
# binary question up to complementation, each absent or priced 0, 1 or 2.
count = 0
for mask in masks(7):
    acts = {i for i in range(1, 8) if (mask >> (i - 1)) & 1}
    if minimal(acts) != acts:
        continue
    for p in product((-1, 0, 1, 2), repeat=3):
        verify(3, acts, [1 << i for i, c in enumerate(p) if c >= 0],
               [c for c in p if c >= 0])
        count += 1
assert count == 1216
print('P4/P5 three-world instances', count)
