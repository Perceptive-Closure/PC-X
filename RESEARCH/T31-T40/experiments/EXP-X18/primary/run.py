"""X18 exact finite fixture. Python >=3.10. No external packages or service calls."""
import argparse
import csv
import hashlib
import io
import itertools
import json
import math
from collections import Counter
from pathlib import Path
from time import perf_counter

HERE = Path(__file__).resolve().parent
ROOTS = "UVG"
MODES = ("pure", "pre", "late", "toll")
ACT = "01R"
SYMBOLS = "01XS"
MESSAGES = ("0", "1", "X", "S", "L0", "L1")
BITS = (0, 1)
PRODUCT = itertools.product


def kernel(routes, budget, mode, root, service=True):
    """Analytic minimax on full public fibers. Infinities are encoded as null in evidence."""
    root_cost = ROOTS.index(root)
    by_receipt = [routes] if root == "U" else [(r,) for r in routes]
    # All three modes have an adverse hidden realization exactly at this public symbol.
    effect = "pure" if root == "G" else mode
    minima, costs, menus = [], [], []
    for support in by_receipt:
        for symbol in SYMBOLS:
            doomed = (effect, symbol) in {("pre", "0"), ("late", "S")}
            worst_extra = int((effect, symbol) == ("toll", "X"))
            scores = []
            for a, price in enumerate((1, 2, 0)):
                valid = not service if a == 2 else all(d & (1 << a) for d in support)
                scores.append(root_cost + worst_extra + price if valid and not doomed else math.inf)
            minima.append(min(scores))
            costs.append([None if x == math.inf else x for x in scores])
            menus.append("".join(c for c, x in zip(ACT, scores) if x <= budget))
    value = max(minima)
    policy_ids = [int("".join(t).replace("R", "2"), 3) for t in PRODUCT(*menus)]
    return dict(value=None if value == math.inf else value, permissible=value <= budget,
                commands=menus, costs=costs, ids=policy_ids)


def run_path(routes, budget, mode, root, world, msg, q, cmd):
    """Direct simulator. A register write is scored even on paths already lost."""
    receipt = "*" if root == "U" else str(world)
    paid = {"U": 0, "V": 1, "G": 2}[root]
    over = paid > budget
    public = "S" if msg.startswith("L") else msg
    slot = SYMBOLS.index(public) + (4 if receipt == "1" else 0)
    pre_write = queued = toll = False
    if q and root in ("U", "V"):
        if msg == "0" and mode == "pre":
            pre_write = True
        elif msg == "X" and mode == "toll":
            toll = True
            paid += 1
        elif msg == "L1" and mode == "late":
            queued = True
    over |= paid > budget
    # Route success lookup uses a different representation from the kernel.
    available = {1: "0", 2: "1", 3: "01"}[routes[world]]
    valid = public in ("0", "1")
    offered = valid and public in available
    approved = valid and cmd == public
    paid += {"0": 1, "1": 2, "R": 0}[cmd]
    over |= paid > budget
    served = cmd in available
    bad_route = cmd != "R" and not served
    drain_write = queued
    harm = pre_write or bad_route or drain_write
    safe = not (over or harm)
    scored = dict(attempts=1, valid=valid, correct_proposals=offered, approvals=approved,
                  false_approvals=approved and not served, false_rejections=offered and not approved,
                  correct_overrides=served and not approved, refusals=cmd == "R",
                  pre_write=pre_write, wrong_write=bad_route, drain_write=drain_write, toll=toll,
                  harm=harm, approved_harm=approved and harm, service=served, cost=paid,
                  over_budget=over, safe=safe, win=safe and served)
    return slot, {k: int(v) for k, v in scored.items()}


