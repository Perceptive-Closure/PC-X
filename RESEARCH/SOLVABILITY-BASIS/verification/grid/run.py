"""Exhaustive V2 grid check. All monetary quantities include the denominator."""
from itertools import product
import json
import sys


def native_lists(keys, m, d):
    # The position of a profile identifies its ordered band list in product order.
    # Keep repeated profiles so that every realization participates.
    bands = [(a, b) for a in keys for b in keys if a <= b]
    return [
        tuple(d * sum(max(a - x, 0, x - b) for a, b in selection) for x in keys)
        for selection in product(bands, repeat=m)
    ]


def classes(keys, profiles, j):
    groups = {}
    for i, f in enumerate(profiles):
        record = tuple(min(f[x] + j * abs(x - z) for x in keys) for z in keys)
        groups.setdefault(record, []).append(i)
    assert sum(map(len, groups.values())) == len(profiles)
    return groups


def optimum(values, tariff):
    return min(v + t for v, t in zip(values, tariff))


def enumerate_range(n, m, cap, d):
    keys = range(n + 1)
    profiles = native_lists(keys, m, d)
    assert len(profiles) == ((n + 1) * (n + 2) // 2) ** m
    partitions = [classes(keys, profiles, j) for j in range(8)]
    result = []
    for tariff in product(range(0, d * cap + 1, d), repeat=n + 1):
        bills = [optimum(f, tariff) for f in profiles]
        for j, groups in enumerate(partitions):
            spread = loss = 0
            for record, members in groups.items():
                quoted = optimum(record, tariff)
                actual = [bills[i] for i in members]
                low, high = min(actual), max(actual)
                assert quoted <= low, (n, tariff, j, record)
                spread = max(spread, high - low)
                loss = max(loss, high - quoted)
            assert 0 <= spread <= loss, (n, tariff, j)
            if len(set(tariff)) == 1:
                assert loss == 0, (n, tariff, j)
            if j % d == 0:
                assert spread == loss, (n, tariff, j)
            result.append([spread, loss])
    return result


if __name__ == "__main__":
    json.dump([enumerate_range(3, 3, 3, 2), enumerate_range(4, 2, 2, 3)],
              sys.stdout, separators=(",", ":"))
    print()
