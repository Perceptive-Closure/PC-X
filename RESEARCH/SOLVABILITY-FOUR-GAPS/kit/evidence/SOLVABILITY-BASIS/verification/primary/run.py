"""Deterministic primary checks for protocol v1. Optional argument H runs H alone."""

import json
import sys
from collections import Counter
from itertools import product
from math import inf

X = range(3)
BANDS = tuple((a, b) for a in X for b in X if a <= b)


def distance(x, band):
    a, b = band
    return max(a - x, 0, x - b)


def band_cost(x, bands):
    return sum(distance(x, band) for band in bands)


def band_cases():
    # Store every cap multiplied by two.
    for n in range(1, 5):
        for bands in product(BANDS, repeat=n):
            yield 0, 2, bands, range(9)
    big = 10**9
    yield -5, 6, [(1, 5), (-4, 2), (0, 3)], [0, 1]
    yield -4, 7, [(2, 7), (-4, 2), (2, 2)], [0]
    yield 0, 9, [(7, 9), (0, 2)], [0, 9, 10, 11]
    yield -8, 8, [(-6, -6), (4, 8), (-6, -6), (-8, 8)], [18, 20]
    yield 0, 10, [(9, 10), (0, 1), (7, 8), (2, 3)], [16, 23, 24]
    yield 0, 10, [(0, 1), (7, 8), (9, 10), (2, 3), (4, 6)], [22, 24]
    yield 0, 6, [(6, 6), (0, 0), (0, 0), (0, 6)], [10, 12]
    yield -big, big, [(big, big), (-big, -big)], [4*big-2, 4*big]


def H():
    output = []
    for lo, hi, bands, caps in band_cases():
        n = len(bands)
        ends = sorted((x, side, i) for i, band in enumerate(bands)
                      for side, x in enumerate(band))
        x0, x1 = ends[n-1][0], ends[n][0]
        price = sum(x for x, _, _ in ends[n:]) - sum(b for _, b in bands)
        assert lo <= x0 <= x1 <= hi, bands
        assert price == band_cost(x0, bands) == band_cost(x1, bands), bands
        assert (price == 0) == (max(a for a, _ in bands) <= min(b for _, b in bands)), bands

        marks = Counter(i for _, _, i in ends[:n])
        left = [i for i in range(n) if marks[i] == 2]
        right = [i for i in range(n) if marks[i] == 0]
        pairs = list(zip(left, right, strict=True))
        assert len(set(left + right)) == 2 * len(pairs) <= n, bands
        lower = 0
        for i, j in pairs:
            gap = bands[j][0] - bands[i][1]
            assert gap >= 0, (bands, i, j)
            assert gap == distance(x0, bands[i]) + distance(x0, bands[j]), (bands, i, j)
            lower += gap
        assert lower == price, (bands, lower, price)
        bits = ""
        for cap in caps:
            feasible = 2*price <= cap
            assert feasible == (2*band_cost(x0, bands) <= cap) == (2*lower <= cap), (bands, cap)
            bits += str(int(feasible))
        output.append([price, bits])
    assert len(output) == 1554+8
    assert sum(len(bits) for _, bits in output[:1554]) == 13986
    assert any(price > 0 and "1" in bits for price, bits in output)
    return output


def comparisons(a, b, bills):
    matched = tuple(x + y for x, y in zip(a, b))
    installed = tuple(i for i, c in enumerate(bills) if c is not None)
    a1 = len(installed) == 2
    a2 = all(bills[i] == matched[i] for i in installed)
    price = min((bills[i] for i in installed), default=inf)
    restricted = tuple(bills[i] == matched[i] for i in range(2))
    return a1, a2, price == min(matched), restricted


def I():
    counts = Counter()
    vectors = list(product(range(2), repeat=2))
    for a, b in product(vectors, repeat=2):
        for bills in product((None, 0, 1, 2), repeat=2):
            a1, a2, exact, same = comparisons(a, b, bills)
            assert (a1 and a2) == all(same), (a, b, bills)
            assert not all(same) or exact, (a, b, bills)
            counts["".join(str(int(t)) for t in (a1, a2, exact, all(same)))] += 1
    assert sum(counts.values()) == 256
    z = (0, 0)
    assert comparisons(z, z, z) == (True, True, True, (True, True))
    assert comparisons(z, z, (None, 0)) == (False, True, True, (False, True))
    assert comparisons(z, z, (1, 0)) == (True, False, True, (False, True))
    for setup in (0, 1):
        local = (setup, setup)
        assert comparisons(local, z, local) == (True, True, True, (True, True))
        assert min(local) == setup
    assert min((0 for i in (0,) for j in (1,) if i == j), default=inf) == inf
    a = (0, 1)
    for b, expected in ((a, 0), (a[::-1], 1)):
        assert min(a) + min(b) == 0
        assert min(a[i]+b[i] for i in range(2)) == expected
    return dict(counts)


def digits(prices):
    return "".join("9" if p == inf else str(p) for p in prices)


def jump_prices(offers, size):
    # For each strictly increased price admit every subcollection of the new offer.
    prices = [inf] * (1 << size)
    for cost, covers in sorted(offers):
        subset = covers
        while True:
            if prices[subset] == inf:
                prices[subset] = cost
            if not subset:
                break
            subset = (subset-1) & covers
    return prices


