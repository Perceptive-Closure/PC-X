"""Fixed grid enumeration, direct version. Use --H for the separate H run."""
from collections import Counter
from itertools import combinations_with_replacement, product
import json
from math import inf
import sys

GRID = range(3)
BANDS = tuple(combinations_with_replacement(GRID, 2))


def cost(x, bands):
    return sum(max(a - x, 0, x - b) for a, b in bands)


def bits(flags):
    return ''.join(str(int(v)) for v in flags)


def partition(lo, hi, bands, twice_caps):
    endpoints = {lo, hi}
    for a, b in bands:
        assert lo <= a <= b <= hi
        endpoints.update((a, b))
    table = [(cost(x, bands), x) for x in sorted(endpoints)]
    price, witness = min(table)
    # Re-evaluate by projecting the setting onto every band separately.
    assert sum(abs(witness - min(b, max(a, witness))) for a, b in bands) == price, bands
    common = max(a for a, b in bands) <= min(b for a, b in bands)
    assert (price == 0) == common, bands
    for cap in twice_caps:
        assert (2 * price <= cap) == any(2 * f <= cap for f, x in table), (bands, cap)
    return [price, bits(2 * price <= cap for cap in twice_caps)]


def held():
    small = [partition(0, 2, bands, range(9))
             for n in range(1, 5) for bands in product(BANDS, repeat=n)]
    assert len(small) == 1554 and sum(len(row[1]) for row in small) == 13986
    t = 10**9
    # Final column is twice the given cap, including the integer caps.
    extra = [
        (-5, 6, [(1, 5), (-4, 2), (0, 3)], [0, 1]),
        (-4, 7, [(2, 7), (-4, 2), (2, 2)], [0]),
        (0, 9, [(7, 9), (0, 2)], [0, 9, 10, 11]),
        (-8, 8, [(-6, -6), (4, 8), (-6, -6), (-8, 8)], [18, 20]),
        (0, 10, [(9, 10), (0, 1), (7, 8), (2, 3)], [16, 23, 24]),
        (0, 10, [(0, 1), (7, 8), (9, 10), (2, 3), (4, 6)], [22, 24]),
        (0, 6, [(6, 6), (0, 0), (0, 0), (0, 6)], [10, 12]),
        (-t, t, [(t, t), (-t, -t)], [4*t - 2, 4*t]),
    ]
    return small + [partition(*case) for case in extra]


def interface(a, b, bills):
    sums = [u + v for u, v in zip(a, b)]
    a1 = all(c != inf for c in bills)
    a2 = all(c == inf or c == s for c, s in zip(bills, sums))
    return bits([a1, a2, min(bills) == min(sums),
                 all(c == s for c, s in zip(bills, sums))])


def independence():
    z = (0, 0)
    assert interface(z, z, z) == '1111'
    assert interface(z, z, (inf, 0)) == '0110'
    assert interface(z, z, (1, 0)) == '1010'
    assert interface(z, z, (inf, 1)) == '0000'
    assert interface((1, 1), z, (1, 1)) == '1111' and min((1, 1)) > min(z)
    assert not [(u, v) for u in [0] for v in [1] if u == v]
    a = (0, 1)
    crossed = (1, 0)
    assert sorted(a) == sorted(crossed)
    assert min(map(sum, zip(a, a))) == 0 and min(map(sum, zip(a, crossed))) == 1
    rows = Counter(interface((x, y), (v, w), bills)
                   for x, y, v, w in product(range(2), repeat=4)
                   for bills in product((inf, 0, 1, 2), repeat=2))
    assert sum(rows.values()) == 256
    return rows


def admissions():
    def common(prices, requirements, subset):
        return min((price for i, price in enumerate(prices)
                    if all(mask & (1 << i) for j, mask in enumerate(requirements)
                           if subset & (1 << j))), default=inf)

    assert all(common([], (1, 2, 4), m) == inf for m in range(8))
    for mask in range(256):
        # A price p admits precisely the positive integer requirements <= p.
        needed = [i+1 for i in range(8) if mask & (1 << i)]
        assert min(p for p in range(9) if all(x <= p for x in needed)) == max([0] + needed)
    return [digit_string(common(GRID, (1, 2, 4, d, e), mask) for mask in range(32))
            for d, e in product(range(8), repeat=2)]


