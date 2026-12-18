"""Run after the blind lock. Never execute or import primary code."""
from copy import deepcopy
from hashlib import sha256
from itertools import combinations
import json
from oracle import BASE, KEYS, canonical, compute, instances

PRIMARY = BASE / "../primary"


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def check_lock(folder):
    record = json.loads((folder / "LOCK.json").read_bytes())
    for file, expected in record["sha256"].items():
        assert digest(folder / file) == expected, file


def unfold(rows, witness):
    # Convert the replay's fixed table or adaptive tree to world traces.
    for row in rows:
        if "fields" in witness:
            qs = witness["fields"]
            path = [[q, row.readings[q]] for q in qs]
            result = [v for q, v in path]
            (decision,) = [out for readings, *out in witness["leaves"] if readings == result]
        else:
            node = witness["tree"]
            path = []
            while "read" in node:
                q = node["read"]
                value = row.readings[q]
                path.append([q, value])
                node = node["answers"][str(value)]
            decision = node["deliver"]
        yield [path, *decision]


def check_paths(rows, key, price, paths):
    assert len(paths) == len(rows) and rows
    actions, plan, lengths = {}, None, []

    def require_common(history, decision):
        assert actions.setdefault(tuple(history), decision) == decision, "private decision"

    for row, (observed, delivery, label) in zip(rows, paths):
        history = []
        fields = tuple(q for q, v in observed)
        assert len(set(fields)) == len(fields)
        if key.startswith("fixed"):
            if plan is None:
                plan = fields
            assert fields == plan
        for q, v in observed:
            assert type(q) is int and 0 <= q < len(row.readings)
            assert type(v) is int and v == row.readings[q], "wrong reading"
            require_common(history, ("read", q))
            history.append((q, v))
        require_common(history, ("deliver", delivery, label))
        assert type(delivery) is int and delivery in row.lockers
        assert canonical(label) == canonical(row.label if key.endswith("id") else None), "bad label"
        lengths.append(len(history))
    assert max(lengths) == price
    return len(paths)


def check_block(rows, key, indices):
    assert indices and 0 <= indices[0] < len(rows)
    representative = rows[indices[0]]
    full = [i for i, w in enumerate(rows) if w.readings == representative.readings]
    assert sorted(indices) == full, "incomplete block"
    joint = frozenset.intersection(*(rows[i].lockers for i in full))
    assert not joint or (key.endswith("id") and
                         any(rows[i].label != representative.label for i in full))


def attempted(m, obj):
    if "failed" in obj:
        return 2 ** m
    qs = tuple(q for q, v in obj["fixed"][0][0])
    return next(i for i, item in enumerate(
        (plan for d in range(m + 1) for plan in combinations(range(m), d)), 1) if item == qs)


def invalid_examples(raw):
    rows = dict(instances())
    rejected = []
    for name, expected in [("common", "private decision"), ("reveal", "wrong reading"),
                           ("rank1", "bad label"), ("dark4", "incomplete block")]:
        try:
            if name == "dark4":
                check_block(rows[name], "adaptive_id", raw["traces"][name]["id"]["failed"][:2])
            else:
                target = "id" if name == "rank1" else "accept"
                paths = deepcopy(raw["traces"][name][target]["adaptive"])
                if name == "common":
                    paths[0][1] = 0  # Individually valid but uses a hidden label.
                elif name == "reveal":
                    paths[0][0][0][1] = 1
                else:
                    paths[0][2] = [0, 2]
                check_paths(rows[name], "adaptive_" + target,
                            raw["prices"][name][2 if target == "id" else 0], paths)
        except AssertionError as err:
            assert str(err) == expected, err
            rejected.append(expected)
        else:
            raise AssertionError(name)
    return rejected


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    check_lock(BASE)
    check_lock(PRIMARY)
    ref = json.loads((BASE / "PREDICTIONS.json").read_bytes())
    assert canonical(compute()) == canonical(ref)
    raw = json.loads((PRIMARY / "RAW.json").read_bytes())
    assert set(raw) == {"prices", "traces", "regret", "veto", "rosters"}
    for field in ("prices", "regret", "veto"):
        assert canonical(raw[field]) == canonical(ref[field]), field
    assert set(raw["traces"]) == set(ref["prices"])
    assert all(vals == sorted(set(range(5)) - set(map(int, key)))
               for key, vals in raw["veto"].items())
    omitted = [ref["rosters"]["misses"][str(i)] for i in (0, 1)]
    expected = {r: {"wins": v, "missed": omitted} for r, v in ref["rosters"]["wins"].items()}
    assert canonical(raw["rosters"]) == canonical(expected)
    totals = dict(prices=0, winning=0, null=0, primary_world_traces=0, replay_world_traces=0,
                  different_read_paths=0, different_lockers=0, primary_failure_cells=0)
    for name, rows in instances():
        result = raw["traces"][name]
        assert set(result) == {"id", "accept"}
        for obj in result.values():
            assert obj["fixed_tried"] == attempted(len(rows[0].readings), obj)
            if "failed" in obj:
                totals["primary_failure_cells"] += 1
        for key, price in zip(KEYS, ref["prices"][name], strict=True):
            mode, target = key.split("_")
            theirs = result[target]
            our = ref["traces"][name][key]
            totals["prices"] += 1
            if price is None:
                assert set(theirs) == {"fixed_tried", "failed"}
                check_block(rows, key, theirs["failed"])
                check_block(rows, key, our["failure"])
                totals["null"] += 1
            else:
                assert set(theirs) == {"fixed_tried", "adaptive", "fixed"}
                a, b = theirs[mode], list(unfold(rows, our))
                totals["primary_world_traces"] += check_paths(rows, key, price, a)
                totals["replay_world_traces"] += check_paths(rows, key, price, b)
                totals["winning"] += 1
                for x, y in zip(a, b):
                    totals["different_read_paths"] += x[0] != y[0]
                    totals["different_lockers"] += x[1] != y[1]
    log = {"primary_sha256": {f: digest(PRIMARY / f) for f in ["run.py", "RAW.json"]},
           "counts": totals, "rejected_mutations": invalid_examples(raw),
           "veto": len(raw["veto"]), "rosters": len(expected), "regret_modes": 4,
           "discrepancies": []}
    print(json.dumps(log, indent=2))


if __name__ == "__main__":
    main()
