"""Run with Python 3.10+. Two starts, one signal, outputs are physical events."""
from collections import deque
from itertools import product
from fractions import Fraction
import json

def analyze(table, k):
    def step(pair, letter):
        return tuple(zip(*(table[2*s + letter] for s in pair)))
    root = (0, 1)
    graph = {}
    todo = [root]
    while todo:
        p = todo.pop()
        if p not in graph:
            graph[p] = [step(p, a) for a in (0, 1)]
            todo.extend(dst for dst, _ in graph[p])
    paths = {p: {p} | {q for q, _ in edges} for p, edges in graph.items()}
    for via in graph:
        for p in graph:
            if via in paths[p]:
                paths[p].update(paths[via])
    recurring = any(all(any(r[i] and p in paths[q]
                           for z in paths[p] for q, r in graph[z])
                        for i in (0,1)) for p in graph)
    # Shortest word guaranteeing k events in each possible start.
    initial = (root, (0, 0))
    queue = deque([(initial, "")])
    seen = {initial}
    while queue:
        (p, totals), word = queue.popleft()
        if totals == (k, k):
            return recurring, word
        for a, (q, hits) in enumerate(graph[p]):
            nxt = (q, tuple(min(k, x+y) for x, y in zip(totals, hits)))
            if nxt not in seen:
                queue.append((nxt, word + str(a)))
                seen.add(nxt)
    return recurring, None

counts = {"recurring": 0, "four_only": 0, "under_four": 0}
for table in product(tuple(product(range(2), repeat=2)), repeat=4):
    recurring, word = analyze(table, 4)
    assert not recurring or word
    counts["recurring" if recurring else "four_only" if word else "under_four"] += 1
assert counts["four_only"] == 0 and sum(counts.values()) == 256
witness = ((0,1),(2,0), (1,0),(1,1), (2,0),(2,0))
recurring, word = analyze(witness, 8)
assert not recurring and word == "0"*8+"1"*8
runs = []
for start in (0,1):
    s, events = start, ""
    for a in word:
        s, hit = witness[2*s + int(a)]
        events += str(hit)
    runs.append(dict(initial=start, output=events, last=s))
print(json.dumps(dict(two_state=counts, table=witness, actions=word, observation="."*len(word),
                      runs=runs, recurring=recurring, cost=0, slots=len(word)), indent=2))
for n in [1, 4, 16, 128]:
    tail = Fraction(1)
    for t in range(1,n+1):
        tail *= 1 - Fraction(1,t+1)
    assert tail == Fraction(1,n+1)
    print(f"n={n} harmonic survival={tail} blind commit failure={Fraction(1,2**n)}")