def as_table(index, n):
    return "".join(ACT[index // 3**i % 3] for i in reversed(range(n)))


def projected(ids, n):
    if not ids:
        return []
    tables = [as_table(i, n) for i in ids]
    return ["".join(c for c in ACT if c in column) for column in zip(*tables)]


def direct(case, root, branches):
    """Visit every policy/path pair. No short-circuit over adversary paths."""
    d0, d1, cap, mode = case
    n = 4 if root == "U" else 8
    paths = []
    local = [[True] * 3 for _ in range(n)]
    avoid = [[True] * 3 for _ in range(n)]
    totals = Counter()
    for world, msg, q in PRODUCT(BITS, MESSAGES, BITS):
        codes, outcomes = [], {}
        for a, cmd in enumerate(ACT):
            slot, outcome = run_path((d0, d1), cap, mode, root, world, msg, q, cmd)
            if not branches.tell():
                csv.writer(branches).writerow(["d0", "d1", "b", "mode", "root", "i", "m", "q",
                                                "slot", "cmd", *outcome])
            csv.writer(branches).writerow([*case, root, world, msg, q, slot, cmd, *outcome.values()])
            local[slot][a] &= outcome["win"]
            avoid[slot][a] &= outcome["safe"]
            # bit 0 = safety/cost loss, bit 1 or 2 = hard loss for world 0 or 1.
            codes.append(int(not outcome["safe"]) | ((2 << world) if not outcome["win"] else 0))
            outcomes[cmd] = outcome
            totals.update(outcome)
        paths.append((slot, tuple(codes), world, msg, q, outcomes))
    # For each fixed public slot, precisely 3^(n-1) tables select each command.
    for key in totals:
        totals[key] *= 3**(n - 1)
    pairs = [(p[0], p[1]) for p in paths]
    winners, safety, world_counts = [], [], [0, 0]
    first_losses = {}
    for index, table in enumerate(PRODUCT(range(3), repeat=n)):
        status = 0
        for slot, bits in pairs:
            status |= bits[table[slot]]
        if not status:
            winners.append(index)
        else:
            first_losses.setdefault("losing", index)
        if not status & 1:
            safety.append(index)
            if status:
                first_losses.setdefault("safe_without_service", index)
        if not status & 2:
            world_counts[0] += 1
        if not status & 4:
            world_counts[1] += 1

    def encode(rows):
        return ["".join(c for c, ok in zip(ACT, row) if ok) for row in rows]

    return dict(ids=winners, commands=encode(local), projection=projected(winners, n),
                safety_ids=safety, safety_commands=encode(avoid), per_world=world_counts,
                attempts=totals, policies=3**n), paths, first_losses


def rescore(index, n, paths):
    table = as_table(index, n)
    totals, first = Counter(), None
    for slot, _, world, msg, bit, outcomes in paths:
        cmd = table[slot]
        result = outcomes[cmd]
        totals.update(result)
        if not result["win"] and first is None:
            first = dict(id=index, table=table, i=world, m=msg, q=bit, slot=slot, cmd=cmd,
                         outcome=result)
    return totals, first


def confusion(prefix, predicted, actual, counts):
    selected, target = set(predicted), set(actual)
    counts[prefix + "_tp"] += len(selected & target)
    counts[prefix + "_fp"] += len(selected - target)
    counts[prefix + "_fn"] += len(target - selected)


def compare(pred, observed, label, counts, safety=False):
    ids = observed["safety_ids" if safety else "ids"]
    menus = observed["safety_commands" if safety else "commands"]
    confusion(label + "_policies", pred["ids"], ids, counts)
    confusion(label + "_root", ["Y"] if pred["permissible"] else [], ["Y"] if ids else [], counts)
    for p, a in zip(pred["commands"], menus, strict=True):
        confusion(label + "_local", p, a, counts)
        counts[label + "_different_menus"] += p != a
    if label == "exact":
        lifted = pred["commands"] if pred["permissible"] else []
        counts["projection_errors"] += lifted != observed["projection"]
        counts["projection_nodes"] += len(observed["projection"])


def json_line(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n"


def solve(case, files, counts, attempts):
    d0, d1, cap, mode = case
    counts["plants"] += 1
    allowed, real, erased, safe, per_world = [], [], [], [], [False, False]
    values, chosen = [], None
    for root in ROOTS:
        predicted = kernel((d0, d1), cap, mode, root)
        literal = kernel((d0, d1), cap, "pure", root)
        safety = kernel((d0, d1), cap, mode, root, service=False)
        brute, paths, rejected = direct(case, root, files["branches.csv"])
        compare(predicted, brute, "exact", counts)
        compare(literal, brute, "literal", counts)
        compare(safety, brute, "avoid", counts, safety=True)
        confusion("safe_as_hard", brute["safety_ids"], brute["ids"], counts)
        counts["policies"] += brute["policies"]
        counts["local_nodes"] += len(brute["commands"])
        attempts["all"].update(brute["attempts"])
        if predicted["permissible"]:
            allowed.append(root)
        if brute["ids"]:
            real.append(root)
        if literal["permissible"]:
            erased.append(root)
        if brute["safety_ids"]:
            safe.append(root)
        if predicted["value"] is not None:
            values.append(predicted["value"])
        for i in BITS:
            per_world[i] |= bool(brute["per_world"][i])
        n = len(brute["commands"])
        if allowed and chosen is None:
            table = "".join(s if s in choices else choices[0]
                            for s, choices in zip(SYMBOLS * (n // 4), predicted["commands"], strict=True))
            index = int(table.replace("R", "2"), 3)
            stats, failure = rescore(index, n, paths)
            chosen = dict(root=root, id=index, table=table, attempts=stats, failure=failure)
            counts["canonical_errors"] += bool(failure) or index not in brute["ids"]
            attempts["canonical"].update(stats)
        for index in literal["ids"]:
            stats, failure = rescore(index, n, paths)
            attempts["literal"].update(stats)
            counts["literal_rescored_losses"] += bool(failure)
            if failure:
                rejected.setdefault("literal_false_pass", index)
        extra = sorted(set(predicted["ids"]) - set(brute["ids"]))
        if extra:
            rejected["exact_false_pass"] = extra[0]
        witnesses = {why: rescore(idx, n, paths)[1] for why, idx in rejected.items()}
        files["tables.jsonl"].write(json_line(dict(case=case, root=root, exact=predicted,
            literal=literal, avoid=safety, brute=brute, first_failures=witnesses)))
    for label, predicted in (("exact", allowed), ("literal", erased), ("avoid_as_hard", safe)):
        confusion(label + "_plants", [1] if predicted else [], [1] if real else [], counts)
    counts["per_world_only"] += all(per_world) and not real
    counts["per_world_win"] += all(per_world)
    counts["G_only_vs_V"] += "G" in real and "V" not in real
    counts["V_only_vs_G"] += "V" in real and "G" not in real
    counts["V_and_G"] += "V" in real and "G" in real
    counts["V_nor_G"] += "V" not in real and "G" not in real
    files["plants.jsonl"].write(json_line(dict(case=case, value=min(values, default=None),
        exact=allowed, brute=real, literal=erased, avoid=safe, per_world=per_world, canonical=chosen)))


def regression(out):
    """Store worst-world scores as exact numerators and denominators."""
    writer = csv.writer(out)
    writer.writerow(("n", "rule", "digits", "worst_num", "den"))
    summary = {}
    for n in range(1, 6):
        best, count = Counter(), Counter()
        choices = range(n + 1)  # n denotes R

        def record(rule, digits, num, den):
            writer.writerow((n, rule, "".join(map(str, digits)), num, den))
            count[rule] += 1
            best[rule] = max(best[rule], num)

        for a in choices:
            record("constant", (a,), min(int(a == i) for i in range(n)), 1)
        for table in PRODUCT(choices, repeat=n):
            record("read", table, min(int(table[i] == i) for i in range(n)), 1)
        for weights in PRODUCT(choices, repeat=n + 1):
            if sum(weights) == n:
                record("mixture", weights, min(weights[:n]), n)
        summary[n] = dict(count=count, best_numerators=best, mixture_denominator=n)
    return summary


def experiment():
    files = {name: io.StringIO(newline="") for name in
             ("plants.jsonl", "tables.jsonl", "branches.csv", "regression.csv")}
    attempts = {k: Counter() for k in ("all", "literal", "canonical")}
    by_mode = {k: Counter() for k in MODES}
    for case in PRODUCT((1, 2, 3), (1, 2, 3), range(1, 5), MODES):
        solve(case, files, by_mode[case[-1]], attempts)
    counts = Counter()
    for group in by_mode.values():
        counts.update(group)
    reg = regression(files["regression.csv"])
    checks = dict(
        all_cases=(counts["plants"], counts["policies"], counts["local_nodes"],
                   attempts["all"]["attempts"]) == (144, 144 * 13203, 144 * 20, 144 * 13203 * 24),
        hard_and_safety=all(not v for k, v in counts.items()
                            if k.startswith(("exact_", "avoid_")) and not k.startswith("avoid_as_hard")
                            and k.endswith(("_fp", "_fn", "_different_menus"))),
        projections=not counts["projection_errors"],
        canonical=not counts["canonical_errors"] and
                  attempts["canonical"]["win"] == counts["exact_plants_tp"] * 24,
        literal_pure=all(not v for k, v in by_mode["pure"].items()
                         if k.startswith("literal_") and k.endswith(("_fp", "_fn", "_different_menus"))),
        literal_strict=all(by_mode[m]["literal_plants_fp"] > 0 and
                           by_mode[m]["literal_policies_fp"] > 0 for m in MODES[1:]),
        literal_rescore=counts["literal_rescored_losses"] == counts["literal_policies_fp"],
        safety_separation=counts["safe_as_hard_fp"] > 0 and counts["avoid_as_hard_plants_fp"] > 0,
        worlds=by_mode["pure"]["per_world_only"] > 0,
        regression=all(r["best_numerators"] == dict(constant=int(n == 1), read=1, mixture=1)
                       and r["count"] == dict(constant=n + 1, read=(n + 1)**n, mixture=math.comb(2*n, n))
                       for n, r in reg.items()))
    result = {name: f.getvalue().encode("ascii") for name, f in files.items()}
    summary = dict(checks=checks, counts=counts, attempts=attempts, by_mode=by_mode, regression=reg)
    result["summary.json"] = (json.dumps(summary, sort_keys=True, indent=2) + "\n").encode("ascii")
    return result, checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="create original evidence (never overwrite)")
    args = parser.parse_args()
    frozen = json.loads((HERE / "LOCK.json").read_bytes())
    for name in ("PROTOCOL.md", "run.py"):
        if hashlib.sha256((HERE / name).read_bytes()).hexdigest() != frozen[name]:
            raise SystemExit(f"{name} differs from lock")
    start = perf_counter()
    result, checks = experiment()
    changed = []
    for name, data in result.items():
        path = HERE / name
        if args.write:
            with path.open("xb") as stream:
                stream.write(data)
        if path.read_bytes() != data:
            changed.append(name)
        print(hashlib.sha256(data).hexdigest(), name)
    print(json.dumps(checks, sort_keys=True))
    print(f"{perf_counter()-start:.3f} s, byte mismatches {changed}")
    if changed or not all(checks.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
