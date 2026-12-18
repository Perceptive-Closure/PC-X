"""Author checks of T40. Python 3, standard library. No external inputs."""
from functools import lru_cache
from itertools import combinations, product

INF = float("inf")


def subsets(items):
    for k in range(len(items)+1):
        yield from combinations(items, k)


def bit(x, row):
    return (x & row).bit_count() & 1


def split(states, key):
    groups = {}
    for x, e in states:
        groups.setdefault(key(x, e), []).append((x, e))
    return [tuple(v) for v in groups.values()]


def public(states, menu, p, post, slots, receipts, good, fixed=False):
    """Minimize actual path expense over observation trees.
    Each world x,e retains its pair throughout. 'good' is a bitset of
    allowed terminal commands. Reads are pure and cost positive prices.
    """
    assert states and all(c > 0 for _, c in menu)

    def partition(B, row):
        return split(B, lambda x, _: bit(x, row))

    @lru_cache(None)
    def finish(B, left):
        yes = -1
        for x, e in B:
            yes &= good(x, e)
        if yes:
            return 0
        if left == 0:
            return INF
        best = INF
        for row, c in post[e]:
            parts = partition(B, row)
            if len(parts) > 1:
                best = min(best, c + max(finish(C, left-1) for C in parts))
        return best

    def work(B):
        parts = split(B, lambda x, e: (e, bit(x, receipts[e])))
        return max(finish(C, slots[C[0][1]]) for C in parts)

    @lru_cache(None)
    def choose(B, left):
        best = work(B)
        if left and best:
            for row, c in menu:
                parts = partition(B, row)
                if len(parts) > 1:
                    best = min(best, c + max(choose(C, left-1) for C in parts))
        return best

    if not fixed:
        return choose(states, p)
    best = INF
    for suite in subsets(menu):
        if len(suite) <= p:
            groups = split(states, lambda x, _: tuple(bit(x, row) for row, _ in suite))
            best = min(best, sum(c for _, c in suite) + max(map(work, groups)))
    return best


def in_span(L, rows):
    space = {0}
    for row in rows:
        space |= {v ^ row for v in space}
    return all(x in space for x in L)


def span_price(menu, p, post, slots, receipts, targets):
    def late(P, e):
        return min((sum(c for _, c in Q)
                    for Q in subsets(post[e])
                    if len(Q) <= slots[e] and in_span(
                        targets[e], [receipts[e]] + [r for r, _ in P+Q])),
                   default=INF)
    return min(sum(c for _, c in P) + max(late(P, e) for e in range(len(post)))
               for P in subsets(menu) if len(P) <= p)


def full_support():
    runs = 0
    states = tuple(product(range(4), range(2)))
    post = (((1, 2), (3, 1)), ((2, 1), (3, 2)))
    for menu in subsets(((1, 1), (2, 2), (3, 2))):
        for receipts in product(range(4), repeat=2):
            for targets in product(((), (1,), (3,), (1, 2)), repeat=2):
                runs += 1
                p = runs % 3
                slots = (1, 1)
                def good(x, e):
                    return 1 << sum(bit(x, row) << i for i, row in enumerate(targets[e]))
                t = public(states, menu, p, post, slots, receipts, good)
                assert t == span_price(menu, p, post, slots, receipts, targets)
    print("R1 matrix comparisons", runs)


def graphs():
    runs = 0
    for edges in subsets(tuple(combinations(range(4), 2))):
        if not edges:
            continue
        n = len(edges)
        menu = tuple((1 << i, 1) for i in range(4))
        post = (menu,) * n
        targets = tuple((1 << i | 1 << j,) for i, j in edges)
        points = {i for e in edges for i in e}
        tau = min(len(P) for P in subsets(tuple(points))
                  if all(set(e).intersection(P) for e in edges))
        for r, expected in enumerate((len(points), tau+1, 2)):
            assert span_price(menu, 4, post, (r,)*n, (0,)*n, targets) == expected
        assert span_price(menu, tau-1, post, (1,)*n, (0,)*n, targets) == INF
        assert span_price(menu, 0, post, (1,)*n,
                          tuple(1 << i for i, _ in edges), targets) == 1
        runs += 1
    print("R1 four-vertex nonempty graphs", runs)


def integrated():
    runs = 0
    for n in (1, 2, 3):
        states = tuple(product(range(1 << (2*n)), range(n)))
        menu = tuple((1 << i, 1) for i in range(2*n))
        post = (menu,)*n
        zero = (0,)*n
        rich = tuple(1 << i for i in range(n))
        for omit in ("none", "route", "right", "harm"):
            # Release mode 2 = A, 3 = B. The gate checks eligibility before release.
            def good(x, e):
                k, z = bit(x, 1 << e), bit(x, 1 << (e+n))
                return sum(1 << (4*a+s) for a, s in product(range(2), range(4))
                           if (omit == "route" or a == k)
                           and (omit == "right" or s in (2, z))
                           and (omit == "harm" or s in (3, z)))
            def play(p, r, receipt):
                return public(states, menu, p, post, (r,)*n, receipt, good)
            basic = play(n, 1, zero)
            assert basic == (n+1 if omit == "none" else 1)
            if omit == "none":
                assert play(n-1, 1, zero) == INF
                assert play(0, 2, zero) == 2
                assert play(2*n, 0, zero) == 2*n
                assisted = play(0, 1, rich)
                assert assisted == 1
                for tariff in (0, n-1, n, n+1):
                    assert 4+min(basic, tariff+assisted) == 5+min(n, tariff)
            runs += 1
    print("Integrated command-mask comparisons", runs)


def pair(m, states, goal, count, menu=None):
    menu = menu if menu is not None else tuple((1 << i, 1) for i in range(m))
    args = (states, menu, m, ((),)*count, (0,)*count, (0,)*count,
            lambda x, e: 1 << goal(x, e))
    return public(*args), public(*args, fixed=True)


def correlated():
    states = tuple((x, x) for x in range(2))
    assert pair(1, states, lambda x, e: x, 2) == (0, 0)
    assert span_price(((1, 1),), 1, ((), ()), (0, 0), (0, 0), ((1,), (1,))) == 1
    # The cells fix x_0 differently, while only x_1 is measured.
    states = tuple((x, x & 1) for x in range(4))
    assert pair(1, states, lambda x, e: x >> 1, 2, ((2, 1),)) == (1, 1)
    for r in (1, 2):
        n = 1 << r
        states = tuple((x, x % n) for x in range(1 << (n+r)))
        price = pair(n+r, states, lambda x, e: bit(x, 1 << (r+e)), n)
        assert price == (r+1, n)
        print("R2 address", r, price)


def tree_family():
    for d in (1, 2, 3):
        n = 2**d-1
        # Zero-based heap, left child 2*i+1, right child 2*i+2.
        states = []
        for x in range(1 << n):
            e = 0
            for _ in range(d):
                states.append((x, e))
                e = 2*e + 1 + bit(x, 1 << e)
        price = pair(n, tuple(states), lambda x, e: bit(x, 1 << e), n)
        assert price == (d, n)
        print("R3 depth", d, "support size", len(states), "prices", price)


if __name__ == "__main__":
    full_support()
    graphs()
    integrated()
    correlated()
    tree_family()
