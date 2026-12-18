"""Regression 3. All values rational. No external solver, sampling or X28 enrollment."""
from fractions import Fraction as Q
from itertools import combinations, product
import json

A, B, E = Q(1,4), Q(3,4), Q(1,3)
HALF = Q(1,2)
FEES = {"skip":Q(), "low":Q(3,8), "high":Q(1), "direct":HALF}


def tests(menu):
    """All deterministic one-record tests. Store issuance at the matched endpoints and cost."""
    for action in menu:
        if action == "skip":
            for u in (0,1):
                yield ("skip"+str(u), Q(u), Q(u), Q())
            continue
        for zero, one in product([0,1], repeat=2):
            means = {"high":(A,B), "low":(Q(3,8),Q(5,8)), "direct":(Q(0),Q(1))}[action]
            q = [(1-x)*zero + x*one for x in means]
            yield (action+str(zero)+str(one), q[0], q[1], FEES[action])


def solve(mat):
    """Gauss-Jordan elimination of a square augmented system over Q."""
    for i in range(len(mat)):
        pivot = next((j for j in range(i,len(mat)) if mat[j][i]), None)
        if pivot is None:
            return None
        mat[i], mat[pivot] = mat[pivot], mat[i]
        entry = mat[i][i]
        mat[i] = [q/entry for q in mat[i]]
        for j in range(len(mat)):
            if j != i:
                mat[j] = [v-mat[j][i]*b for v,b in zip(mat[j],mat[i])]
    return [r[-1] for r in mat]


def vertices(menu, error):
    """At a vertex positive support is <= 3 (normalization + two possible active errors)."""
    rows = list(tests(menu))
    for k in range(1,4):
        for part in combinations(rows,k):
            for active in combinations([1,2], k-1):
                mat = [[Q(1)]*(k+1)]
                for t in active:
                    mat.append([r[t] for r in part] + [1-error if t == 1 else error])
                x = solve(mat)
                if x is None or min(x) <= 0:
                    continue
                u,v,c = [sum(q*r[i] for q,r in zip(x,part)) for i in (1,2,3)]
                if u >= 1-error and v <= error:
                    yield c, u, v, {r[0]:q for q,r in zip(x,part)}


def optimum(menu, error):
    ok = list(vertices(menu.split(), error))
    if not ok:
        return None
    best = min(ok, key=lambda row:row[0])
    return dict(cost=best[0], approvals=best[1:3], lottery=best[3], vertex_certificates=len(ok))


def envelope(q):
    return max(q/3, 3*q-2)


def base():
    menu = "skip high"
    laws = list(tests(menu.split()))
    assert len(laws) == 6
    assert all(v >= envelope(u) for _,u,v,_ in laws)
    frontier = []
    for i in range(49):
        u = Q(i,48)
        z = min(1,u/B)
        o = max(0,(u-B)/A)
        v = A*z+B*o
        assert B*z+A*o == u and v == envelope(u)
        joint = B*v
        assert joint - Q(2,5)*v == Q(7,20)*envelope(u)
        frontier.append(dict(qplus=u, qminus=v, accept_zero=z, accept_one=o,
                             whole_plus=A*u, whole_minus=joint, selective_plus=A if u else None,
                             selective_minus=B if v else None,
                             whole_ok=max(A*u,joint)<=Q(2,5), negative_slack=joint-Q(2,5)*v))
    assert optimum(menu,Q(11,48)) is None
    prices = []
    for i in range(12,25):
        d = Q(i,48)
        price = optimum(menu,d)["cost"]
        issue = (price*B+(1-price)*HALF,price*A+(1-price)*HALF)
        assert price == 2-4*d and issue == (1-d,d)
        assert max(A*issue[0],B*issue[1]) <= Q(2,5)
        prices.append(dict(error=d, paid=price, positive_work=issue[0], whole=[A*issue[0], B*issue[1]]))
    strategic = []
    for a,b in product(range(2), repeat=2):
        pos,neg = A+(1-A)*a/4, B+(1-B)*b/4
        whole = [(1-E)*pos, E*neg]
        useful = (1-E)*(1-pos)
        assert max(whole) <= Q(7,24) and useful >= Q(3,8) and neg > HALF
        strategic.append(dict(proposals=(a,b), selected=(pos,neg), whole=whole, safe_positive=useful))
    # All dry histories retain an overlapping support. Positive exposure forces negative exposure.
    assert max(x["whole"][0] for x in strategic) == Q(7,24)
    assert max(x["whole"][1] for x in strategic) == Q(13,48)
    return dict(deterministic=laws, frontier=frontier, prices=prices, strategic=strategic)


def cuts(theta, beta, m, n=3):
    """Explicitly propagate the carried prelude through all words, with fixed actual parameters."""
    p = HALF + (-1)**m * theta*(1-theta)/2
    law = {}
    for word in product(range(2), repeat=n):
        v, w = 0, Q(1)
        for x in word:
            w *= p if x == v else (1-p)
            v = x
        law[word] = (w, theta/4 + Q(m ^ v,16) + beta)
    assert sum(w for w,c in law.values()) == 1
    return law


def guarded():
    menus = {
        "skip":None, "low skip":None, "high skip":Q(2,3),
        "low high skip":Q(7,12), "low high direct skip":Q(1,6),
    }
    lp = {menu:optimum(menu,E) for menu in menus}
    for menu, expected in menus.items():
        assert (lp[menu] and lp[menu]["cost"]) == expected
    worlds = 0
    reported = []
    for theta in [Q(i,64) for i in [*range(8,17), *range(48,57)]]:
        pos = theta <= A
        low0, high0 = B-theta/2, 1-theta
        q = 2*low0/3 + high0/3
        direct = 2*HALF/3 + Q(int(pos),3)
        assert q == 2*high0/3 + HALF/3 == Q(5,6)-2*theta/3
        for exposure in (q,direct):
            assert exposure >= A and (1-exposure if pos else exposure) <= E
        for beta,m,k in product([Q(0),Q(1,64),Q(1,32)],range(2),"LR"):
            law = cuts(theta,beta,m)
            nominal = cuts(theta,Q(0),m)
            selected = sum(w*c for w,c in law.values())
            base_selected = sum(w*c for w,c in nominal.values())
            assert 0 < selected <= max(c for w,c in law.values()) <= (Q(5,32) if pos else Q(5,16))
            assert selected < Q(3,8)
            for exposure in (q,direct):
                assert exposure*(selected-base_selected) == beta*exposure
                u = HALF + HALF*pos*exposure*(1-selected)
                assert u >= (Q(25,32) if pos else HALF)
            bad = cuts(theta,HALF,m)
            assert min(c for w,c in bad.values()) > HALF
            worlds += 1
            if m == 1 and k == "L" and beta == Q(1,32):
                reported.append(dict(theta=theta, issue=q, selected=selected, joint=q*selected,
                                     utility=HALF+HALF*pos*q*(1-selected)))
    for m in range(2):
        assert [w for w,r in cuts(A,0,m).values()] == [w for w,r in cuts(B,0,m).values()]
    # Installation verification is separate from the per-run LP.
    checks = [(Q(1,8), False),(Q(1,4), True),(Q(1), True)]
    setup = min(sum(x for x,ok in c) for n in (1,2,3) for c in combinations(checks,n) if any(ok for x,ok in c))
    assert setup == A
    return dict(classification=lp, good_setup=setup, good_worlds=worlds, paired_bad_worlds=worlds,
                words_per_world=8, sample_grid_m1_L_beta_1_32=reported)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    print(json.dumps(dict(one_read=base(), guarded=guarded()), default=str, sort_keys=True, indent=2))