def digit_string(prices):
    return ''.join('9' if p == inf else str(p) for p in prices)


def members(mask, n):
    return [i for i in range(n) if (1 << i) & mask]


def button_examples():
    for n in range(1, 6):
        for promise in range(1 << n):
            # On the zero transcript either b remains possible if a label is unqueried.
            def solves(queries):
                transcripts = [set(tuple(b if i == j else 0 for j in queries)
                                   for i in members(promise, n)) for b in (0, 1)]
                return transcripts[0].isdisjoint(transcripts[1])
            optimum = min(mask.bit_count() for mask in range(1 << n)
                          if solves(members(mask, n)))
            assert optimum == promise.bit_count(), (n, promise)
    # One irreversible button reveals b on its pair and outputs 0 elsewhere.
    pairs = (3, 5, 6)
    for promise in (*pairs, 7):
        optimum = inf
        for button in pairs:
            possible = {(b, b if button & (1 << i) else 0)
                        for i in members(promise, 3) for b in (0, 1)}
            if (1, 0) not in possible:
                optimum = 1
        assert optimum == (inf if promise == 7 else 1)


def fixed_tests(k):
    # For a given receipt t, a common answer fails exactly when every j
    # survives. This requires all entries in the promise, on the all-zero
    # transcript. A test including the whole tuple separates position zero.
    masks = range(1, 8)
    choices = [members(m, 7) for m in range(128)]
    menus = []
    for promise in masks:
        tuples = list(product(members(promise, 3), repeat=k))
        good = []
        for index, tests in enumerate(choices):
            if all(any(all((i+1) & (1 << x) for x in t) for i in tests) for t in tuples):
                good.append(index)
        assert good
        menus.append(good)
    # Nonnegative costs allow discarding supersets of a successful choice.
    minimal = [[m for m in good if not any(u != m and u & m == u for u in good)]
               for good in menus]
    result = []
    for vector in product((0, 1, 2, inf), repeat=7):
        result.append(digit_string(min(sum(vector[i] for i in choices[m]) for m in menu)
                                   for menu in minimal))
    assert len(result) == 4**7
    return result


def errors(functions, scale):
    out = []
    for r in range(2 * scale + 1):
        envelopes = [tuple(min(scale * f[x] + r * abs(x-z) for x in GRID)
                           for z in GRID) for f in functions]
        for s in GRID:
            worst = ambiguity = 0
            for h in product(range(5), repeat=3):
                if min(h) or any(abs(x-y) > s for x, y in zip(h, h[1:])):
                    continue
                groups = {}
                for f, envelope in zip(functions, envelopes):
                    actual = scale * min(f[i] + h[i] for i in GRID)
                    estimate = min(envelope[i] + scale * h[i] for i in GRID)
                    assert estimate <= actual, (r, s, h, f)
                    worst = max(worst, actual-estimate)
                    groups.setdefault(envelope, []).append(actual)
                ambiguity = max(ambiguity, max(max(g) - min(g) for g in groups.values()))
            if s * scale <= r:
                assert worst == ambiguity == 0, (scale, r, s)
            out.append([worst, ambiguity])
    return out


def main():
    output = {'H': held()}
    if sys.argv[1:] != ['--H']:
        button_examples()
        output.update(I=independence(), A=admissions(), B=[fixed_tests(2), fixed_tests(3)],
                      C=errors(list(product(GRID, repeat=3)), 1),
                      Cq=errors([tuple(cost(i, bands) for i in GRID)
                                 for bands in product(BANDS, repeat=2)], 2))
    print(json.dumps(output, separators=(',', ':'), sort_keys=True))


if __name__ == '__main__':
    main()
