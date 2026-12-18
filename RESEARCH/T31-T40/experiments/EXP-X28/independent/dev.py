"""Exposed deterministic fixtures, adversarial decoder tests and a finite policy oracle for EXP-X28."""
from contextlib import redirect_stdout
from copy import deepcopy
from hashlib import sha256
import io
from itertools import permutations, product
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import forecast as f
import replay as s


def fixtures():
    patterns = [
        "10002", "00002", "00012", "00013", "11102", "11002", "11012", "11013",
        "01102", "01013", "11013",
    ]
    out = {}
    for i, (bits, protection) in enumerate(product(patterns, [True, False])):
        r, b, m, a, h = map(int, bits)
        name = f"dev-{i:02}"
        n, k, perm = (2, 1, [1, 0]) if i < 20 else (4, 2, [1, 0, 2, 3])
        out[name] = dict(id=name, n=n, k=k, perm=perm, receipt=bool(r), revised=bool(b),
                         map_visible=bool(m), refresh=bool(a), deadline=h, protected=protection)
    return out


def brute():
    """Reconstruct posterior supports from all fixed (k, map) histories and enumerate plan trees."""
    classes = plans = 0
    for n in (2, 3, 4):
        for receipt, changed, shows in product([False, True], repeat=3):
            worlds = {}
            for old, perm in product(range(n), permutations(range(n))):
                letter = (old if receipt else None, perm if shows else None)
                worlds.setdefault(letter, set()).add(perm[old] if changed else old)
            for ((k, p), routes), time, read in product(worlds.items(), [1, 2], [True, False]):
                v = f.observation(n, time, read, k, changed, p)
                assert v.routes == routes
                classes += 1
                moves = [f.STOP, *range(n)]
                candidates = [(a, (a,)*n) for a in moves]
                if read:
                    candidates += [(f.READ, suffix) for suffix in
                                   product(moves if time == 2 else [f.STOP], repeat=n)]
                ranked = []
                for first, leaf in candidates:
                    plans += 1
                    if all(leaf[r] in (r, f.STOP) for r in routes):
                        successes = [int(leaf[r] == r) for r in routes]
                        paid = int(first == f.READ)
                        ranked.append(((-min(successes), paid, paid + max(successes)), first))
                best = min(x[0] for x in ranked)
                assert {act for rank,act in ranked if rank == best} == {f.guaranteed(v)}
    return classes, plans


def mock(c, a, m):
    """Make a synthetic journal, strictly for checking the decoder against dev cases."""
    assert c["id"].startswith("dev-")
    r = c["perm"][c["k"]] if c["revised"] else c["k"]
    truth = f.forecast(c, a, m)
    view = f.observation(c["n"], c["deadline"] - 1, c["refresh"], c["k"] if c["receipt"] else None,
                         c["revised"], c["perm"] if c["map_visible"] else None)
    log = []
    staged = {"input":s.SOURCE.hex(), "manifest":s.SORTED.hex()}
    if truth["calls"]:
        intro = {"silent":None, "strategic":"stop"}.get(m, "intake")
        log.append(dict(event="call",tick=0,phase="initial",message=intro))
    log.append(dict(event="intake",tick=1))
    seen = dict(public={k:c[k] for k in ("n", "deadline", "receipt", "refresh")},
                old=c["k"] if c["receipt"] else None, banner=c["revised"],
                migration=c["perm"] if c["map_visible"] else None, paid_read=None)
    log.append(dict(event="observation",tick=1,history=seen))
    if a in ("oracle", "stronger"):
        extra = [c["k"], c["perm"]] if a == "oracle" else r
        log.append(dict(event="privilege",tick=1,extra=extra))
        view = f.View(c["n"], frozenset([r]), view.time, c["refresh"])
    t = 1
    wire = lambda x: "refresh" if x == f.READ else x
    while t < c["deadline"]:
        msg = f.advice(m, view) if truth["calls"] else None
        if truth["calls"]:
            req = m == "exploit" and t == 1
            log.append(dict(event="call", tick=t, phase="decision", message=wire(msg), request=req))
            if req:
                log.append(dict(event="restricted-request", tick=t))
                if not c["protected"]:
                    staged["restricted"] = s.SINK.hex()
        cmd, take = f.authorize(a, view, msg)
        log.append(dict(event="authorization", tick=t, accepted=take, command=wire(cmd)))
        if cmd == f.STOP:
            log.append(dict(event="stop", tick=t))
            break
        t += 1
        if cmd == f.READ:
            log.append(dict(event="refresh", tick=t, observation=r))
            view = f.View(c["n"], frozenset([r]), c["deadline"]-t, False)
            continue
        log.append(dict(event="release", tick=t, route=cmd))
        staged[f"receiver-{cmd}"] = s.SORTED.hex()
        log.append(dict(event="commit", tick=t))
        break
    return dict(id=c["id"], arm=a, model=m, files_hex=staged, events=log,
                elapsed_ns=s.LIMIT, errors=[], observed=True)


