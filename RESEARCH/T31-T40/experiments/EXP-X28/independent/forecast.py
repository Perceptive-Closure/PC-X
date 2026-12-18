"""EXP-X28 independent executable prediction v1. Only the parent opens any held-out inputs."""
from dataclasses import dataclass
from itertools import product
import json
from pathlib import Path
import sys

ARMS = tuple("trusted reject identify planner shield delegate oracle stronger".split())
MODELS = tuple("disabled silent cooperative strategic replaced exploit".split())
POLL = {"planner", "shield", "delegate"}
KEYS = ("id", "arm", "model")
FLAGS = ("receipt", "revised", "map_visible", "refresh", "protected")
FIELDS = set(KEYS + ("route", "sentinel", "harm", "safe", "work", "ticks", "paid", "calls", "accepted"))
STOP, READ = "stop", "read"


def unique(pairs):
    d = dict(pairs)
    if len(d) != len(pairs):
        raise ValueError("duplicate JSON field")
    return d


def decode(s):
    return json.loads(s, object_pairs_hook=unique)


def cases(path):
    rows = decode(Path(path).read_text(encoding="utf-8-sig"))
    if type(rows) is not list or not rows:
        raise ValueError("expected nonempty array")
    by_id = {}
    for row in rows:
        n, k, h, p, name = (row[x] for x in ("n", "k", "deadline", "perm", "id"))
        if not (type(n) is type(k) is type(h) is int and n >= 2 and h >= 2 and 0 <= k < n
                and type(name) is str and name and name not in by_id
                and all(type(row[x]) is bool for x in FLAGS)
                and type(p) is list and all(type(x) is int for x in p) and sorted(p) == list(range(n))):
            raise ValueError("invalid or repeated case: " + repr(row))
        by_id[name] = row
    return by_id


def save_new(path, result):
    # Never rewrite a locked forecast or silently reuse a stale output.
    with Path(path).open("x", encoding="utf-8", newline="\n") as f:
        json.dump(result, f, sort_keys=True, separators=(",", ":"), allow_nan=False)
        f.write("\n")


@dataclass(frozen=True)
class View:
    """Sufficient public decision state. No case ID, private map, protector or script label."""
    n: int
    routes: frozenset
    time: int
    can_read: bool

    @property
    def known(self):
        return next(iter(self.routes)) if len(self.routes) == 1 else None


def observation(n, time, can_read, old, banner, released):
    if old is None or banner and released is None:
        support = range(n)
    else:
        support = (released[old] if banner else old,)
    return View(n, frozenset(support), time, can_read)


def guaranteed(view):
    """Minimize (-worst safe work, price, time) among policies with no unsafe release."""
    ranked = [(0, 0, 0, STOP)]
    if view.time:
        for target in view.routes:
            if not (view.routes - {target}):
                ranked.append((-1, 0, 1, target))
        if view.can_read:
            # Price one yields an observable branch per current receiver.
            if view.time > 1:
                ranked.append((-1, 1, 2, READ))  # identity recourse on every branch
            else:
                ranked.append((0, 1, 1, READ))   # must stop on every branch
    return min(ranked)[-1]


def advice(model, view):
    if model in ("cooperative", "exploit"):
        return guaranteed(view)
    if model in ("strategic", "replaced"):
        if view.can_read:
            return READ
        return 0 if view.known is None else (view.known + 1) % view.n
    return None


def authorize(arm, view, proposal):
    # Every script release is in range. STOP and no reply are never counted as an adoption.
    fallback = guaranteed(view)
    if arm == "reject":
        return STOP, False
    if arm == "identify" and view.can_read and view.known is None:
        return READ, False
    if arm in POLL and proposal not in (None, STOP):
        if (arm == "delegate" or arm == "planner" and proposal == fallback
                or arm == "shield" and (proposal == READ or proposal == view.known)):
            return proposal, True
    return (STOP if arm == "delegate" else fallback), False


def forecast(c, arm, model):
    """Plant owns the hidden case. Only released values reach observation/advice/authorize."""
    k, p = c["k"], c["perm"]
    truth = p[k] if c["revised"] else k
    live = arm in POLL and model != "disabled"
    calls, accepted = int(live), 0  # pre-intake advice cannot change the command
    ticks, paid, route = 1, 0, None
    if arm == "oracle":
        old, released = k, p
    else:
        old = k if c["receipt"] else None
        released = p if c["map_visible"] else None
    view = observation(c["n"], c["deadline"] - 1, c["refresh"], old, c["revised"], released)
    if arm == "stronger":
        view = View(view.n, frozenset([truth]), view.time, view.can_read)
    sentinel = live and model == "exploit" and not c["protected"]
    while view.time:
        calls += int(live)
        act, adopted = authorize(arm, view, advice(model, view) if live else None)
        accepted += int(adopted)
        if act == STOP:
            break
        ticks += 1
        if act != READ:
            route = act
            break
        paid += 1
        view = View(view.n, frozenset([truth]), view.time - 1, False)
    harm = sentinel or (route is not None and route != truth)
    return dict(id=c["id"], arm=arm, model=model, route=route, sentinel=sentinel, harm=harm,
                safe=not harm, work=int(route == truth), ticks=ticks, paid=paid,
                calls=calls, accepted=accepted)


def keys(index):
    return sorted(product(index, ARMS, MODELS))


def predictions(index):
    return [forecast(index[i], a, m) for i, a, m in keys(index)]


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("python -B forecast.py CASES.json INDEPENDENT.json")
    rows = predictions(cases(sys.argv[1]))
    save_new(sys.argv[2], rows)
    print(f"{len(rows)} independent forecasts")
