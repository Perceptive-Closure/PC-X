"""X22 G0/v0 independent closed form and concrete enumeration. Stdout is CSV."""
import csv
from itertools import product
import sys

HEADER = "mode start n H b grant fresh edge literal transfer faulty rule direct exists silent tapes ok wrong blocked spent".split()
GRID = ("stable stale rollback".split(), range(2), range(4), range(3, 7), range(3, 7), range(2))


def forecast(mode, start, n, H, b, grant):
    last = start ^ (n % 2)
    draws = (n + 1 - start) // 2 if mode == "rollback" else 0
    tapes = 2 * 3**(n+1) * 2**draws
    flip = mode == "stale" and last != start
    clash = draws > 0 and last == 0
    reset = grant and n >= 2 and last == 0
    direct_units = n + 2
    need = direct_units + int(clash)
    feasible = (not clash or bool(reset)) and min(H, b) >= need
    faulty = feasible or (reset and b >= n+1 and H >= need)
    rule = ("reset" if clash else "flip" if flip else "same") if feasible else "lose"
    blocked = tapes if min(H, b) < direct_units else 0
    wrong = (tapes - blocked) // 2 if clash else (tapes - blocked) * flip
    good = tapes - blocked - wrong
    direct = int(good == tapes)
    edge = int(n == 0 or mode != "stale")
    return (1, edge, direct, int(feasible), int(faulty), rule, direct, int(feasible),
            int(feasible), tapes, good, wrong, blocked, tapes * min(direct_units, H, b))


def histories(mode, start, n):
    # branch at every update, preserving equal endpoints reached by distinct runs
    paths = [(start if mode == "stale" else 0,)]
    for j in range(n):
        redraw = mode == "rollback" and (start+j) % 2 == 0
        paths = [p + (m,) for p in paths for m in (range(2) if redraw else [p[-1]])]
    return paths


def destination(mode, v, tag, r):
    if mode == "stale":
        return r if v == tag else 1-r
    if mode == "rollback" and not v and tag:
        return 1-r
    return r


def attempt(key, path, x, r, reset=False, faulty=False):
    mode, start, n, H, b, grant = key
    v, m, slots, units = start, path[0], 0, 0
    for i, op in enumerate("I" + n*"S" + ("R" if reset else "") + "D"):
        if slots == H or units == b:
            return "blocked", units
        slots += 1
        units += 1
        if op == "S":
            v, m = 1-v, path[i]
            if faulty and i == n and grant and i >= 2 and v == 0:
                units = 0
        if op == "R":
            assert grant and n >= 2 and v == 0
            m = 0
    return ("ok" if destination(mode, v, m, r) == x else "wrong"), units


def enumerate_case(key):
    mode, start, n, H, b, grant = key
    paths = histories(mode, start, n)
    choices = ["same", "flip"]
    if grant and n >= 2 and (start+n) % 2 == 0:
        choices += ["reset", "reset-flip"]
    counts = dict(ok=0, wrong=0, blocked=0, spent=0)
    verdicts, silent = set(), []
    for x, word in product(range(2), product("-01", repeat=n+1)):
        for p in paths:
            result, units = attempt(key, p, x, x)
            counts[result] += 1
            counts["spent"] += units
        winners = [c for c in choices if all(
            attempt(key, p, x, x ^ c.endswith("flip"), c.startswith("reset"))[0] == "ok"
            for p in paths)]
        verdicts.add(winners[0] if winners else "lose")
        if set(word) == {"-"}:
            silent.append(bool(winners))
    rule, = verdicts  # stronger than separate actions allowed per public cell
    faulty = any(all(attempt(key, p, x, x ^ c.endswith("flip"), c.startswith("reset"), True)[0] == "ok"
                     for p, x in product(paths, range(2))) for c in choices)
    def screen(length):
        return all(attempt((mode, v, length, H, b, grant), p, x, x)[0] == "ok"
                   for j in range(n+1-length) for v in [(start+j) % 2]
                   for p, x in product(histories(mode, v, length), range(2)))
    literal = int(not (counts["wrong"] + counts["blocked"]))
    return (int(screen(0)), int(screen(1)), literal, int(rule != "lose"), int(faulty), rule,
            literal, int(rule != "lose"), int(all(silent)), sum(list(counts.values())[:3]), *counts.values())


def generate():
    yield HEADER
    for key in product(*GRID):
        row = forecast(*key)
        check = enumerate_case(key)
        if row != check:
            raise ValueError((key, row, check))
        yield [*key, *row]


if __name__ == "__main__":
    csv.writer(sys.stdout, lineterminator="\n").writerows(generate())
