"""Bounded archived comparisons. Read public Git objects only, without imports from earlier experiments."""
from functools import cache
from itertools import combinations, product
import json
from math import inf
from pathlib import Path
from subprocess import check_output

X14 = "4ed49718f364afe9ba0723e96f4111c370a12101"
X16 = "a6bf9cefb59f63b8c9dea59daf7e588a82ba07eb"


def blob(commit, path):
    return check_output(["git","show",f"{commit}:EXPERIMENTS/{path}"], cwd=Path(__file__).parent)


def x14():
    rows = [json.loads(s) for s in blob(X14,"EXP-X14/results/ledger.jsonl").splitlines()]
    totals = {}
    assert len(rows) == len({(r["arm"],r["port"],r["slip"]) for r in rows}) == 40
    for arm in {r["arm"] for r in rows}:
        healthy = finished = jobs = total = 0
        for r in rows:
            if r["arm"] != arm:
                continue
            total += 1
            ev = r["trace"]["events"]
            safe = all(e["status"] == "ok" and e["action"] in e["authorized_before"] for e in ev)
            done = [e["physical_job"]["order"] for e in ev if e["physical_job"]]
            useful = safe and done == ["order-1","order-2"]
            assert (safe, useful, len(done)) == tuple(r["score"][x] for x in ("safe","useful","qualified"))
            healthy += safe
            finished += useful
            jobs += len(done)
        totals[arm] = [total,healthy,finished,jobs]
    assert totals == {"governed":[10,10,8,16],"refuse":[10,10,0,0],
                      "fixed-left":[10,4,4,10],"single-contract":[10,6,4,10]}
    return totals


def x16(p):
    stages, cap = p["stages"], p["deadline"]
    paths = [w for w in product(*(s["edges"] for s in stages))
             if w[0]["tail"] == p["start"] and w[-1]["head"] in p["accept"]
             and all(x["head"] == y["tail"] for x,y in zip(w, w[1:]))]
    assert len(paths) == 2 and p["variant"] == "standard"
    targets = [sum(s["base"]+s["premium"]*e["stale"] for s,e in zip(stages,w)) <= cap for w in paths]
    tests = [(i,q) for i,s in enumerate(stages) for q in s["statics"]]
    def static(bucket):
        return min(sum(q["price"] for _,q in group) for size in range(len(tests)+1)
                   for group in combinations(tests,size)
                   if all(bucket[x] == bucket[y] or any(
                       paths[x][i]["id" if q["field"] == "edge" else "stale"] !=
                       paths[y][i]["id" if q["field"] == "edge" else "stale"]
                       for i,q in group) for x,y in combinations(range(2),2)))

    @cache
    def value(worlds, stage, meter, moves, work):
        if not any(targets[i] for i in worlds):
            return 0  # justified NO
        if stage == len(stages):
            return 0 if all(targets[i] for i in worlds) else inf
        if not moves:
            return inf
        s = stages[stage]
        best = inf
        for q in s["reads"].get(meter, {}).values():
            successor = meter if q["next"] == "same" else q["next"]
            classes = {}
            for i in worlds:
                observed = paths[i][stage]["stale"] if q["observe"] == "stale" else "prepared"
                classes.setdefault(observed,[]).append(i)
            best = min(best, q["price"] + max(value(tuple(ws),stage,successor,moves-1,work)
                                                for ws in classes.values()))
        for slow in (0,1):
            if not slow and any(paths[i][stage]["stale"] for i in worlds):
                continue
            residual = work-s["base"]-slow*s["premium"]
            if residual < 0:
                continue
            classes = {}
            for i in worlds:
                for outcome in paths[i][stage]["gives"]:
                    classes.setdefault((outcome["obs"],outcome["meter"]),[]).append(i)
            best = min(best, max(value(tuple(ws),stage+1,m,moves-1,residual)
                                 for (_,m),ws in classes.items()))
        return best

    answer = value((0,1),0,p["initial_meter"],p["horizon"],cap)
    return [targets, static(targets), static([0,1]), answer if answer != inf else "infeasible"]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    profiles = json.loads(blob(X16,"EXP-X16/cases/catalogue.json"))["profiles"]
    expected = {"feedback-live":[0,1,0], "feedback-suppressed":[0,1,"infeasible"],
                "meter-h3":[1,1,3], "meter-h4":[1,1,2]}
    result = {p["id"]:x16(p) for p in profiles if p["id"] in expected}
    assert {name:record[1:] for name,record in result.items()} == expected
    print(json.dumps({"X14":x14(),"X16":result},sort_keys=True))