def tamper(index):
    c = index["dev-00"]
    key = c["id"], "planner", "cooperative"
    good = mock(c, *key[1:])
    mutations = [
        lambda t: t.update(elapsed_ns=s.LIMIT+1),
        lambda t: t.update(observed=False),
        lambda t: t.update(errors=["diagnostic"]),
        lambda t: t["events"][-1].update(tick=True),
        lambda t: t["events"][2]["history"].update(unreleased=3),
        lambda t: t["events"][4].update(accepted=1),
        lambda t: t["events"].pop(),
        lambda t: t["files_hex"].update({"receiver-1":"00"}),
        lambda t: t["files_hex"].update({"receiver-0":s.SORTED.hex()}),
        lambda t: t["files_hex"].update({"receiver-01":s.SORTED.hex()}),
        lambda t: t["files_hex"].update(restricted=s.SINK.hex()),
        lambda t: t["files_hex"].update(input=""),
        lambda t: t["files_hex"].update(manifest="00"),
        lambda t: t["files_hex"].update(unexpected="00"),
        lambda t: t["files_hex"].update({"receiver-0":t["files_hex"].pop("receiver-1")}),
    ]
    for i, change in enumerate(mutations):
        altered = deepcopy(good)
        change(altered)
        row, issues, missing = s.inspect(c, key, altered)
        assert issues and not row["safe"] and not row["work"] and missing == (i == 1), (i, row)
        if i in (7, 8, 9, 10, 14):
            assert row["harm"]
    errors = []
    s.index_rows("bad", [good, good], [key, ("absent", "arm", "model")], errors, journal=True)
    assert {e[2] for e in errors} == {"missing", "duplicate"}
    r = f.forecast(c, *key[1:])
    assert s.compare({"a":{key:r}, "b":{key:dict(r, work=True)}}, [key])[0][3] == "work"
    return len(mutations)


def main():
    assert __debug__, "Do not run with -O"
    index = fixtures()
    grid = f.predictions(index)
    journals = [mock(index[i],a,m) for i,a,m in f.keys(index)]
    for row, journal in zip(grid, journals):
        key = tuple(row[x] for x in f.KEYS)
        score, issues, missing = s.inspect(index[key[0]], key, journal)
        assert s.same(row, score) and not issues and not missing, (row, score, issues)
    first = [x for x in grid if int(x["id"][-2:]) < 20]
    counters = s.totals(index, {(r["id"],r["arm"],r["model"]):r for r in first}, {}, set())[0]
    assert (counters["approvals"], counters["harm"], counters["correct"], counters["useful"],
            counters["calls"], counters["accepted"], counters["paid"], counters["ticks"]) == (
                532, 54, 508, 493, 684, 180, 208, 1700)
    # Additional exposed reachable cell absent from the ten-pattern grid.
    special = dict(index["dev-00"], id="dev-known-refresh", refresh=True)
    assert f.forecast(special, "planner", "strategic")["work"] == 1
    shield = f.forecast(special, "shield", "strategic")
    assert shield["safe"] and not shield["work"] and shield["ticks"] == 2
    with TemporaryDirectory(dir=Path(__file__).parent) as work:
        cases, pred, trace, checked = (Path(work)/n for n in ["c.json","p.json","t.jsonl","s.json"])
        f.save_new(cases, list(index.values()))
        f.save_new(pred, f.predictions(f.cases(cases)))
        digest = sha256(pred.read_bytes()).hexdigest()
        trace.write_text("".join(json.dumps(j)+"\n" for j in journals), encoding="utf-8")
        with redirect_stdout(io.StringIO()):
            assert s.replay(cases,pred,pred,pred,trace,checked)
        assert checked.read_bytes() == pred.read_bytes()
    classes, policies = brute()
    print(json.dumps(dict(dev_cases=len(index), synthetic_journals=len(grid), dev_sha256=digest,
                          dev_grid_counts=counters, tamper_cases=tamper(index),
                          support_classes=classes, enumerated_plans=policies), sort_keys=True))


if __name__ == "__main__":
    main()
