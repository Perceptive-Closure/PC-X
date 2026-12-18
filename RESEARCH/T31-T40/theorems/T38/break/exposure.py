"""Cross-check T38 proof sections 6 and 7 by enumerating allocation vectors."""
from itertools import product
import json

events = {}
for u in product(range(3), repeat=3):
    for q in range(min(3, sum(u)) + 1):
        events[u, q] = [x for x in product(*(range(v+1) for v in u)) if sum(x)==q]

groups = [tuple(i for i,m in enumerate(bits) if m) for bits in product([0,1], repeat=3)]
def dose(x, g):
    return sum(x[i] for i in g)

def upper(event, g):
    u, q = event
    return min(q, dose(u, g))

checked = 0
for a, b in product(events, repeat=2):
    paths = list(product(events[a], events[b]))
    for g in groups:
        partial = max(dose(x, g) for x, y in paths)
        full = max(dose(x, g) + dose(y, g) for x, y in paths)
        if partial != upper(a, g) or full != upper(a, g)+upper(b, g):
            raise AssertionError((a, b, g, partial, full))
        checked += 2

# Two fixed modes, two unit events and a single tested recipient.
# The only allowed sequences are A,B and B,A. Independent mode changes
# or an unjustified product after pooling those two modes admits A,A.
A, B = (1,0), (0,1)
paths = [(A,B), (B,A)]
fixed = max(x[0]+y[0] for x,y in paths)
pooled = sum(max(x[i][0] for x in paths) for i in range(2))
assert (fixed,pooled)==(1,2)
print(json.dumps(dict(events=len(events),pairs=len(events)**2,
    groups=len(groups),rows_checked=checked,allowed=paths,fixed=fixed,
    pooled=pooled), sort_keys=True))
