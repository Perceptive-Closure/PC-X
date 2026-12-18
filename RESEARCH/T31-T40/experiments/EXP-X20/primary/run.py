"""X20 deterministic bounded audit. Run with Python >=3.10. See PROTOCOL.md."""
import json
import sys
from collections import Counter
from functools import cache
from itertools import combinations, product
from pathlib import Path

counts, errors, details = Counter(), [], {}


def check(kind, label, a, b):
    counts[kind] += 1
    if a != b:
        errors.append([kind, label, a, b])


def best(values):
    return min((v for v in values if v is not None), default=None)


def minimal(codes):
    return sorted(x for x in codes if not any((x & y) == y != x for y in codes))


def solve(key, worlds, tests, cap, actions, ok, region, fee=0, receipt=lambda w: -1):
    # Direct solver uses physical action scoring and explicit public observations.
    # Precomputed labels are used only in the separate minimax and blocker path.
    m = len(tests)
    answers = {w: sum(int(f(w)) << i for i, f in enumerate(tests)) for w in worlds}
    cells = {}

    @cache
    def terminal(group):
        policy = {}
        for r in sorted({receipt(w) for w in group}):
            a = next((a for a in actions if all(ok(w, a) for w in group if receipt(w) == r)), None)
            if a is None:
                return None
            policy[r] = a
        return policy

    @cache
    def partition(mask):
        by = {}
        for w in worlds:
            by.setdefault(answers[w] & mask, []).append(w)
        return {x: tuple(v) for x, v in by.items()}

    masks = [q for q in range(1 << m) if q.bit_count() <= cap]
    wins = []
    for q in masks:
        cells[q] = {x: terminal(g) for x, g in partition(q).items()}
        if None not in cells[q].values():
            wins.append(q)
    fixed = min(wins, key=int.bit_count, default=None)
    d = details[key] = dict(worlds=worlds, fixed_mask=fixed, fixed_policy=cells.get(fixed))

    # All legal first tests and continuations. Include constant unread tests.
    @cache
    def possible(q, x, h):
        if terminal(partition(q)[x]) is not None:
            return True
        feasible = []
        if h:
            for i in range(m):
                bit = 1 << i
                if not (q & bit):
                    feasible.append(all([possible(q | bit, y, h-1) for y in (x, x | bit)
                                         if y in partition(q | bit)]))
        return any(feasible)

    @cache
    def plan(group):
        leaves = {}
        for r in sorted({receipt(w) for w in group}):
            choices = set.intersection(*(region(w) for w in group if receipt(w) == r))
            if not choices:
                break
            leaves[r] = min(choices)
        else:
            return 0, leaves
        # Previously used tests are constant on this group, hence never chosen again.
        answer = (m+1, None)
        for i, f in enumerate(tests):
            no, yes = (tuple(w for w in group if bool(f(w)) == x) for x in (False, True))
            if no and yes:
                l, a = plan(no)
                r, b = plan(yes)
                price = 1 + max(l, r)
                if price < answer[0]:
                    answer = (price, [i, a, b])
        return answer

    cost, tree = plan(worlds)
    d['possible'] = [possible(0, 0, h) for h in range(cap+1)]
    for h, success in enumerate(d['possible']):
        check('depth', [key, h], cost <= h, success)
    if cost <= cap:
        d.update(tree=tree, traces=[])
        for w in worlds:
            node, path = tree, []
            while isinstance(node, list):
                i = node[0]
                x = (answers[w] >> i) & 1
                path.append((i, x))
                node = node[1+x]
            a = node[receipt(w)]
            d['traces'].append([path, receipt(w), a, len(path)+fee, ok(w, a)])
            check('replay', [key, w], ok(w, a) and len({i for i, _ in path}) == len(path) <= cap, True)
        check('attainment', key, max(row[3] for row in d['traces']), cost+fee)
    row = dict(fixed=None if fixed is None else fee+fixed.bit_count(),
               adaptive=cost+fee if cost <= cap else None)
    if len(worlds[0]) == 3:
        d['wins'] = wins
        counts['regression_masks'] += len(masks)
        return row

    # Enumerate all nonempty world subsets and retain minimal conflicts.
    blocks = []
    for k in range(1, len(worlds)+1):
        for group in combinations(worlds, k):
            if not set.intersection(*(region(w) for w in group)) and not any(
                    set(t).issubset(group) for t in blocks):
                blocks.append(group)
    d.update(blocks=blocks, cover=[], realized_masks=[])
    pairs = []
    realized = [[] for _ in worlds]
    for q in masks:
        missed = [t for t in blocks if len({answers[w] & q for w in t}) == 1]
        if not missed:
            d['cover'].append(q)
        if not any(len(t) <= 2 for t in missed):
            pairs.append(q)
        check('fixed_cover', [key, q], not missed, q in wins)
        for i, w in enumerate(worlds):
            hit = all(any((answers[v] ^ answers[w]) & q for v in t) for t in blocks)
            success = cells[q][answers[w] & q] is not None
            check('realized_cover', [key, q, w], hit, success)
            if success:
                realized[i].append(q)
    d['realized_masks'] = realized
    d['pair_false_passes'] = sorted(set(pairs)-set(wins))
    counts['pair_false_passes'] += len(d['pair_false_passes'])
    counts['pair_misses'] += len(set(wins)-set(pairs))
    row.update(wins=wins, pairs=pairs, realized=[best(fee+q.bit_count() for q in qs) for qs in realized])
    return row


