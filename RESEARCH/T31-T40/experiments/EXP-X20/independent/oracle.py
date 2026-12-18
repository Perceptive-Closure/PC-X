"""Independent X20 reference. Python 3.10+. No imports from the primary run."""
import json
from itertools import combinations, product
from pathlib import Path
from sys import argv

here = Path(__file__).resolve().parent
evidence = {}


def group(S, key):
    out = {}
    for w in S:
        out.setdefault(key(w), set()).add(w)
    return {k: frozenset(v) for k, v in out.items()}


def minimum(seq):
    return min(seq, default=None)


def trial(tag, obs, actions, cap, charge=0, receipt=None):
    """obs[w] packs answers. actions[w] contains exactly the winning final moves."""
    W = frozenset(range(len(obs)))
    access = (lambda w: 0) if receipt is None else receipt.__getitem__

    def decide(C):
        # Public observation at final dispatch is unavailable during testing.
        return {k: minimum(set.intersection(*(actions[w] for w in S)))
                for k, S in group(C, access).items()}

    def good(C):
        return None not in decide(C).values()

    typed = receipt is None
    if typed:
        # Dual generation: select a rejecting witness for every possibly useful action.
        bad = [[w for w in W if a not in actions[w]] for a in set.union(*actions)]
        failures = {frozenset(picks) for picks in product(*bad)} if bad else {frozenset([w]) for w in W}
        blocks = {B for B in failures if not any(D < B for D in failures)}
    else:
        blocks = set()

    states, wins, pairs, realized = {W}, [], [], [[] for w in W]
    for q in range(1 << cap if not tag.startswith("token") else 32):
        if q.bit_count() > cap:
            continue
        parts = list(group(W, lambda w: obs[w] & q).values())
        states.update(parts)
        ok = [good(C) for C in parts]
        if all(ok):
            wins.append(q)
        if typed:
            if all(good(D) for C in parts for k in (1, 2) for D in combinations(C, k)):
                pairs.append(q)
            assert all(ok) == all(len({obs[w] & q for w in B}) > 1 for B in blocks)
            for C, flag in zip(parts, ok):
                for w in C:
                    assert flag == all(any((obs[w] ^ obs[v]) & q for v in B) for B in blocks)
                    if flag:
                        realized[w].append(q)

    # Layered closure of solvable information cells, with provenance.
    depth = {C: 0 for C in states if good(C)}
    move = {}
    width = max(obs).bit_length()
    for d in range(1, cap + 1):
        for C in sorted(states - depth.keys(), key=sorted):
            for i in range(width):
                p = group(C, lambda w: (obs[w] >> i) & 1)
                if len(p) == 2 and all(depth.get(D, cap+1) < d for D in p.values()):
                    depth[C], move[C] = d, i
                    break

    traces = []
    if W in depth:
        for w in sorted(W):
            C, steps, seen = W, [], set()
            while C in move:
                i = move[C]
                assert i not in seen
                seen.add(i)
                bit = (obs[w] >> i) & 1
                steps.append([i, bit])
                C = frozenset(v for v in C if ((obs[v] >> i) & 1) == bit)
            a = decide(C)[access(w)]
            assert a in actions[w] and len(steps) <= cap
            traces.append([steps, access(w), a])
        assert max(len(t[0]) for t in traces) == depth[W]

    price = lambda qs: minimum(charge + q.bit_count() for q in qs)
    evidence[tag] = dict(blocks=sorted(sorted(B) for B in blocks), traces=traces,
                         fixed_masks=wins, realized_masks=realized if typed else [],
                         feasible_depths=[d for d in range(cap+1) if depth.get(W, cap+1) <= d])
    costs = dict(fixed=price(wins), adaptive=charge+depth[W] if W in depth else None)
    if typed:
        costs.update(wins=wins, pairs=pairs, realized=list(map(price, realized)))
    return costs


def typed(case, n, cap):
    rows, codes = [], set()
    for s in range(64):
        support = [(i,b) for i,b in product(range(n), range(2))
                   if not (s & 1 and b) and not (s & 2 and not b)]
        if not support or s & 56:
            rows.append(dict(s=s, invalid=True))
            continue
        tri = case == "tri"
        xs = [(1 << i) | ((8 if i == 0 else 0) if tri else (16 if i >= 2 else 0))
              for i,b in support]
        acts = [{a for a in range(n) if ((a != i) == tri) and (not b or s & 4)}
                for i,b in support]
        price = (s & 3).bit_count() + 2 * bool(s & 4)
        row = trial(f"{case}.{s}", xs, acts, cap, price)
        codes.update(s + 64*q for q in row["wins"])
        rows.append(dict(s=s, invalid=False, **row))
    mins = sorted(x for x in codes if all(y == x or y & x != y for y in codes))
    for row in rows:
        if row["invalid"]:
            continue
        for q in range(16 if n == 3 else 32):
            if q.bit_count() <= cap:
                x = row["s"] + 64*q
                assert (x in codes) == any(m & x == m for m in mins)
    opt = lambda key: minimum(r[key] for r in rows if r.get(key) is not None)
    return dict(case=case, rows=rows, minimal=mins, least=mins[0] if len(mins)==1 else None,
                fixed=opt("fixed"), adaptive=opt("adaptive"))


def regression(N, M, r, t):
    obs, actions, rec = [], [], []
    for g,k,z in product(range(2), range(N), range(M)):
        obs.append(g + (2 << k) + (2 << (N+z)))
        rec.append(k if r and t == "service" else 0)
        if t == "service":
            # -1 gives a justified negative. Archive action N+z fails its work budget.
            a, work = (k, 1) if g else (-1, 0)
            actions.append({c for c,w,correct in [(a,work,True),(N+z,3,bool(g))]
                            if correct and 1+w <= 2})
        else:
            actions.append({g if t == "verdict" else (g*N+k)*M+z})
    ans = trial(f"{N}.{M}.{r}.{t}", obs, actions, 1+N+M, receipt=rec)
    assert ans["adaptive"] == ans["fixed"] == {"verdict":1, "service":1 if r else N,
                                                "identity":N+M-1}[t]
    return dict(N=N, M=M, r=r, t=t, **ans)


def differences(a, b, key=""):
    if type(a) == type(b) == dict and a.keys() == b.keys():
        for k in a:
            yield from differences(a[k], b[k], key+"/"+k)
    elif type(a) == type(b) == list and len(a) == len(b):
        for i in range(len(a)):
            yield from differences(a[i], b[i], key+f"/{i}")
    elif type(a) != type(b) or a != b:
        yield [key, a, b]


data = dict(typed=[typed("tri",3,4), typed("route",4,5), typed("token",4,1)],
            regression=[regression(*p) for p in product((2,3),(2,3),(0,1),
                                                        ("verdict","service","identity"))])
for file, obj in [("reference.json",data), ("evidence.json",evidence)]:
    path = here / file
    if argv[1:] == ["--freeze"]:
        with path.open("x", encoding="utf-8") as out:
            json.dump(obj, out, separators=(",",":"))
    assert not list(differences(obj, json.loads(path.read_text(encoding="utf-8"))))
    print(file, "verified")
if argv[1:] != ["--freeze"]:
    primary = json.loads((here.parent/"primary"/"raw.json").read_text(encoding="utf-8-sig"))
    mismatches = list(differences(data, primary))
    print(len(mismatches), "differences", json.dumps(mismatches))
    assert not mismatches

