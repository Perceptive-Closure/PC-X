"""X23 independent check. Python standard library only, no primary imports."""

import argparse
import hashlib
import json
from fractions import Fraction
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
BITS = (0, 1)


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def digits(word):
    return "".join(map(str, word))


def physical(key, initial, command):
    return initial | command if key[0] == "I" else command


def score(key, words):
    """Two realized public control streams, one indexed by each actual type."""
    traces = []
    for word in words:
        mode = 0
        trace = []
        for a in word:
            mode = physical(key, mode, a)
            trace.append(mode)
        traces.append(trace)
    quota = min(traces[i].count(i) for i in BITS)
    if key[1] == "V":
        # The action and its observed result identify the type in one step.
        return quota, quota
    rounds = 0
    seen = set()
    for m in traces[0]:
        seen.add(m)
        if len(seen) == 2:
            rounds += 1
            seen.clear()
    return quota, rounds


def policies(key, h):
    if not h or key[1] == "B":
        for w in product(BITS, repeat=h):
            yield w, w
    else:
        # First action common, all suffix pairs independently selectable.
        tails = tuple(product(BITS, repeat=h - 1))
        for a, x, y in product(BITS, tails, tails):
            yield (a,) + x, (a,) + y


def cycle(start, edges, accept):
    """Find a simple reachable lasso, recording labels on the edges."""
    def visit(s, path, word):
        if s in path:
            k = path.index(s)
            if accept(word[k:]):
                return digits(word[:k]), digits(word[k:])
            return None
        for label, t in edges(s):
            answer = visit(t, path + (s,), word + (label,))
            if answer is not None:
                return answer
        return None
    return visit(start, (), ())


def switch_infinite(key, width=None):
    """Search mode cycles or cycles in the length-(width-1) suffix graph."""
    for first in BITS:
        runs = {}
        targets = [(0, 1)] if key[1] == "B" else [(0,), (1,)]
        for target in targets:
            def steps(state):
                m, recent = state
                for a in BITS:
                    new = physical(key, m, a)
                    window = recent + (new,)
                    if width and len(window) == width and not set(target) <= set(window):
                        continue
                    suffix = window[-(width-1):] if width and width > 1 else ()
                    # a=new always realizes this edge, even from saturated I.
                    yield new, (new, suffix)

            root = next((t for a, t in steps((0, ())) if a == first), None)
            if root is None:
                break
            loop = cycle(root, steps, lambda w: width or set(target) <= set(w))
            if loop is None:
                break
            runs[digits(target)] = [str(first) + loop[0], loop[1]]
        else:
            return runs
    return None


