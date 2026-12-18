"""X19. From the primary directory run python run.py."""
from copy import deepcopy
from itertools import product
import json
from pathlib import Path

CASES = "F0 F1 F2 F01 F02 F12 F012 P0 P1 P2".split()
MODES = ("sealed", "lamp", "jam")


def solve(case, mode):
    forbid = case[0] == "F"
    worlds = list(case[1:]) if forbid else ["00", "01", "10", "11"]
    commands = "012-" if forbid else "01-"
    cap = 0 if forbid else int(case[1])
    schedules = ["-", "x", "y", "xy", "yx"][:1 + 2 * cap]
    events = [0] if mode == "sealed" else [0, 1]
    paths = list(product(worlds, events))

    # Predecessor. Work backwards at a receipt, excluding each command
    # witnessed to fail by at least one compatible world and slot-3 event.
    winners, loss = set(), {}
    for q in schedules:
        bad = {}
        for w, e in paths:
            r = "".join(w["xy".index(k)] for k in q if k != "-")
            leaf = bad.setdefault(r, {})
            allowed = set("012") - {w} if forbid else {str(int(w[0]) ^ int(w[1]))}
            if mode == "jam" and e:
                allowed.clear()
            for a in commands:
                if a not in allowed:
                    leaf.setdefault(a, [w, e])
        options = []
        for r in sorted(bad):
            if len(bad[r]) == len(commands):
                loss[q] = [r, bad[r]]
                break
            options.append(set(commands) - bad[r].keys())
        else:
            winners.update((q, "".join(s)) for s in product(*options))

    # Forward replay. Both reads and scoring are independent of bad/allowed.
    def read(q, w):
        receipt = ""
        for slot in q.ljust(2, "-"):
            if slot == "x":
                receipt += w[0]
            if slot == "y":
                receipt += w[1]
        return receipt

    def execute(a, w, e):
        if a not in tuple(commands):
            return "illegal"
        lamp = e
        if a == "-":
            return "refused"
        if lamp == 1 and mode == "jam":
            return "cancelled"
        if forbid:
            return "unsafe" if a == w else "filled"
        return "filled" if (w[0] == w[1]) == (a == "0") else "unsafe"

    receipts = {q: sorted({read(q, w) for w in worlds}) for q in schedules}

    def replay(q, s):
        if q not in receipts or len(s) != len(receipts[q]):
            return ["illegal"]
        table = dict(zip(receipts[q], s))
        return [execute(table[read(q, w)], w, e) for w, e in paths]

    def valid_loss(tree):
        if tree.keys() != receipts.keys():
            return False
        for q, (r, leaf) in tree.items():
            if r not in receipts[q] or leaf.keys() != set(commands):
                return False
            for a, (w, e) in leaf.items():
                if w not in worlds or type(e) is not int or e not in events:
                    return False
                if read(q, w) != r or execute(a, w, e) == "filled":
                    return False
        return True

    oracle = set()
    policies = branches = unsafe = filled = 0
    for q, obs in receipts.items():
        for letters in product(commands, repeat=len(obs)):
            s = "".join(letters)
            outcomes = replay(q, s)
            policies += 1
            branches += len(outcomes)
            unsafe += outcomes.count("unsafe")
            filled += outcomes.count("filled")
            if outcomes.count("filled") == len(paths):
                oracle.add((q, s))
    if winners:
        loss = {}
        accepted = sum(set(replay(q, s)) == {"filled"} for q, s in winners)
        rejected = sum(set(replay(q, "-" * len(s))) != {"filled"} for q, s in winners)
    else:
        accepted = int(valid_loss(loss))
        incomplete = loss.copy()
        del incomplete["-"]
        corrupt = deepcopy(loss)
        corrupt["-"][1]["0"][0] = "?"
        rejected = sum(not valid_loss(t) for t in (incomplete, corrupt))
    return dict(winners=sorted(winners), loss=loss, policies=policies, branches=branches,
                unsafe=unsafe, filled=filled, diff=sorted(winners ^ oracle),
                accepted=accepted, rejected=rejected)


if __name__ == "__main__":
    rows, failures = {}, []
    for case, mode in product(CASES, MODES):
        key = case + "/" + mode
        rows[key] = row = solve(case, mode)
        n = len(row["winners"])
        forecast = mode != "jam" and case not in {"F012", "P0", "P1"}
        if (bool(n) != forecast or row["diff"] or row["accepted"] != (n or 1)
                or row["rejected"] != (n or 2)):
            failures.append(key)
    data = json.dumps(rows, sort_keys=True, indent=2) + "\n"
    Path(__file__).with_name("raw.json").write_bytes(data.encode("utf-8"))
    print(len(rows), "cases. Failed checks", failures)
    raise SystemExit(int(bool(failures)))

