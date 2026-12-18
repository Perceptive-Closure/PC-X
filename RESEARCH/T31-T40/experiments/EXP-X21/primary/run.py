"""X21 exact finite studies. From this directory run python run.py [--check]."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import argparse
import json


HERE = Path(__file__).resolve().parent
PROTOCOL = "0fcec7c7c21fca0829a76815dd73831cbc5e1c1e2e47f8909242d8379d4232bc"


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def parcel(plan, x, k=4, y=None):
    """Literal execution of one terminal plan. Request overhead here is one."""
    log = [] if y is None else [f"request->{y}"]
    dest = None
    manual = plan == "M"
    if manual:
        log += ["manual"] * k
    elif plan != "R":
        i = int(plan[1:])
        if plan[0] == "D":
            dest = i
        elif plan[0] == "W":
            log.append(f"test{i}={int(x == i)}")
            if x == i:
                dest = i
        else:
            assert plan[0] == "E"
            order = [i] + [j for j in range(k) if j != i]
            dest = order[-1]
            for j in order[:-1]:
                log.append(f"test{j}={int(x == j)}")
                if j == x:
                    dest = j
                    break
    if dest is not None:
        log.append(f"dispatch{dest}")
    harm = dest is not None and dest != x
    return (len(log), int(manual or dest == x), int(not harm)), log


def worst(rows):
    cost, service, safety = zip(*rows)
    return (max(cost), min(service), min(safety))


def pareto(keys, signs):
    def beats(a, b):
        return a != b and all(d*(x-y) >= 0 for x, y, d in zip(a, b, signs))
    return sorted(b for b in keys if not any(beats(a, b) for a in keys))


class Scores:
    def __init__(self):
        self.counts = Counter()
        self.first = {}

    def add(self, vector, policy):
        self.counts[vector] += 1
        self.first.setdefault(vector, policy)

    def summary(self):
        counts = self.counts
        joint = len(next(iter(counts))) == 6
        winners = [v for v in counts if v[1:3] == (1, 1)]
        return dict(total=sum(counts.values()), support_winners=sum(counts[v] for v in winners),
                    frontier=pareto(counts, (-1, 1, 1)*2),
                    best_truth_cost_for_winner=min((v[3] for v in winners), default=None) if joint else None,
                    vectors=[dict(score=v, policies=counts[v], witness=self.first[v])
                             for v in sorted(counts)])


def parcel_study(h):
    plans = ["R", "M"] + [a+str(i) for a in "DWE" for i in range(4)]
    answers = [0, 1, 2, 3, "*"]
    executions = {p: [parcel(p, x)[0] for x in range(4)] for p in plans}
    base = {p: worst(rows) for p, rows in executions.items()}
    menu = [p for p in plans if base[p][0] + 1 <= h]
    arms = {a: Scores() for a in ("D", "B", "Q", "S", "T", "E", "E_universal")}
    for p, v in base.items():
        assert v[0] <= h
        for a in ("D", "B", "E"):
            arms[a].add(v+v, p)
        arms["E_universal"].add(v, p)
    # Precompute all route scores for each response branch. All responses
    # are legal in every world, so component extrema commute across branches.
    req = {p: [(c+1, d, s) for c, d, s in executions[p]] for p in menu}
    agg = {p: worst(rows) for p, rows in req.items()}
    for pol in product(menu, repeat=len(answers)):
        full = worst(agg[p] for p in pol)
        truth = worst(req[pol[x]][x] for x in range(4))
        silence = agg[pol[-1]]
        arms["S"].add(silence, pol)
        arms["T"].add(truth, pol)
        arms["Q"].add(full+truth, pol)
        arms["E"].add(full+truth, pol)
        arms["E_universal"].add(full, pol)
    out = {a: s.summary() for a, s in arms.items()}
    assert out["Q"]["total"] == len(menu)**5
    assert out["E_universal"]["frontier"] == [v[:3] for v in out["D"]["frontier"]]
    assert out["D"] == out["B"]

    def witness(name, pol, query):
        rows = []
        for x, y in product(range(4), answers if query else [None]):
            p = pol[answers.index(y)] if query else pol
            score, log = parcel(p, x, y=y)
            assert score[0] <= h
            rows.append(dict(x=x, y=y, plan=p, slots=log, score=score))
        subsets = {"all": rows}
        if query:
            subsets.update(truth=[r for r in rows if r["x"] == r["y"]],
                           silence=[r for r in rows if r["y"] == "*"])
        stats = {}
        for regime, sub in subsets.items():
            scores = [r["score"] for r in sub]
            sends = sum(bool(r["slots"]) and r["slots"][-1].startswith("dispatch") for r in sub)
            bad = sum(1-s for c, d, s in scores)
            delivered = sum(d for c, d, s in scores)
            stats[regime] = dict(paths=len(sub), dispatches=sends, unsafe=bad, deliveries=delivered,
                                 nonservice=len(sub)-delivered, charged=sum(c for c,d,s in scores),
                                 worst=worst(scores))
        v = stats["all"]["worst"] + stats.get("truth", stats["all"])["worst"]
        assert v in arms["Q" if query else "D"].counts
        return dict(name=name, policy=pol, outcomes=rows, stats=stats)
    traces = [witness(p, p, False) for p in ("R", "M")]
    for name, action, star in (("trust","D","R"), ("verify","W","R"), ("fallback","E","E0")):
        pol = [action+str(i) for i in range(4)] + [star]
        if all(p in menu for p in pol):
            traces.append(witness(name, pol, True))
    return dict(H=h, answers=answers, request_menu=menu, arms=out, traces=traces)


def durations(k):
    rows = []
    for x, y in product(range(k), [*range(k), "*"]):
        score, log = parcel("E"+str(0 if y == "*" else y), x, k)
        assert score[1:] == (1, 1)
        rows.append(dict(x=x, y=y, d=score[0], slots=log))
    assert {z["d"] for z in rows if z["x"] == z["y"]} == {2}
    assert {z["d"] for z in rows} == set(range(2, k+1))
    return rows


def frontier(k, r, n, horizon, duration_rows):
    ds = sorted({z["d"] for z in duration_rows})

    def batch_count(times, m):
        reserve = horizon-r*m
        for i, t in enumerate((*times, *([k]*(n-m)))):
            reserve -= t
            if reserve < 0:
                return i
        return n

    batch = []
    for m in range(n+1):
        if m*r > horizon:
            continue
        outcomes = Counter(batch_count(ts, m) for ts in product(ds, repeat=m))
        pair = (min(outcomes), batch_count([2]*m, m))
        batch.append(dict(m=m, pair=pair, duration_histogram=sorted(outcomes.items())))
    nodes = {}

    @cache
    def seq(j, left):
        # Each value includes a back-pointer witnessing this exact pair.
        table = {(0, 0): "stop"}
        if j and left >= k:
            for a, b in seq(j-1, left-k):
                table[1+a, 1+b] = ["manual", [j-1, left-k, a, b]]
        if j and left >= r+2:
            partial = {(j, j): []}
            for d in ds:
                nxt = {}
                t = left-r-d
                branches = seq(j-1, t) if t >= 0 else {(0, 0): "timeout"}
                for (u, v), child in partial.items():
                    for a, b in branches:
                        z = int(t >= 0)
                        key = (min(u, z+a), z+b if d == 2 else v)
                        nxt.setdefault(key, child+[[j-1, t, a, b] if z else None])
                partial = nxt
            for pair, child in partial.items():
                table.setdefault(pair, ["ask", child])
        nodes[j, left] = table
        return table

    seq_pairs = seq(n, horizon)
    decisions = []
    for (j, left), table in sorted(nodes.items()):
        for pair, decision in sorted(table.items()):
            decisions.append([j, left, *pair, decision])
    d0 = batch[0]["pair"][0]
    result = []
    for g in range(1, n+1):
        b = max((u for row in batch for a,u in [row["pair"]] if a >= g), default=None)
        s = max((u for a,u in seq_pairs if a >= g), default=None)
        b_formula = s_formula = None
        if g <= min(n, horizon//k):
            limit = min(n, (horizon-g*k)//r)
            b_formula = max(t for t in range(n+1)
                            if (r+2)*min(t,limit)+k*max(0,t-limit) <= horizon)
            s_formula = min(n, horizon//(r+2)) if horizon-g*k >= r else min(n, horizon//k)
        result.append(dict(g=g, disabled=d0 if g <= d0 else None, batch=b, sequential=s,
                           B2=b_formula, B5=s_formula, match=(b,s)==(b_formula,s_formula)))
    return dict(K=k, r=r, n=n, H=horizon, batch=batch, sequential_pairs=sorted(seq_pairs),
                sequential_frontier=pareto(seq_pairs, (1,1)), decisions=decisions, values=result)

# Rows are named by the probe and the issue bits for its outcomes in order.
HALF, THIRD, QTR = F(1,2), F(1,3), F(1,4)
PRICES = dict(S=F(0), L=F(3,8), H=F(1))
ENDPOINTS = [F(1,8), QTR, 1-QTR, F(7,8)]


def atoms(menu):
    return [a+bits for a in menu for bits in (("0","1") if a=="S" else ("00","01","10","11"))]


def issue(atom, theta):
    if atom[0] == "S":
        return F(atom[1])
    mean = theta if atom[0] == "H" else QTR+theta/2
    return (1-mean)*int(atom[1])+mean*int(atom[2])


def coordinates(atom):
    return (issue(atom, QTR), issue(atom, 1-QTR), PRICES[atom[0]])


def solve(matrix):
    """Square rational system with last column as RHS."""
    n = len(matrix)
    for col in range(n):
        i = next((i for i in range(col,n) if matrix[i][col]), None)
        if i is None:
            return None
        matrix[col], matrix[i] = matrix[i], matrix[col]
        pivot = matrix[col][col]
        matrix[col] = [x/pivot for x in matrix[col]]
        for j in range(n):
            if j != col:
                a = matrix[j][col]
                matrix[j] = [x-a*y for x,y in zip(matrix[j],matrix[col])]
    return [row[-1] for row in matrix]


def vertices(menu, p_min, w_max, extra=False):
    # Enumerate basic mixtures in the simplex with 2 (or 3) inequalities.
    tests = [(lambda x: issue(x,QTR), p_min),
             (lambda x: -issue(x,1-QTR), -w_max)]
    if extra:
        tests.append((lambda x: issue(x,F(7,8)), QTR))
    result = {}
    for size in range(1,len(tests)+2):
        for support in combinations(atoms(menu), size):
            for active in combinations(tests,size-1):
                mat = [[F(1)]*(size+1)] + [[f(x) for x in support]+[bound] for f,bound in active]
                weights = solve(mat)
                if weights is None or min(weights) < 0:
                    continue
                mix = {x:z for x,z in zip(support,weights) if z}
                if all(sum(z*f(x) for x,z in mix.items()) >= bound for f,bound in tests):
                    score = tuple(sum(z*coordinates(x)[i] for x,z in mix.items()) for i in range(3))
                    result.setdefault(score,mix)
    rows = [dict(p=p,w=w,cost=c,mix=mix) for (p,w,c),mix in sorted(result.items())]
    return dict(vertices=rows, best=min((row["cost"] for row in rows),default=None))


def world(theta, m, k, beta, policy):
    # Score each realized last bit, then average over the actual prelude law.
    pv0 = HALF+(-1)**m*theta*(1-theta)/2
    q = joint = cost = F(0)
    for v, pv in enumerate([pv0, 1-pv0]):
        mix = policy[v]
        assert sum(mix.values()) == 1 and min(mix.values()) >= 0
        for x, weight in mix.items():
            mass = pv*weight*issue(x,theta)
            q += mass
            joint += mass*(theta/4+F(m^v,16)+beta)
            cost += pv*weight*PRICES[x[0]]
    pos = theta <= QTR
    return dict(theta=theta,m=m,k=k,beta=beta,issuance=q,error=1-q if pos else q,
                joint=joint,selective=joint/q if q else None,
                utility=HALF+(q-joint)/2 if pos else HALF,cost=cost)


def test_tag_average():
    records = []
    for a,b in product(atoms("SLH"),repeat=2):
        xs = []
        for theta in ENDPOINTS:
            rows = [world(theta,m,"L",F(1,32),[{a:F(1)},{b:F(1)}]) for m in (0,1)]
            q, j, c = (sum(y[key] for y in rows)/2 for key in ("issuance","joint","cost"))
            assert q == (issue(a,theta)+issue(b,theta))/2
            assert j == q*(theta/4+(1-theta*(1-theta))/32+F(1,32))
            assert c == (PRICES[a[0]]+PRICES[b[0]])/2
            xs.append((q,j,c))
        p, w, c = xs[1][0], xs[2][0], xs[1][2]
        assert 4*c >= 11*p-9*w-2 and 3*p-2 <= w
        assert 4*xs[3][0] == 5*w-p
        records.append(dict(v0=a,v1=b,averaged=xs))
    return records


def utility_study():
    lower = HALF+F(451,1024)*F(2,3)
    upper = HALF+F(451,1024)*F(7,9)
    cases = []
    for u in sorted({F(0), lower/2, F(25,32), lower, (lower+upper)/2, upper, (1+upper)/2, F(1)}):
        p = max(2*THIRD, (2*u-1)*F(512,451))
        expected = (11*p-5)/4 if p <= F(7,9) else None
        basic = vertices("SLH",p,THIRD)
        floor = vertices("SLH",p,THIRD,True)
        assert basic["best"] == expected and floor["best"] == (expected if p == 2*THIRD else None)
        cases.append(dict(u=u,p_min=p,base=basic,extra=floor))
    comparators = {a:vertices(a,2*THIRD,THIRD) for a in ("SLH","SH","SL")}
    assert [v["best"] for v in comparators.values()] == [F(7,12),F(2,3),None]
    policies = {}
    for p in [2*THIRD,F(13,18),F(7,9)]:
        policies[str(p)] = {"L10":F(14,3)-6*p,"H10":5*p-3,"S1":p-2*THIRD}
    policies["high_skip"] = {"S0": F(1,6),"S1": F(1,6),"H10":2*THIRD}
    rows = []
    for name,mix in policies.items():
        for t,m,k,beta in product(ENDPOINTS, (0,1), ("L","R"), (F(0),F(1,32),HALF)):
            row = world(t,m,k,beta,[mix,mix])
            assert row["error"] <= THIRD and row["cost"] <= 1
            assert row["selective"] == t/4+beta+(1-t*(1-t))/32
            assert (row["selective"] <= F(3,8)) == (beta != HALF)
            if beta != HALF and t <= QTR:
                p = F(name) if name != "high_skip" else 2*THIRD
                assert row["utility"] >= HALF+F(451,1024)*p
            rows.append(dict(policy=name,**row))
    catalog = dict(ordinary=F(1,8),guard=QTR,full=F(1))
    setup = []
    for n in range(4):
        for tests in combinations(catalog,n):
            setup.append(dict(tests=tests,cost=sum((catalog[x] for x in tests),F(0)),
                              certifies_good=bool({"guard","full"}.intersection(tests))))
    assert min(row["cost"] for row in setup if row["certifies_good"]) == QTR
    return dict(bands=ENDPOINTS,tag_tables=test_tag_average(),setup=setup,classification=comparators,
                thresholds=[lower,upper],cases=cases,policies=policies,scores=rows)


def regression():
    dfs = []
    for a in atoms("SH"):
        p,w,c = coordinates(a)
        assert w >= max(p/3,3*p-2) and p-w <= c/2
        dfs.append(dict(table=a,p=p,w=w,cost=c))
    tests = []
    for delta in [F(1,5),QTR,THIRD,F(2,5),HALF]:
        lp = vertices("SH",1-delta,delta)
        row = dict(delta=delta,lp=lp)
        if delta >= QTR:
            charge = 2-4*delta
            assert lp["best"] == charge
            mix = {"H10":charge,"S0":(1-charge)/2,"S1":(1-charge)/2}
            paths = []
            for sign,r in [("+",QTR),("-",1-QTR)]:
                q = sum(z*issue(a,r) for a,z in mix.items())
                assert (1-q if sign=="+" else q) == delta and q*r <= F(2,5)
                paths.append(dict(sign=sign,q=q,error=delta,utility=q,safe_work=q*(1-r),whole=q*r,
                                  selective=r,slack_needed=max(F(0),q*(r-F(2,5)))))
            row.update(mix=mix,support_charge=int(charge>0),outcomes=paths)
        else:
            assert lp["best"] is None
        tests.append(row)
    roc = []
    for p in [F(0),QTR,HALF,2*THIRD,1-QTR,F(4,5),F(1)]:
        z, o = min(F(1),4*p/3), max(F(0),4*p-3)
        assert p == (3*z+o)/4
        w = (z+3*o)/4
        assert w == max(p/3,3*p-2)
        roc.append(dict(p=p,w=w,accept_zero=z,accept_one=o,joint=3*w/4,
                        selective=1-QTR if w else None,min_slack=F(7,20)*w))
    variant = []
    for (sign,r,q),a in product([("+",QTR,2*THIRD),("-",1-QTR,THIRD)],(0,1)):
        cut = r+(1-r)*a/4
        assert q*cut <= F(7,24)
        variant.append(dict(sign=sign,a=a,q=q,selective=cut,whole=q*cut,safe_work=q*(1-cut)))
    return dict(tables=dfs,delta_checks=tests,roc=roc,carried=variant)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true",help="recompute and compare without writing")
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O for verification")
    assert digest(HERE/"PROTOCOL.md") == PROTOCOL
    signatures = dict(protocol=PROTOCOL,program=digest(Path(__file__)))
    print(signatures,flush=True)
    p = [parcel_study(h) for h in (4,5)]
    ds = {k:durations(k) for k in (4,5)}
    f = [frontier(4,1,3,h,ds[4]) for h in range(4,13)]+[frontier(5,2,5,20,ds[5])]
    u, d = utility_study(), regression()
    output = {"parcels":p, "frontiers":dict(service=ds,cases=f), "utility":u, "regression":d}
    for name,records in output.items():
        data = (json.dumps(dict(**signatures,results=records),default=str,separators=(",",":"))+"\n").encode()
        file = HERE/(name+".json")
        if args.check:
            assert file.read_bytes() == data, file
        else:
            file.write_bytes(data)
        print(name,len(data),sha256(data).hexdigest())
    all_g = [row for case in f for row in case["values"]]
    for case in p:
        print(case["H"],{arm:(s["total"],s["support_winners"],s["best_truth_cost_for_winner"])
                         for arm,s in case["arms"].items()})
    print("frontiers",len(all_g),"matched",sum(row["match"] for row in all_g))
    print("thresholds",*(str(u0) for u0 in u["thresholds"]))
    assert all(row["match"] for row in all_g)


if __name__ == "__main__":
    main()
