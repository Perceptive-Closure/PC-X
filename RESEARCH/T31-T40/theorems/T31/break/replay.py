"""T31 blind tests. Run with CPython 3.10+ and assertions enabled."""
from collections import Counter
from itertools import product
import json
from math import inf

D = (0, 1)
SUFFIX = tuple(product(D, repeat=4))  # action at observation o and fresh proposal q
FIRST = tuple(product(D, repeat=2))   # action at first proposal p


def oracle(row, a, c, b):
    """Enumerate response tables. Walk every supported history without computing V."""
    support, service = row[:2], row[2:]
    winners = set()
    for policy in SUFFIX:
        ok = True
        for w in D:
            if support[w] == 0:  # forced unsafe event, not empty support
                ok = False
            for o in D:
                if support[w] & (1 << o):
                    for q in D:
                        z = policy[2 * o + q]
                        if c[a] > b or c[a] + c[z] > b or not (service[w] & (1 << z)):
                            ok = False
        if ok:
            winners.add(policy)
    return winners


def kernel(row, a, c, b):
    """Compute K and tabulate every arbitrary second-round selector from its menus."""
    support, service = row[:2], row[2:]
    if 0 in support:
        return False, set()
    menus, values = {}, []
    for o in D:
        belief = [w for w in D if support[w] & (1 << o)]
        if not belief:
            menus[o] = D  # irrelevant entries on total tables
            continue
        good = [z for z in D if all(service[w] & (1 << z) for w in belief)]
        values.append(min((c[z] for z in good), default=inf))
        menus[o] = [z for z in good if c[z] <= b - c[a]]
    admitted = c[a] + max(values) <= b
    selectors = set(product(menus[0], menus[0], menus[1], menus[1]))
    return admitted, selectors


def exhaustive():
    """The two action subtrees are products over disjoint public histories."""
    counts = Counter()
    rows = tuple(product(range(4), repeat=4))
    for c, b in product(FIRST, range(3)):
        summaries = [[], []]
        for a, row in product(D, rows):
            winners = oracle(row, a, c, b)
            admitted, selectors = kernel(row, a, c, b)
            assert admitted == bool(winners) and winners == selectors, (a, row, c, b)
            summaries[a].append((len(winners), admitted))
        for left, right in product(*summaries):
            table = (left, right)
            menu = {a for a in D if table[a][1]}
            unions = [set(), set()]
            for first in FIRST:
                if table[first[0]][0] * table[first[1]][0]:
                    for p in D:
                        unions[p].add(first[p])
            assert unions == [menu, menu], (c, b, left, right)
            counts[len(menu)] += 1
    assert sum(counts.values()) == 16**4 * 4 * 3
    return dict(sorted(counts.items()))


def boundary():
    # All three root menus also have a free direct-service alternative.
    # Second actions U,V have incomparable prices. Inspect their actual cost pairs.
    vectors = ((1, 0), (0, 1))
    trials = []
    for cap in ((1, 0), (0, 1), (0, 0)):
        feasible = [x for x in vectors if all(p <= q for p, q in zip(x, cap))]
        box = all(min(col) <= q for col, q in zip(zip(*vectors), cap))
        trials.append((cap, feasible, box))
    assert [bool(x[1]) for x in trials] == [True, True, False]
    assert all(x[2] for x in trials)

    # Outcome o is announced with the first debit. Only the indicated follow-up
    # can serve. Compare a branch sum with separate worst-case prices.
    prices = []
    for fees in ((0, 1), (1, 0)):
        finish = (1, 0)
        totals = [fees[o] + finish[o] for o in D]
        prices.append((fees, finish, totals, max(fees) + max(finish)))
    assert prices[0][2:] == ([1, 1], 2)
    assert prices[1][2:] == ([2, 0], 2)

    # One remaining slot, first command takes zero slots, second needs one.
    durations = (0, 1)
    assert sum(durations) <= 1 and 1 - 1 < durations[1]
    return dict(vector_cap_feasible_box=trials, fee_finish_total_separate=prices,
                unlock_and_run_slots=durations)


def traces():
    # Unique good sequence: prepare, deliver. Everything else is a safe idle.
    # Gate bypasses advice at the deadline and discards late writes.
    signals = ("prepare", "deliver", "invalid", "silent", "late")
    correct = signals[:2]
    for pair in product(signals, repeat=2):
        acts = tuple(q if q == correct[t] else correct[t] for t, q in enumerate(pair))
        assert acts == correct
    lies = correct[::-1]
    assert lies != correct  # following this advice idles twice

    # A hidden static bit dictates which physical task is required.
    # Same signal in both worlds. Releasing the bit changes the result.
    winning_blind = [z for z in D if all(z == w for w in D)]
    winning_measured = [f for f in FIRST if all(f[w] == w for w in D)]
    assert not winning_blind and winning_measured == [(0, 1)]

    # A single service command always costs one and takes a slot. These are
    # mutually exclusive test instances. Columns are events on that branch.
    rows = []
    for mode in ("pure", "fee", "timeout", "premature", "queued", "outside"):
        paid = int(mode == "fee")
        clock = int(mode == "timeout")
        safe = mode != "premature"
        events = [("advice", "silent" if clock else "serve", paid, clock, safe)]
        issued = clock < 1 and safe
        if issued:
            paid += 1
            clock += 1
            events.append(("issued", "serve", paid, clock, safe))
            if mode in ("queued", "outside"):
                safe = False
                events.append((mode, "damage", paid, clock, safe))
        win = issued and safe and paid <= 1 and clock <= 1
        assert win == (mode == "pure")
        rows.append((mode, events, win))
    return dict(ignored_pair=lies, winning_acts=correct, signals=signals,
                checked_pairs=len(signals)**2, blind=winning_blind, measured=winning_measured,
                service_paths=rows)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    print(json.dumps(dict(menu_sizes=exhaustive(), boundary=boundary(), traces=traces()),
                     indent=2, sort_keys=True))