def switch(key):
    values = {"quota": [], "rounds": []}
    evidence = {"finite": []}
    for h in range(9):
        best = [-1, -1]
        witnesses = [None, None]
        for count, pair in enumerate(policies(key, h), 1):
            for j, optimum in enumerate(score(key, pair)):
                if optimum > best[j]:
                    best[j] = optimum
                    witnesses[j] = list(map(digits, pair))
        values["quota"].append(best[0])
        values["rounds"].append(best[1])
        evidence["finite"].append({"pairs": count, "argmax": witnesses})
        predicted = [h // 2, min(1, h // 2) if key == "IB" else h // 2]
        if key[1] == "V":
            predicted = [max(0, h-1)] * 2
        require(best == predicted, (key, h, best, predicted))
    evidence["recurrence"] = switch_infinite(key)
    evidence["windows"] = [switch_infinite(key, d) for d in range(1, 4)]
    values["buchi"] = evidence["recurrence"] is not None
    values["gap"] = next((d for d, w in enumerate(evidence["windows"], 1) if w), None)
    require((values["buchi"], values["gap"]) ==
            ((False, None) if key == "IB" else (True, 2)), (key, values))
    return values, evidence


def scheduler(key):
    def grants(prev):
        for x in BITS:
            if x or key == "free" or (key == "bounded" and prev):
                yield x, x

    def allowed(w):
        return all((x, x) in grants(previous) for previous, x in zip((1,) + w, w))

    quotas = []
    paths = []
    for h in range(9):
        # Any adaptive policy consumes a prefix of the same submission tape.
        tapes = [w for w in product(BITS, repeat=h) if allowed(w)]
        worst = min(tapes, key=sum)
        quotas.append(sum(worst))
        paths.append({"tapes": len(tapes), "worst": digits(worst)})
        for use in range(h + 1):
            require(sum(worst[:use]) <= quotas[-1], (key, worst, use))
        require(quotas[-1] == {"free": 0, "always": h, "bounded": h//2}[key],
                (key, h, worst))
    stall = cycle(1, grants, lambda w: not any(w))
    gap = next((d for d in range(1, 4) if not allowed((0,)*d)), None)
    require((stall is None, gap) == {"free": (False, None), "always": (True, 1),
                                   "bounded": (True, 2)}[key], (key, stall, gap))
    return (dict(quota=quotas, buchi=stall is None, gap=gap),
            dict(finite=paths, denial_lasso=stall))


def queue(b, p, d):
    # Unmerged legal prefixes. FIFO means departures clear the oldest due jobs.
    paths = [("", 0)]
    counts = [1]
    failure = None
    for h in range(1, 17):
        total = (1 + (h - 1)//p) * b
        due = (1 + (h - d)//p) * b if h >= d else 0
        children = []
        for actions, done in paths:
            for serve in range(int(done < total) + 1):
                if done + serve >= due:
                    children.append((actions + str(serve), done + serve))
        if not children and paths:
            actions, done = max(paths, key=lambda row: row[1])
            failure = {"attempt": actions + "1", "completed": done+1, "due": due}
            require(done + 1 < due, (b, p, d, h, failure))
        paths = children
        counts.append(len(paths))
    first = next((h for h, count in enumerate(counts) if not count), None)
    drift = max(b - p, 0)
    batch = 0 if b > d else (1 + (d - b)//drift if drift else None)
    first_due = None if batch is None else batch*p + d
    require(first == (first_due if first_due and first_due <= 16 else None),
            (b, p, d, first, batch))
    return ([first, batch is None],
            dict(surviving=counts, batch=batch, failure=failure,
                 survivor=paths[0][0] if paths else None))


def hazard(key):
    # n is the first-event trial, numbered from 1 at slot 17.
    k = 1023
    residual = {"certain": 0, "rare": Fraction(k, k+1), "geometric": 0,
                "harmonic": 0, "square": Fraction(k, k+1)}[key]
    survival = Fraction(1)
    samples = ["1", "1"]
    masses = []
    for n in range(1, 49):
        harmonic = Fraction(k, (k+n-1)*(k+n))
        masses.append({"certain": Fraction(n == 1), "rare": Fraction(n == 1, k+1),
                       "geometric": Fraction(1, 2**n), "harmonic": harmonic,
                       "square": harmonic/(k+1)}[key])
        rate = {"certain": Fraction(n == 1), "rare": Fraction(n == 1, k+1),
                "geometric": Fraction(1, 2), "harmonic": Fraction(1, k+n),
                "square": Fraction(1, (k+n)**2)}[key]
        require(survival * rate == masses[-1], (key, n, masses[-1]))
        survival -= masses[-1]
        closed = {"certain": 0, "rare": Fraction(k, k+1),
                  "geometric": Fraction(1, 2**n), "harmonic": Fraction(k, k+n),
                  "square": Fraction(k*(k+n+1), (k+1)*(k+n))}[key]
        require(survival == closed, (key, n, survival, closed))
        if n in (1, 2, 16, 48):
            samples.append(str(survival))
    samples.append(str(residual))
    return samples, {"first_event_masses": list(map(str, masses)),
                     "eventual": str(1 - residual)}


def compute():
    raw, ledger = {}, {}
    for group, keys, solve in (
        ("switch", ("IB", "IV", "RB", "RV"), switch),
        ("scheduler", ("always", "bounded", "free"), scheduler),
        ("queue", product(range(1, 4), repeat=3), lambda t: queue(*t)),
        ("hazard", ("certain", "rare", "geometric", "harmonic", "square"), hazard)
    ):
        raw[group], ledger[group] = {}, {}
        for key in keys:
            label = key if isinstance(key, str) else digits(key)
            raw[group][label], ledger[group][label] = solve(key)
    require(score("IB", ((0,)*4 + (1,)*4,)*2) == (4, 1), "IB block attack")
    require(score("IV", ((1, 0), (1, 1))) == (0, 0), "IV early switch attack")
    return {"predicted.json": raw, "witnesses.json": ledger}


def encoding(data):
    return (json.dumps(data, indent=2, sort_keys=True) + "\n").encode("ascii")


def differences(x, y, path="$"):
    if type(x) is not type(y):
        return [(path, x, y)]
    if isinstance(x, dict):
        return [(path + "." + k, x.get(k), y.get(k)) for k in sorted(x.keys() ^ y.keys())] + [
            diff for k in sorted(x.keys() & y.keys())
            for diff in differences(x[k], y[k], path + "." + k)]
    if isinstance(x, list):
        if len(x) != len(y):
            return [(path, x, y)]
        return [diff for i, v in enumerate(x) for diff in differences(v, y[i], f"{path}[{i}]")]
    return [] if x == y else [(path, x, y)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--freeze", action="store_true", help="one-time exclusive creation")
    mode.add_argument("--self", action="store_true", help="skip comparison")
    parser.add_argument("--against", type=Path, default=HERE.parent / "primary" / "raw.json")
    args = parser.parse_args()
    files = compute()
    for name, data in files.items():
        path = HERE / name
        if args.freeze:
            with path.open("xb") as f:
                f.write(encoding(data))
        require(path.read_bytes() == encoding(data), name)
        print(name, hashlib.sha256(encoding(data)).hexdigest())
    if args.freeze or args.self:
        return
    content = args.against.read_bytes()
    print("compared", args.against.name, hashlib.sha256(content).hexdigest())
    diffs = differences(files["predicted.json"], json.loads(content))
    print(json.dumps({"differences": diffs}))
    if diffs:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
