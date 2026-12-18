"""X24 G0/v0 replay. python oracle.py reads the frozen protocol hash only."""
from collections import defaultdict, namedtuple
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
PIN = "b0d927c27d20e868026b41ac06e218a6f55c19bfae165008f3b21cd388900876"
World = namedtuple("World", "label lockers readings")
KEYS = ("adaptive_accept", "fixed_accept", "adaptive_id", "fixed_id")


def instances():
    for visible, length in product((True, False), range(1, 5)):
        rows = []
        for selector, veto, phase in product(range(4), range(5), range(1, 5)):
            # Left-rotate the forward cyclic list of non-vetoed lockers.
            remaining = [(veto + offset) % 5 for offset in (1, 2, 3, 4)]
            allowed = (remaining * 2)[phase - 1:phase - 1 + length]
            hi, lo = divmod(selector, 2)
            cells = [0] * 4
            cells[selector] = veto
            fields = [lo, hi] + cells
            if visible:
                lamps = [0] * 4
                lamps[phase - 1] = 1
                fields += lamps
            rows.append(World((veto, phase), frozenset(allowed), tuple(fields)))
        yield ("rank" if visible else "dark") + str(length), rows
    for name, sets in {"same": [(0,), (0,)], "common": [(0, 2), (1, 2)],
                       "conflict": [(0,), (1,)], "reveal": [(0,), (1,)]}.items():
        yield name, [World(w, frozenset(options), (w,) if name == "reveal" else ())
                     for w, options in enumerate(sets)]


def terminal(rows, cell, identify):
    # Use the largest permissible tied action. No dependence on a private row.
    first = rows[next(iter(cell))]
    if identify and any(rows[i].label != first.label for i in cell):
        return None
    shared = first.lockers.intersection(*(rows[i].lockers for i in cell))
    if shared:
        return [max(shared), first.label if identify else None]


def fixed(rows, identify):
    # One Boolean variable per purchase plan, packed into a single integer.
    # Row i can output a if every row invalidating a is separated from i.
    # Treat wrong label as invalidating every locker when ID is required.
    m = len(rows[0].readings)
    all_plans = (1 << (1 << m)) - 1
    columns = [sum(1 << plan for plan in range(1 << m) if plan >> q & 1)
               for q in range(m)]
    feasible = all_plans
    for row in rows:
        actions = dict.fromkeys(row.lockers, all_plans)
        for other in rows:
            separated = 0
            for col, x, y in zip(columns, row.readings, other.readings):
                if x != y:
                    separated |= col
            for a in actions:
                if a not in other.lockers or (identify and row.label != other.label):
                    actions[a] &= separated
        covered = 0
        for plans in actions.values():
            covered |= plans
        feasible &= covered
    if not feasible:
        return None
    cheapest = min((p for p in range(1 << m) if feasible >> p & 1), key=int.bit_count)
    fields = [q for q in range(m) if cheapest >> q & 1]
    groups = defaultdict(list)
    for i, w in enumerate(rows):
        groups[tuple(w.readings[q] for q in fields)].append(i)
    leaves = [[list(result), *terminal(rows, ids, identify)] for result, ids in groups.items()]
    return len(fields), {"fields": fields, "leaves": leaves, "winning_plans": feasible.bit_count()}


def adaptive(rows, identify):
    # Build every reachable compatible cell first, independent of the goal.
    # All observations immutable, no hidden costs, no order-dependent rights.
    root = frozenset(range(len(rows)))
    agenda, seen, graph = [root], {root}, {}
    for cell in agenda:
        graph[cell] = {}
        for q in reversed(range(len(rows[0].readings))):
            blocks = defaultdict(set)
            for i in cell:
                blocks[rows[i].readings[q]].add(i)
            if len(blocks) == 1:
                continue
            partition = {a: frozenset(group) for a, group in blocks.items()}
            graph[cell][q] = partition
            for part in partition.values():
                if part not in seen:
                    agenda.append(part)
                    seen.add(part)
    # Synchronous reachability layers. Level k is the first winning depth.
    won = {}
    for cell in agenda:
        out = terminal(rows, cell, identify)
        if out:
            won[cell] = {"deliver": out}
    levels = [len(won)]
    while root not in won:
        add = {}
        for cell in seen.difference(won):
            for q, groups in graph[cell].items():
                if all(child in won for child in groups.values()):
                    add[cell] = {"read": q, "answers": {str(a): won[g] for a, g in groups.items()}}
                    break
        if not add:
            return None
        levels.append(len(add))
        won.update(add)
    return len(levels) - 1, {"tree": won[root], "cells": len(seen), "layer_sizes": levels}


def obstruction(rows, identify):
    full = defaultdict(list)
    for i, w in enumerate(rows):
        full[w.readings].append(i)
    return {"failure": next(c for c in full.values() if not terminal(rows, c, identify))}


def veto_subsets(rows):
    result = {}
    for n in range(1, 6):
        for vetoes in combinations(range(5), n):
            applicable = [w.lockers for w in rows if w.label[0] in vetoes]
            result["".join(map(str, vetoes))] = sorted(frozenset.intersection(*applicable))
    return result


def controls():
    preferences = {"P": 0, "Q": 1}
    misses = {str(a): [p for p in preferences if preferences[p] != a] for a in (0, 1)}
    wins = {r: [int(a) for a, bad in misses.items() if set(r).isdisjoint(bad)]
            for r in ("P", "Q", "PQ")}
    regret = {}
    for s in (1, 3):
        regret[str(s)] = {}
        payoff = ((s, 0), (0, 2))
        for mode in ("raw", "normalized"):
            gaps = []
            for a in (0, 1):
                row = []
                for utilities in payoff:
                    spread = (max(utilities) - min(utilities)) if mode == "normalized" else 1
                    gap = Fraction(max(utilities) - utilities[a], spread)
                    assert gap.denominator == 1
                    row.append(gap.numerator)
                gaps.append(row)
            worst = list(map(max, gaps))
            regret[str(s)][mode] = {"gaps": gaps, "minimizers": [
                i for i, loss in enumerate(worst) if loss == min(worst)]}
    return {"wins": wins, "misses": misses}, regret


def compute():
    rosters, regret = controls()
    data = dict(rosters=rosters, regret=regret, prices={}, traces={},
                lottery={"conflict": "1/2", "reveal": "1"})
    for name, rows in instances():
        if name == "rank4":
            data["veto"] = veto_subsets(rows)
        prices, traces = [], {}
        for key in KEYS:
            identify = key.endswith("id")
            solve = fixed if key.startswith("fixed") else adaptive
            answer = solve(rows, identify)
            price, trace = answer if answer else (None, obstruction(rows, identify))
            prices.append(price)
            traces[key] = trace
        data["prices"][name], data["traces"][name] = prices, traces
    return data


def canonical(data):
    return (json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n").encode()


if __name__ == "__main__":
    assert sha256((BASE / "../primary/PROTOCOL.md").read_bytes()).hexdigest() == PIN
    data = compute()
    buf = canonical(data)
    out = BASE / "PREDICTIONS.json"
    if out.exists():
        assert out.read_bytes() == buf, "Locked oracle changed"
    else:
        with out.open("xb") as f:
            f.write(buf)
    print(sha256(buf).hexdigest(), data["prices"])
