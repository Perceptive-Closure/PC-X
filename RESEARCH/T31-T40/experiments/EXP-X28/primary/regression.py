"""Exact development-only benchmark for D.12–D.14 and guarded U.G3."""
from fractions import Fraction as Q
from itertools import combinations, product
import json


def solve(matrix):
    n = len(matrix)
    for j in range(n):
        pivot = next((i for i in range(j, n) if matrix[i][j]), None)
        if pivot is None:
            return
        matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
        matrix[j] = [v / matrix[j][j] for v in matrix[j]]
        for i in range(n):
            if i != j:
                matrix[i] = [x - matrix[i][j]*y for x, y in zip(matrix[i], matrix[j])]
    return [row[-1] for row in matrix]


def primitive(menu):
    # A pure matched-pair test = option, decision on zero, decision on one.
    means = {"high": (Q(1, 4), Q(3, 4), Q(1)), "low": (Q(3, 8), Q(5, 8), Q(3, 8)),
             "direct": (Q(0), Q(1), Q(1, 2))}
    yield "skip:0", Q(0), Q(0), Q(0)
    yield "skip:1", Q(1), Q(1), Q(0)
    for kind in menu:
        p, q, cost = means[kind]
        for a, b in product((0, 1), repeat=2):
            yield f"{kind}:{a}{b}", a*(1-p) + b*p, a*(1-q) + b*q, cost


def optimize(menu, delta):
    rules = list(primitive(menu))
    # Simplex cut by two affine error bounds. A vertex has at most three
    # nonzero coordinates. Enumerate all supports and all binding subsets.
    best, witness, feasible = None, None, 0
    for width in (1, 2, 3):
        for support in combinations(rules, width):
            for active in combinations([1, 2], width - 1):
                matrix = [[Q(1)] * (width + 1)]
                for gate in active:
                    matrix.append([rule[gate] for rule in support] + [1-delta if gate == 1 else delta])
                x = solve(matrix)
                if x is None or min(x) < 0:
                    continue
                yes, no, price = (sum(a * r[j] for a, r in zip(x, support)) for j in (1, 2, 3))
                if yes < 1-delta or no > delta:
                    continue
                feasible += 1
                if best is None or price < best:
                    best = price
                    witness = {r[0]: p for r, p in zip(support, x) if p}
    return dict(optimum=best, witness=witness, feasible_bases=feasible)


def one_read():
    pure = list(primitive(["high"]))
    for _, p, q, paid in pure:
        assert q >= max(p/3, 3*p-2)
        assert p-q <= paid/2
    frontier = []
    for i in range(49):
        p = Q(i, 48)
        a, b = min(1, 4*p/3), max(0, 4*p-3)
        assert Q(3, 4)*a + Q(1, 4)*b == p
        q = Q(1, 4)*a + Q(3, 4)*b
        assert q == max(p/3, 3*p-2)
        joint = Q(3, 4)*q
        slack = joint - Q(2, 5)*q
        assert slack == Q(7, 20)*q
        frontier.append(dict(q_positive=p, q_negative=q, whole_negative=joint,
                             selective_negative=joint/q if q else None, required_slack=slack))
    costs = []
    for i in range(25):
        d = Q(i, 48)
        result = optimize(["high"], d)
        assert result["optimum"] == (None if d < Q(1, 4) else 2-4*d)
        if result["optimum"] is not None:
            h = result["optimum"]
            yes, no = (h*r + (1-h)/2 for r in (Q(3, 4), Q(1, 4)))
            assert (yes, no) == (1-d, d)
            assert max(yes/4, 3*no/4) <= Q(2, 5)
        costs.append(dict(delta=d, **result))
    assert optimize([], Q(1, 3))["optimum"] is None
    q1, q2 = Q(2, 3), Q(1, 3)
    assert q1*(1-Q(7, 16)) == Q(3, 8)
    assert max(q1*Q(7, 16), q2*Q(13, 16)) == Q(7, 24)
    # A finite prelude threshold example. A dry signal with parameter approaching
    # the cutoff controls the discrepancy of every H-call strategy by H*epsilon.
    continuity = []
    for h in (1, 2, 4, 8):
        for i in (10, 100, 1000):
            boundary, negative = Q(2, 5), Q(2, 5) + Q(1, i)
            gap = (1-boundary)**h - (1-negative)**h
            assert 0 < gap <= Q(h, i)
            continuity.append(dict(h=h, n=i, gap=gap, coupling_cap=Q(h, i)))
    return dict(pure=pure, frontier=frontier, error_cost=costs,
                strategic=dict(positive_safe=Q(3, 8), whole_cap=Q(7, 24)),
                continuity=continuity)


def guarded():
    menus = (["low"], ["high"], ["low", "high"], ["low", "high", "direct"])
    optima = {"-".join(menu): optimize(menu, Q(1, 3)) for menu in menus}
    assert [v["optimum"] for v in optima.values()] == [None, Q(2, 3), Q(7, 12), Q(1, 6)]
    assert Q(2, 3)*Q(3, 8) + Q(1, 3) == Q(7, 12)
    checks = []
    for i in [*range(8, 17), *range(48, 57)]:
        t = Q(i, 64)
        positive = t < Q(1, 2)
        q = Q(2, 3)*(Q(3, 4)-t/2) + Q(1, 3)*(1-t)
        assert q == Q(5, 6)-2*t/3 == Q(2, 3)*(1-t) + Q(1, 6)
        assert q >= Q(1, 4)
        assert (1-q if positive else q) <= Q(1, 3)
        for a, beta in product((0, 1), (Q(0), Q(1, 64), Q(1, 32))):
            cut = t/4 + Q(a, 16) + beta
            assert Q(1, 32) <= cut <= Q(5, 16) < Q(3, 8)
            assert t/4 + Q(a, 16) + Q(1, 2) > Q(3, 8)
            assert not positive or cut <= Q(5, 32)
            utility = Q(1, 2) + positive*q*(1-cut)/2
            assert utility >= (Q(25, 32) if positive else Q(1, 2))
            direct_q = Q(2, 3) if positive else Q(1, 3)
            assert not positive or Q(1, 2)+direct_q*(1-cut)/2 >= Q(25, 32)
            checks.append(dict(theta=t, proposal=a, surcharge=beta, issue=q, joint=q*cut,
                               conditional=cut, utility=utility))
    return dict(classification=optima, after_additional_constraints=Q(7, 12),
                guard_setup=Q(1, 4), hard_cap=1, rows=checks)


def feedback_live():
    # Minimal feedback-live / suppressed subproblem from X16, two all-YES jobs.
    cases = []
    for receipt in (False, True):
        classes = {0: (0,), 1: (1,)} if receipt else {None: (0, 1)}
        feasible = []
        for policy in product((0, 1), repeat=len(classes)):
            if all(all(command == hidden for hidden in states)
                   for command, states in zip(policy, classes.values())):
                feasible.append(policy)
        assert len(feasible) == int(receipt)
        cases.append(dict(receipt=receipt, pure_target=0, online_target=0 if feasible else None,
                          successful_policies=feasible))
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    print(json.dumps(dict(D=one_read(), U=guarded(), X16_fragment=feedback_live()),
                     sort_keys=True, default=str, separators=(",", ":")))
