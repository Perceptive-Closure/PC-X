"""Check C1 and the finite-poset step P3 without changing the blind lock."""
from itertools import combinations, product
import runpy
from pathlib import Path

root = Path(__file__).resolve().parent
case = runpy.run_path(str(root / "enumerate_t33.py"))
W, Q, worst = (case[k] for k in ("W", "Q", "worst"))
uni = case["uniform"]
minimal = [s for s in uni if not any(set(t) < set(s) for t in uni)]
assert len(uni) == 14 and len(minimal) == 8
for n in range(1, 5):
    values = [worst(subset, Q) for subset in combinations(W, n)]
    assert set(values) == {(n-1).bit_length()}
    print("C1 size", n, "values", values)

# 0 absent, 1 loser, 2 winner. No assumption of closure of domain.
count = 0
for assignment in product(range(3), repeat=8):
    D = [j for j, a in enumerate(assignment) if a]
    win = {j for j in D if assignment[j] == 2}
    lose = set(D) - win
    minimal = [x for x in win if all(x == y or x & y != y for y in win)]
    least = [x for x in win if all(x & y == x for y in win)]
    assert bool(least) == (len(minimal) == 1)
    upward = all(x & y != x for x in win for y in lose)
    assert upward == (win == {z for z in D if any(x & z == x for x in minimal)})
    maximal = [x for x in lose if all(x == y or x & y != x for y in lose)]
    hits = {z for z in D if all(z & (7 ^ x) for x in maximal)}
    assert upward == (hits == win)
    count += 1
print("P2-P3 assignments", count)