def A():
    result = []
    for first, second in product(range(8), repeat=2):
        offers = []
        for i in X:
            bit = 1 << i
            covers = bit | (8 if first & bit else 0) | (16 if second & bit else 0)
            offers.append((i, covers))
        prices = jump_prices(offers, 5)
        assert prices[0] == 0 and [prices[1 << i] for i in X] == list(X), (first, second)
        result.append(digits(prices))
    assert jump_prices([], 5) == [inf]*32
    prefix = jump_prices([(i, (1 << i)-1) for i in range(9)], 8)
    assert prefix == [mask.bit_length() for mask in range(256)]
    return result


def C(two_bands):
    scale = 2 if two_bands else 1
    if two_bands:
        costs = [tuple(2*band_cost(x, bands) for x in X)
                 for bands in product(BANDS, repeat=2)]
    else:
        costs = list(product(X, repeat=3))
    assert len(costs) == (36 if two_bands else 27)

    def price(f, h):
        return min(f[i]+h[i] for i in X)

    result = []
    for r in range(2*scale+1):
        classes = {}
        for f in costs:
            e = tuple(min(f[x]+r*abs(x-z) for x in X) for z in X)
            assert min(f) == min(e) and all(e[x] <= f[x] for x in X), (r, f)
            classes.setdefault(e, []).append(f)
        for s in X:
            loss = width = 0
            for h0 in product(range(5), repeat=3):
                if min(h0) or any(abs(a-b) > s for a, b in zip(h0, h0[1:])):
                    continue
                h = tuple(scale*v for v in h0)
                for e, group in classes.items():
                    actual = [price(f, h) for f in group]
                    loss = max(loss, max(actual)-price(e, h))
                    width = max(width, max(actual)-min(actual))
            assert 0 <= width <= loss, (r, s)
            assert (loss == 0) == (s*scale <= r), (r, s, loss)
            result.append([loss, width])
    return result


def minimax_graph(starts, tests, conflicts, irreversible=False):
    # A state is a bit set of worlds. Stop at 0 if every receipt allows
    # a common answer. Both children of a splitting test are strictly smaller.
    nodes = [[], []]  # indices 0 and 1 have fixed costs 0 and infinity
    indices = {}

    def visit(state, stopped=False):
        if not any(state & c == c for c in conflicts):
            return 0
        if stopped:
            return 1
        if state not in indices:
            edges = []
            for test, positives in enumerate(tests):
                yes = state & positives
                no = state ^ yes
                if yes and no:
                    edges.append((test, visit(yes, irreversible), visit(no, irreversible)))
            indices[state] = len(nodes)
            nodes.append(edges)
        return indices[state]

    roots = [visit(state) for state in starts]

    def solve(prices):
        costs = [0, inf]
        for edges in nodes[2:]:
            best = inf
            for test, yes, no in edges:
                if prices[test] < best:
                    best = min(best, prices[test] + max(costs[yes], costs[no]))
            costs.append(best)
        return [costs[root] for root in roots]

    return solve


def extra_B():
    for n in range(1, 6):
        # Two worlds per possible label. Opposite hidden bits conflict.
        zeros = [1 << (2*i) for i in range(n)]
        ones = [2 << (2*i) for i in range(n)]
        conflicts = [x | y for x in zeros for y in ones]
        starts = [sum(3*zeros[i] for i in range(n) if mask & (1 << i))
                  for mask in range(1 << n)]
        prices = minimax_graph(starts, ones, conflicts)([1]*n)
        assert prices[-1] == n and max(prices[:-1]) <= n-1, (n, prices)
    # Each pair's button distinguishes those two labels in one binary
    # observation. An outsider shares an outcome. No second observation.
    pairs = [3, 5, 6]
    solve = minimax_graph(pairs + [7], [1, 4, 2], pairs, irreversible=True)
    assert solve([1, 1, 1]) == [1, 1, 1, inf]


def B():
    extra_B()
    masks = range(1, 8)
    results = []
    for k in (2, 3):
        tuples = list(product(X, repeat=k))
        worlds = [(t, j) for t in tuples for j in range(k)]
        starts = [sum(1 << w for w, (t, j) in enumerate(worlds) if mask & (1 << t[j]))
                  for mask in masks]
        tests = [sum(1 << w for w, (t, j) in enumerate(worlds)
                     if j == 0 and all(mask & (1 << x) for x in t)) for mask in masks]
        # For receipt t each surviving j vetoes j. All k vetoes block stopping.
        conflicts = [((1 << k)-1) << (k*i) for i in range(len(tuples))]
        solve = minimax_graph(starts, tests, conflicts)
        assert solve([inf]*7) == [inf]*7 and solve([1]*7) == [1]*7, k
        rows = []
        for prices in product((0, 1, 2, inf), repeat=7):
            values = solve(prices)
            assert all(p == inf or 0 <= p <= 8 for p in values), (k, prices, values)
            rows.append(digits(values))
        assert len(rows) == 4**7
        results.append(rows)
    return results


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["H"]):
        raise SystemExit("usage: run.py [H]")
    out = {"H": H()}
    if len(sys.argv) == 1:
        out.update(I=I(), A=A(), B=B(), C=C(False), Cq=C(True))
    print(json.dumps(out, separators=(",", ":")))

