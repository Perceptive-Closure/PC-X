"""Post-lock attack on the T32.2 equalities criterion. Stdlib, Python 3.10+."""
from itertools import combinations, product
from collections import Counter
from hashlib import sha256
import json

BITS = (0, 1)
ASSIGN = list(product(BITS, repeat=6))
EDGES = list(combinations(range(6), 2))
ALL = (1 << len(ASSIGN)) - 1


def lowbits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def tie_set():
    pair_ok = [sum(1 << i for i, u in enumerate(ASSIGN) if u[l] == u[r])
               for l, r in EDGES]
    dp = [ALL]
    for j in range(1, 1 << len(EDGES)):
        bit = j & -j
        dp.append(dp[j ^ bit] & pair_ok[bit.bit_length()-1])
    return dp


def cell(r, menu):
    # x0,x1 are pre-intake. The other four vertices represent (world, intake).
    first_visible, show0, show1 = menu
    if r < 2:
        return ('start', r if first_visible else '*')
    c, a = divmod(r-2, 2)
    return ('later', c if first_visible else '*', a,
            c if (show0, show1)[a] else '*')


def ties(menu):
    return sum(1 << i for i, (x, y) in enumerate(EDGES)
               if cell(x, menu) == cell(y, menu))


def actual(G, menu):
    # Directly assign one command to each public history.
    records = [cell(j, menu) for j in range(6)]
    keys = tuple(dict.fromkeys(records))
    for answers in product(BITS, repeat=len(keys)):
        p = dict(zip(keys, answers))
        for c in BITS:
            a = p[records[c]]
            d = p[records[2+2*c+a]]
            if not (G[2*c+a] >> d) & 1:
                break
        else:
            return True
    return False


def valid_assignment(G, u, guard):
    for c in BITS:
        if not G[2*c+u[c]]:
            return False
        for a in BITS:
            j = 2*c+a
            if (not guard or u[c] == a) and not G[j] & (1 << u[2+j]):
                return False
    return True


def check():
    dp = tie_set()
    menus = list(product(BITS, repeat=3))
    patterns = [ties(m) for m in menus]
    singles = [ties(m) for m in menus if sum(m) == 1]
    summary = Counter()
    example = {}
    digest = sha256()
    for G in product(range(4), repeat=4):
        phys = sum(1 << i for i, u in enumerate(ASSIGN) if valid_assignment(G,u,True))
        over = sum(1 << i for i, u in enumerate(ASSIGN) if valid_assignment(G,u,False))
        # An arbitrary subgraph need not itself be a public equality relation.
        mins = [j for j, sat in enumerate(dp)
                if not sat & phys and all(dp[j ^ bit] & phys for bit in lowbits(j))]
        summary['games'] += 1
        summary['equality_subsets'] += len(dp)
        summary['minimal_sets'] += len(mins)
        summary['games_with_empty_obstruction'] += int(0 in mins)
        digest.update(bytes(G))
        digest.update(len(mins).to_bytes(2,'little'))
        for j in mins:
            digest.update(j.to_bytes(2,'little'))
        for menu, E in zip(menus,patterns):
            summary['menu_instances'] += 1
            win = actual(G,menu)
            summary['wins'] += int(win)
            common = bool(phys & dp[E])
            obstruction_free = not any(j & E == j for j in mins)
            hit = all(any(on and j & ~s for on, s in zip(reversed(menu),singles))
                      for j in mins if j & patterns[0] == j)
            if not (win == common == obstruction_free == hit):
                raise ValueError((G,menu,win,common,obstruction_free,hit))
            if win and not (over & dp[E]):
                summary['false_losses_without_guard'] += 1
                example.setdefault('without_guard',dict(G=G,menu=menu))
            initial_only = any(phys & (1 << i)
                               for i, u in enumerate(ASSIGN) if menu[0] or u[0]==u[1])
            if initial_only and not win:
                summary['false_wins_initial_only'] += 1
                example.setdefault('initial_only',dict(G=G,menu=menu))
    return dict(summary=summary, examples=example, minimal_stream_sha256=digest.hexdigest())


if __name__ == '__main__':
    print(json.dumps(check(), indent=2, sort_keys=True))
