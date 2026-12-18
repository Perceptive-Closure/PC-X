"""P5 compactness stress test. Pure rational chance and rational tail bounds."""
from fractions import Fraction as F

h = l = F(1)
lo, hi = F(0), F(1)
last = F(1)
for t in range(129):
    r = l / (h + l)
    h2, l2 = (h+l)/2, h/2
    s = l2 / (h2+l2)
    left, right = sorted((r, s))
    b = max(h*right, l*(1-left))
    lo = max(lo, 1-b/l)
    hi = min(hi, b/h)
    assert 0 < b <= last and lo <= left < right <= hi
    if t in [0, 1, 2, 4, 16, 128]:
        print(f"H={t+1} b={b} rational feasible p in [{lo},{hi}]")
    h, l, last = h2, l2, b
