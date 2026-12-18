"""EXP-X23. Recompute and byte-check the frozen results. Python >= 3.9."""
from fractions import Fraction as F
from functools import cache
from itertools import product
import json
from pathlib import Path
import sys

BITS = (0, 1)
H = range(9)
NS = (1, 2, 3)


def explore(root, moves):
    """Each action maps to a nonempty list of (child, acceptance, served mask)."""
    graph, stack = {}, [root]
    while stack:
        q = stack.pop()
        if q is not None and q not in graph:
            graph[q] = moves(q)
            assert graph[q] and all(graph[q])
            stack.extend(t for action in graph[q] for t, _, _ in action)
    return graph


def safety(root, graph):
    good = set(graph)  # the unsafe sink None is excluded
    while True:
        keep = {q for q in good if any(all(t in good for t, _, _ in a)
                                       for a in graph[q])}
        if keep == good:
            return root in good
        good = keep


def buchi(root, graph):
    outer = set(graph)
    sizes = [len(outer)]
    while True:
        rank = {}
        while True:
            layer = {q: (len(rank) + 1, i) for q in outer - rank.keys()
                     for i, a in enumerate(graph[q])
                     if all(t in (outer if hit else rank) for t, hit, _ in a)}
            if not layer:
                break
            rank.update(layer)
        sizes.append(len(rank))
        if rank.keys() == outer:
            for q, (r, i) in rank.items():
                assert all(t in rank and (hit or rank[t][0] < r)
                           for t, hit, _ in graph[q][i])
            return root in rank, dict(sizes=sizes, rank={str(k): v for k, v in rank.items()})
        outer = set(rank)


def service(key):
    switch = len(key) == 2
    root = (0, 3, 3) if switch else (0, 1, 1)  # mode, live mask, pending mask

    def moves(q):
        m, live, pending = q
        if not switch:
            grants = [((0, 1, 1), True, 1)]
            if key == "free" or (key == "bounded" and not m):
                grants.append(((int(key == "bounded"), 1, 1), False, 0))
            return [[(q, False, 0)], grants]
        out = []
        for a in BITS:
            mode = (m | a) if key[0] == 'I' else a
            seen = (live,) if key[1] == 'B' else (live & 1, live & 2)
            action = []
            for mask in filter(bool, seen):
                served = mask & (1 << mode)
                left = pending & mask & ~served
                action.append(((mode, mask, left or mask), not left, served))
            out.append(action)
        return out

    graph = explore(root, moves)

    @cache
    def value(q, h, count):
        if not h:
            return min(count[i] for i in BITS if q[1] >> i & 1), 0
        options = []
        for action in graph[q]:
            paths = []
            for t, hit, served in action:
                totals = tuple(n + (served >> i & 1) for i, n in enumerate(count))
                quota, rounds = value(t, h - 1, totals)
                paths.append((quota, rounds + hit))
            options.append(tuple(map(min, zip(*paths))))
        return tuple(map(max, zip(*options)))  # optimize objectives separately

    def gap_ok(d):
        def augmented(state):
            q, ages = state
            def follow(t, hit, served):
                age = tuple(n + 1 if ((t[1] & ~served) >> i & 1) else 0
                            for i, n in enumerate(ages))
                return ((t, age) if max(age) < d else None, hit, served)
            return [[follow(*e) for e in a] for a in graph[q]]
        start = (root, (0, 0))
        return safety(start, explore(start, augmented))

    quota, rounds = map(list, zip(*(value(root, h, (0, 0)) for h in H)))
    win, cert = buchi(root, graph)
    checks = [gap_ok(d) for d in NS]
    cert["gap_checks"] = checks
    gap = next((d for d, ok in zip(NS, checks) if ok), None)
    data = dict(quota=quota, buchi=win, gap=gap)
    if switch:
        data["rounds"] = rounds
    return data, cert


def direct_switch(key, h):
    """Enumerate effective policies via pairs of realized action words."""
    def physical(word):
        if key[0] == 'I' and 1 in word:
            j = word.index(1)
            return word[:j] + (1,) * (h - j)
        return word

    def score():
        if key[1] == 'V':
            for a in BITS:
                # First receipt reveals type. The continuations are unconstrained.
                words = [physical((a,) + w) for w in product(BITS, repeat=h-1)]
                for u, v in product(words, repeat=2):
                    k = min(u.count(0), v.count(1))
                    yield k, k
        else:
            for w in product(BITS, repeat=h):
                mode = physical(w)
                rounds, seen = 0, set()
                for m in mode:
                    seen.add(m)
                    if len(seen) == 2:
                        rounds += 1
                        seen.clear()
                yield min(mode.count(i) for i in BITS), rounds

    return tuple(map(max, zip(*score()))) if h else (0, 0)