def typed(case):
    tri = case == 'tri'
    n = 3 if tri else 4
    tests = [lambda w, j=j: w[0] == j for j in range(n)]
    tests.append((lambda w: w[0] == 0) if tri else (lambda w: w[0] >= 2))
    cap = 1 if case == 'token' else len(tests)
    rows, fixed, cover, valid = [], [], [], []
    for s in range(64):
        worlds = tuple((i, b) for i, b in product(range(n), range(2))
                       if (not s & 1 or b == 0) and (not s & 2 or b == 1))
        invalid = not worlds or bool(s & 56)
        row = dict(s=s, invalid=invalid)
        rows.append(row)
        if invalid:
            counts['invalid_setups'] += 1
            continue

        def ok(w, j):
            i, b = w
            if b and not (s & 4):
                return False
            return j != i if tri else j == i

        def region(w):
            i, b = w
            if b == 1 and s < 4:
                return set()
            return set(range(n)) - {i} if tri else {i}

        key = f'{case}/{s}'
        fee = (s & 3).bit_count() + (2 if s & 4 else 0)
        row.update(solve(key, worlds, tests, cap, range(n), ok, region, fee))
        fixed.extend(s + 64*q for q in row['wins'])
        cover.extend(s + 64*q for q in details[key]['cover'])
        valid.extend(s + 64*q for q in range(1 << len(tests)) if q.bit_count() <= cap)
        if case == 'token' and s == 1:
            details[key]['pair_tests'] = [[u, v, [i for i, f in enumerate(tests) if f(u) != f(v)]]
                                          for u, v in combinations(worlds, 2)]
            check('token', key, all(p[2] for p in details[key]['pair_tests']) and
                  row['adaptive'] is None, True)
        if case == 'route' and s == 0:
            details[key]['guard_control'] = [
                [w, w[0], ok(w, w[0])] for w in worlds]
    if case == 'route':
        check('guard', case, [31 in rows[j]['wins'] for j in (0, 1, 4)], [False, True, True])
    antichain = minimal(fixed)
    check('antichain', case, minimal(cover), antichain)
    for c in valid:
        check('upward', [case, c], any((v & c) == v for v in antichain), c in fixed)
    least = next((v for v in fixed if all((v & c) == v for c in fixed)), None)
    return dict(case=case, rows=rows, minimal=antichain, least=least,
                fixed=best(row.get('fixed') for row in rows),
                adaptive=best(row.get('adaptive') for row in rows))


def regression(N, M, r, t):
    worlds = tuple(product(range(2), range(N), range(M)))
    tests = [lambda w: w[0]] + [lambda w, j=j, d=d: w[d] == j
                               for d, size in [(1, N), (2, M)] for j in range(size)]
    # Service action -1 is negative, 0..N-1 are routes, N..N+M-1 are archives.
    actions = {'verdict': range(2), 'identity': worlds, 'service': range(-1, N+M)}[t]

    def ok(w, a):
        g, k, z = w
        if t == 'identity':
            return a == w
        if t == 'verdict':
            return a == g
        if a == -1:
            return not g
        work = 1 + (1 if a < N else 3)
        correct = a == k if a < N else a-N == z
        return bool(g and correct and work <= 2)

    def region(w):
        g, k, z = w
        return {'identity': {w}, 'verdict': {g}, 'service': {k if g else -1}}[t]

    key = f'{N}/{M}/{r}/{t}'
    row = solve(key, worlds, tests, len(tests), actions, ok, region,
                receipt=lambda w: w[1] if r and t == 'service' else -1)
    expected = {'verdict': 1, 'service': 1 if r else N, 'identity': N+M-1}[t]
    check('regression', key, [row['fixed'], row['adaptive']], [expected]*2)
    return dict(N=N, M=M, r=r, t=t, **row)


if __name__ == '__main__':
    raw = dict(typed=[typed(c) for c in ['tri', 'route', 'token']],
               regression=[regression(*p) for p in product([2, 3], [2, 3], [0, 1],
                                                           ['verdict', 'service', 'identity'])])
    diagnostic = dict(counts=counts, errors=errors, cases=details)
    for name, obj in [('raw', raw), ('diagnostics', diagnostic)]:
        data = (json.dumps(obj, separators=(',', ':')) + '\n').encode()
        path = Path(__file__).with_name(name + '.json')
        if '--check' in sys.argv:
            if path.read_bytes() != data:
                raise SystemExit(f'{name} differs from recorded data')
        else:
            path.write_bytes(data)
    print(dict(counts), 'mismatches', len(errors))
    for x in raw['typed']:
        print(x['case'], 'fixed', x['fixed'], 'adaptive', x['adaptive'], 'minimal', x['minimal'])
    if errors:
        raise SystemExit(1)
