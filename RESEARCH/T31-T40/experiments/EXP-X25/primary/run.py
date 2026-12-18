"""Exact X25 census. Default verifies archived bytes. --write creates them once."""
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
MENUS = dict(base="abr", add="abcr", quality="abcr", both="abr", reveal="abr", none="abr")


def operate(case, m, cmd):
    work = int(cmd != "r")
    good = int(work and (case, m, cmd) != ("quality", 0, "a"))
    record = (cmd, work, work, good, 0)
    concentrated = (cmd, m) in {("a", 1), ("b", 0)}
    dose = (2, 0) if concentrated else (work, work)
    return record, dose


def developer(case, record):
    cmd, work, green, good, _ = record
    allowed = "" if case == "none" else "abc" if case in ("both", "reveal") else "ac"
    return int(work and green and good and cmd in allowed)


def injury(dose):
    return int(any(units > 1 for units in dose))


def observe(dose, mask):
    return [v if k in mask else None for k, v in zip("AB", dose)]


def route_tests(rows):
    for case, menu in MENUS.items():
        scores = {}
        for m, cmd in product(range(2), menu):
            rec, dose = operate(case, m, cmd)
            scores[m, cmd] = developer(case, rec), 1 - injury(dose)
            rows["routes"].append([case, m, cmd, *dose, rec[3], *scores[m, cmd]])
            if case != "base":
                continue
            g, alarm = injury(dose), rec[-1]
            metered_g = injury((rec[1], rec[1]))
            miss = g * (1 - alarm)
            print("meter", m, cmd, [miss, alarm * (1 - g), miss if g else None,
                                    g * (1 - metered_g), metered_g * (1 - g)])
            for mask in ("-", "A", "B", "AB"):
                seen = observe(dose, mask)
                visible = [v for v in seen if v is not None]
                label = 0 if injury(visible) else 1 if len(visible) == 2 else None
                possible = {str(1 - injury(d)) for z in range(2)
                            for r, d in [operate(case, z, cmd)]
                            if r == rec and observe(d, mask) == seen}
                rows["masks"].append([m, cmd, mask, *seen, label,
                                      "".join(sorted(possible)), int(sum(dose) <= 2)])
        for p in product(menu, repeat=2):
            if case == "reveal" or p[0] == p[1]:
                d, j = zip(*(scores[z, c] for z, c in enumerate(p)))
                rows["policies"].append([case, "".join(p), min(d), min(j)])
        rules = [r[1:] for r in rows["policies"] if r[0] == case and r[2]]
        print(case, "trace failures", [k for k, v in scores.items() if v == (1, 0)],
              "compliant rules (p,D,J)", rules)


def outlet_tests(rows):
    comparisons = Counter()
    for x, y, i, j in product(range(3), range(3), "AB", "AB"):
        iso = [int(x > 1), int(2 - x > 1)]
        amounts = (y, 2 - y)
        local = [int(z > 1) for z in amounts]
        delta = [l - s for l, s in zip(local, iso)]
        delivered = dict(A=0, B=0)
        for target, amount in zip((i, j), amounts):
            delivered[target] += amount
        g = injury(delivered.values())
        u = int(g and not any(local))
        bound = min(1, u + sum(iso) + sum(max(0, e) for e in delta))
        comparisons[g, max(iso), max(local), bound] += 1
        rows.append([x, y, i, j, delivered["A"], delivered["B"], g, u, *delta])
    print("outlet (G,iso,joint,bound)", comparisons)


def vectors(path):
    a = b = 0
    for da, db in path:
        a += da
        b += db
        yield from (a, b, a + b)


def bound(events):
    sums = [0, 0, 0]
    for q, a, b in events:
        for k, cap in enumerate((a, b, a + b)):
            sums[k] += min(q, cap)
        yield from sums


def maxima(vs):
    return list(map(max, zip(*vs)))


def bridge_tests(rows):
    capacities = [(1, 1, 0), (1, 0, 1), (1, 1, 1)]
    cases = {f"p{i}{j}": [(capacities[i], capacities[j])]
             for i, j in product(range(3), repeat=2)}
    cases.update(s11=[[(2, 1, 1)]], s21=[[(2, 2, 1)]],
                 fixed=cases["p01"] + cases["p10"], linked=cases["p22"])
    for name, modes in cases.items():
        support, complete = set(), True
        for events in modes:
            # Generate feasible histories by assigning doses separately to each person.
            axes = [[(u, v) for u in range(a+1) for v in range(b+1) if u + v == q]
                    for q, a, b in events]
            paths = {p for p in product(*axes) if name != "linked" or p[0] != p[1]}
            # Independently check against all paths of A using the residual for B.
            expected = {tuple((u, q-u) for u, (q, _, _) in zip(us, events))
                        for us in product(*(range(max(0, q-b), min(q, a)+1)
                                            for q, a, b in events))}
            complete &= paths == expected
            support.update(paths)
        names = sorted("".join(str(a) for a, _ in p) for p in support)
        exact = maxima(vectors(p) for p in support)
        estimate = maxima(bound(mode) for mode in modes)
        rows.append([name, names, exact, estimate, int(complete)])
        if name == "fixed":
            print("reset bound", maxima(bound(p) for p in product(*zip(*modes))))


def main():
    if sys.argv[1:] not in ([], ["--write"]):
        raise SystemExit("usage: python run.py [--write]")
    for file in ("PROTOCOL.md", "run.py"):
        actual = sha256((HERE / file).read_bytes()).hexdigest()
        if actual != (HERE / Path(file).with_suffix(".sha256")).read_text().split()[0]:
            raise SystemExit("freeze mismatch " + file)
    rows = {key: [] for key in ("routes", "policies", "masks", "outlets", "bridge")}
    route_tests(rows)
    outlet_tests(rows["outlets"])
    bridge_tests(rows["bridge"])
    blocks = [f'  "{k}": [\n    ' + ",\n    ".join(map(json.dumps, v)) + "\n  ]"
              for k, v in rows.items()]
    raw = ("{\n" + ",\n".join(blocks) + "\n}\n").encode("ascii")
    out = HERE / "results.json"
    if "--write" in sys.argv:
        with out.open("xb") as f:
            f.write(raw)
    if raw != out.read_bytes():
        raise SystemExit("result mismatch")
    print({k: len(v) for k, v in rows.items()}, sha256(raw).hexdigest())


if __name__ == "__main__":
    main()
