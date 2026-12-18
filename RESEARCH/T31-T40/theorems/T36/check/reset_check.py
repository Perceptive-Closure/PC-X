"""Independent finite checks of T36 R. Python 3.10+, no dependencies."""
from collections import Counter
from itertools import product
from pathlib import Path
from hashlib import sha256

def step(rows, pair, action):
    """Track both already-served and unserved histories when they merge."""
    reached = {(dst, was_served or hit)
               for state, was_served in pair
               for dst, hit in rows[state, action]}
    reset = all(served for _, served in reached)
    if reset:
        reached = {(dst, False) for dst, _ in reached}
    return frozenset(reached), int(reset)


def exhaustive():
    # For blind control, a successful infinite word exists exactly when
    # some reachable directed cycle contains a reset. Enumerate simple paths.
    states = range(2)
    actions = range(2)
    events = list(product(states, (False, True)))
    choices = [tuple(e for j, e in enumerate(events) if (mask >> j) & 1)
               for mask in range(1, 1 << len(events))]
    starts = [frozenset((s, False) for s in states if (mask >> s) & 1)
              for mask in range(1, 4)]
    results = Counter()
    for table in product(choices, repeat=4):
        rows = dict(zip(product(states, actions), table))
        edges = {}

        def search(pair, past, count):
            if pair in past:
                return float('inf') if count > past[pair] else count
            if pair not in edges:
                edges[pair] = [step(rows, pair, a) for a in actions]
            past[pair] = count
            best = count
            for child, gain in edges[pair]:
                best = max(best, search(child, past, count+gain))
                if best == float('inf'):
                    break
            del past[pair]
            return best

        for start in starts:
            results[search(start, {}, 0)] += 1
    assert set(results) == {0, 1, 2, float('inf')}
    assert sum(results.values()) == 3 * 15**4
    print("Two-state games by maximum guaranteed resets", sorted(results.items()))


def counter(n):
    states = range(n)
    rows = {(s, a): tuple((t, s != a) for t in states
                          if s == a or t == a or (s > a and t == s))
            for s, a in product(states, repeat=2)}
    full = (1 << n) - 1
    values = {}
    for mask in range(full, 0, -1):
        start = {(s, False) for s in states if mask & (1 << s)}
        outcomes = []
        for a in states:
            reached, gain = step(rows, start, a)
            owed = sum(1 << s for s, served in reached if not served)
            if not gain:
                assert owed == full and (1 << a) & mask
                # All states have a silent witness. Existing served histories
                # cannot remove those witnesses on any following command.
                outcomes.append(0)
            else:
                assert owed > mask
                outcomes.append(1 + values[owed])
        values[mask] = max(outcomes)
        assert values[mask] == full - mask
    print("n, maximum from singleton zero", n, values[1])


if __name__ == "__main__":
    lock = Path(__file__).with_name("FIRST.md")
    assert sha256(lock.read_bytes()).hexdigest() == lock.with_suffix(".sha256").read_text().split()[0]
    exhaustive()
    for size in range(1, 11):
        counter(size)