def queue(b, p, d):
    root = (0, ())
    def moves(state):
        phase, old = state
        jobs = old if phase else old + (d,) * b
        def advance(rest):
            if 1 in rest:
                return None
            return ((phase + 1) % p, tuple(x - 1 for x in rest))
        return [[(advance(jobs[i:]), False, 0)] for i in range(1 + bool(jobs))]

    graph = explore(root, moves)
    @cache
    def ok(q, h):
        return q is not None and (not h or any(ok(a[0][0], h-1) for a in graph[q]))

    survived = [ok(root, h) for h in range(17)]
    first = next((i for i, x in enumerate(survived) if not x), None)
    forever = safety(root, graph)
    # Compare every horizon against the earliest feasible finish of each batch.
    for h, won in enumerate(survived):
        assert won == all(b + j * max(b, p) <= d + j * p
                          for j in range(h) if d + j * p <= h), (b, p, d, h)
    assert forever == (b <= min(p, d))
    return [first, forever], len(graph)

def hazards():
    c = 1024
    laws = {
        "certain": (lambda j: F(j == 0), lambda n: F(n == 0), 0),
        "rare": (lambda j: F(int(j == 0), c), lambda n: 1-F(int(n > 0), c), F(c-1, c)),
        "geometric": (lambda j: F(1, 2), lambda n: F(1, 2**n), 0),
        "harmonic": (lambda j: F(1, c+j), lambda n: F(c-1, c+n-1), 0),
        "square": (lambda j: F(1, (c+j)**2),
                   lambda n: F((c-1)*(c+n), c*(c+n-1)), F(c-1, c)),
    }
    result = {}
    for key, (risk, closed, limit) in laws.items():
        tail = [F(1)]
        for t in range(1, 65):
            tail.append(tail[-1] * (1 - (risk(t-17) if t >= 17 else 0)))
            assert tail[-1] == closed(max(0, t-16)), (key, t)
        assert tail[16] == 1 > tail[17]
        result[key] = [str(tail[t]) for t in (0, 16, 17, 18, 32, 64)] + [str(limit)]
    return result


def main():
    raw = dict(switch={}, scheduler={}, queue={}, hazard=hazards())
    evidence = {"queue_states": {}}
    for key, gap in zip(("IB", "IV", "RB", "RV", "always", "bounded", "free"),
                        (None, 2, 2, 2, 1, 2, None)):
        row, cert = service(key)
        evidence[key] = cert
        if len(key) == 2:
            for h in H:
                assert direct_switch(key, h) == (row["quota"][h], row["rounds"][h])
            raw["switch"][key] = row
        else:
            def allowed(w):
                if key == "free":
                    return True
                if key == "always":
                    return all(w)
                return all(u or v for u, v in zip(w, w[1:]))
            words = [w for w in product(BITS, repeat=8) if allowed(w)]
            worst = min(words, key=sum)
            cert["worst_submit"] = worst
            assert row["quota"] == [min(sum(w[:h]) for w in words) for h in H]
            raw["scheduler"][key] = row
        assert row["buchi"] == (gap is not None) and row["gap"] == gap
        assert cert["gap_checks"] == [gap is not None and d >= gap for d in NS]
    for b, p, d in product(NS, repeat=3):
        key = f"{b}{p}{d}"
        raw["queue"][key], evidence["queue_states"][key] = queue(b, p, d)

    for name, data in (("raw", raw), ("certificates", evidence)):
        path = Path(__file__).with_name(name + ".json")
        encoded = (json.dumps(data, sort_keys=True, indent=2) + "\n").encode()
        if sys.argv[1:] == ["--record"]:
            with path.open("xb") as f:
                f.write(encoded)
        assert path.read_bytes() == encoded, f"replay mismatch in {name}"
    print("X23 OK: 4 switch, 3 scheduler, 27 queue, 5 hazard")


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--record"]):
        raise SystemExit("Run python -B run.py without optimization")
    main()
