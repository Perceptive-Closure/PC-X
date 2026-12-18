"""G0 T35. Exact binary tables and deterministic route policies, stdlib only."""
from itertools import product

policies = list(product(range(2), repeat=2))


def wins(read, need):
    return [p for p in policies if all(p[x] == y for x, y in zip(read, need))]


def search(n):
    vectors = list(product(range(2), repeat=n))
    total = fresh = either = both = 0
    first = None
    for a, x, b, y in product(vectors, repeat=4):
        total += 1
        if not wins(a, x) or not wins(b, y):
            continue
        fresh += 1
        ab, ba = not wins(a, y), not wins(b, x)
        either += ab or ba
        both += ab and ba
        if first is None and ab and ba:
            first = ((a, x), (b, y))
    print(f"{n=}: {total=} {fresh=} {either=} {both=}")
    return first


def check(tables):
    for schedule in ("AAA", "BBB", "AAB", "BBA", "ABA", "BAB"):
        read = tables[schedule[1] == "B"][0]
        need = tables[schedule[2] == "B"][1]
        print(schedule, "read", read, "need", need, "winning maps", wins(read, need))
        assert bool(wins(read, need)) == (schedule[1] == schedule[2])
        for p in policies:
            for w, (x, y) in enumerate(zip(read, need)):
                d = p[x]
                # Version at start of each slot is public. Harm iff wrong port.
                history = (schedule[0], "reserve", "ok", schedule[1], "load",
                           x, schedule[2], d, "delivered" if d == y else "harm")
                print(" policy", p, "world", w, "trace", history, "debits", (1, 1, 1))
                if d != y:
                    break  # one fixed adverse world per losing policy
            else:
                assert p in wins(read, need)


if __name__ == "__main__":
    witnesses = [search(n) for n in range(1, 4)]
    assert witnesses == [None, None, (((0, 0, 1), (0, 0, 1)), ((0, 1, 0), (0, 1, 0)))]
    check(witnesses[-1])
