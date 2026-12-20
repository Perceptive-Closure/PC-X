"""Exact anchor-only calculation for the two ordered V2 ranges."""

import json
import sys
from itertools import product


def envelope(tariff, weight):
    """At each integer anchor minimize the scaled bill plus weight * distance."""
    return tuple(
        min(cost + weight * abs(a - x) for x, cost in enumerate(tariff))
        for a in range(len(tariff))
    )


def widths(n, m, cap, denominator):
    rows = []
    for values in product(range(cap + 1), repeat=n + 1):
        tariff = tuple(denominator * value for value in values)
        full = denominator * m
        top = envelope(tariff, full)
        gaps = {}
        for j in range(8):
            k = min(m, (j + denominator - 1) // denominator)
            spread_weight = denominator * k
            loss_weight = min(full, j)
            for weight in (spread_weight, loss_weight):
                if weight not in gaps:
                    low = envelope(tariff, weight)
                    gaps[weight] = max(x - y for x, y in zip(top, low))
            rows.append([gaps[spread_weight], gaps[loss_weight]])
    return rows


if __name__ == "__main__":
    json.dump([widths(3, 3, 3, 2), widths(4, 2, 2, 3)], sys.stdout,
              separators=(",", ":"))
    print()
