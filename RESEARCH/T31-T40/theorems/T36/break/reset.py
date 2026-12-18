"""Blind, all-safe relation tests. Bit i identifies state i. One letter per act."""
from itertools import product, permutations
from collections import Counter

def image(rows, b):
    target = 0
    while b:
        bit = b & -b
        target |= rows[bit.bit_length()-1]
        b ^= bit
    return target

def depth(n, acts):
    # Build relation of possible first resets from each diagonal node.
    edges = {}
    for start in range(1, 1<<n):
        queue, seen = [(start, start)], set()
        edges[start] = set()
        while queue:
            b, o = queue.pop()
            if (b,o) in seen:
                continue
            seen.add((b,o))
            for all_edges, dark in acts:
                c, p = image(all_edges,b), image(dark,o)
                if p:
                    queue.append((c,p))
                else:
                    edges[start].add(c)
    alive = set(edges)
    count = 0
    while True:
        nxt = {s for s in alive if edges[s] & alive}
        if nxt == alive:
            return count-1, len(nxt)
        count += 1
        alive = nxt

for n in (1,2):
    states = range(1,1<<n)
    # Dark edges override duplicate lit edges in the support/owing update.
    rows = [(p,q) for p in states for q in range(1<<n) if not q & ~p]
    acts = [tuple(zip(*a)) for a in product(rows, repeat=n)]
    for k in (1,2):
        counts = Counter(depth(n, table)[0] for table in product(acts, repeat=k))
        print('n',n,'acts',k,'max finite resets per table (-1 means all recur)',sorted(counts.items()))
        assert max(counts) <= (1<<n)-2

# For n=3, necessary coverage by ordinary successor relations if all ranks distinct.
n = 3
states = tuple(range(1, 1<<n))
orders = Counter()
for order in permutations(states):
    index = {s:i for i,s in enumerate(order)}
    if any(index[x] > index[y] for x in states for y in states if x & y == x):
        continue
    cover = set()
    for rows in product(states,repeat=n):
        post = [index[image(rows,b)] for b in order]
        if any(j < i for i,j in enumerate(post)):
            continue
        cover.add(sum(1<<i for i,j in enumerate(post) if j == i+1))
    reached = {0}
    for k in range(1,7):
        more = reached | {x|y for x in reached for y in cover}
        if 63 in more or reached == more:
            orders[k if 63 in more else 'impossible'] += 1
            break
        reached = more
print('n 3 linear extensions by necessary relation cover',dict(orders))

for n in range(1,9):
    full = (1<<n)-1
    acts = []
    for i in range(n):
        all_edges = tuple(full if j==i else (1<<i) | ((1<<j) if j>i else 0) for j in range(n))
        dark = tuple(full if j==i else 0 for j in range(n))
        acts.append((all_edges,dark))
    got = depth(n,acts)
    assert got == (full-1,0)
    print('counter n',n,'max finite resets, recurring starts',got)
# Search exact n=3 binary sharpness up to renaming states and swapping actions.
from itertools import combinations
pairs = set()
for order in permutations(states):
    index = {s:i for i,s in enumerate(order)}
    if not index[1] < index[2] < index[4]:
        continue
    if any(index[x] > index[y] for x in states for y in states if x & y == x):
        continue
    relations = {}
    for rows in product(states,repeat=3):
        post = [index[image(rows,b)] for b in order]
        if all(i<=j for i,j in enumerate(post)):
            relations[rows] = sum(1<<i for i,j in enumerate(post) if j == i+1)
    for a,b in combinations(relations,2):
        if relations[a] | relations[b] == 63:
            pairs.add((a,b))

def patterns(a):
    return [d for d in product(*[[q for q in range(8) if not q&~x] for x in a])
            if all(image(d,s) for s in states if image(a,s)==s)]
count = 0
found = None
for a,b in sorted(pairs):
    for da,db in product(patterns(a),patterns(b)):
        count += 1
        if depth(3, [(a,da),(b,db)]) == (6,0):
            found = (a,da,b,db)
            break
    if found:
        break
print('n 3 binary candidate relation pairs',len(pairs),'checked labelings',count,'sharp witness',found)
