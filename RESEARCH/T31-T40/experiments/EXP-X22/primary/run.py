"""EXP-X22 deterministic primary. Python 3.10+, no external dependencies."""
import csv
import json
from collections import Counter
from itertools import product
from pathlib import Path

OUT = Path(__file__).resolve().parent
BITS, CAPS = range(2), range(3, 7)
MODES = ('stable', 'stale', 'rollback')
KEYS = 'mode start n H b grant fresh edge literal transfer faulty rule direct exists silent tapes ok wrong blocked spent'.split()


def lift(mode, start, n, H, b, grant, faulty=False):
    tags = {start if mode == 'stale' else 0}
    v = start
    for _ in range(n):
        v ^= 1
        if v and mode == 'rollback':
            tags = {0, 1}
    reset = grant and n >= 2 and not v
    time, money = H - n - 1, b - n - 1
    if min(time, money) < 0:
        return 'lose'
    if faulty and reset:
        money = b
    if min(time, money) < 1:
        return 'lose'
    offset = {m ^ v for m in tags} if mode == 'stale' else tags if not v else {0}
    if len(offset) == 1:
        return ('same', 'flip')[next(iter(offset))]
    return 'reset' if reset and min(time, money) >= 2 else 'lose'


def histories(mode, versions):
    paths = [(versions[0] if mode == 'stale' else 0,)]
    for v in versions[1:]:
        change = mode == 'rollback' and v == 1
        paths = [p + (m,) for p in paths for m in (BITS if change else [p[-1]])]
    return paths


def physical(mode, versions, tags, H, b, reset, r):
    used = 0
    for _ in range(len(versions) + reset + 1):
        if used == H or used == b:
            return None, used
        used += 1
    v = versions[-1]
    m = tags[-1] if not reset else (v if mode == 'stale' else 0)
    if mode == 'stale' and m != v:
        r = 1 - r
    if mode == 'rollback' and v == 0 and m == 1:
        r = 1 - r
    return r, used


def evaluate(mode, start, n, H, b, grant):
    args = mode, start, n, H, b, grant
    versions = tuple((start + j) % 2 for j in range(n + 1))
    fresh = all(lift(mode, v, 0, H, b, 0) == 'same' for v in versions)
    edge = all(lift(mode, v, 1, H, b, 0) == 'same' for v in versions[:-1])
    rule = lift(*args)
    faulty = lift(*args, faulty=True)
    reset_ok = grant and len(versions) >= 3 and versions[-1] == 0
    plans = list(product(range(1 + reset_ok), BITS))
    paths = histories(mode, versions)
    counts = Counter()
    exists = silent = True
    trace = []
    for x, word in product(BITS, product('01-', repeat=n+1)):
        common = set(plans)
        for p in paths:
            result = {q: physical(mode, versions, p, H, b, *q) for q in plans}
            common.intersection_update(q for q, (y, _) in result.items() if y == x)
            y, used = result[0, x]
            counts['blocked' if y is None else 'ok' if y == x else 'wrong'] += 1
            counts['spent'] += used
            if not x and set(word) == {'-'}:
                trace.append(dict(tags=p, outcomes=[dict(reset=a, r=r, delivery=d, cost=c)
                                                     for (a, r), (d, c) in result.items()]))
        exists &= bool(common)
        if set(word) == {'-'}:
            silent &= bool(common)
        if rule != 'lose':
            assert (int(rule == 'reset'), x ^ (rule == 'flip')) in common
    tapes = len(paths) * 2 * 3**(n+1)
    assert tapes == counts['ok'] + counts['blocked'] + counts['wrong']
    flags = fresh, edge, rule == 'same', rule != 'lose', faulty != 'lose'
    verdicts = counts['ok'] == tapes, exists, silent
    row = (*args, *map(int, flags), rule, *map(int, verdicts), tapes,
           *(counts[k] for k in ('ok', 'wrong', 'blocked', 'spent')))
    witness = dict(versions=versions, x=0, proposals='-'*(n+1), faulty_rule=faulty, paths=trace)
    return dict(zip(KEYS, row, strict=True)), witness


def main():
    grid = product(MODES, BITS, range(4), CAPS, CAPS, BITS)
    rows, minima = [], {}
    for args in grid:
        row, trace = evaluate(*args)
        rows.append(row)
        mode, start, n, H, b, grant = args
        failures = dict(wrong=row['wrong'], conflict=not row['blocked'] and not row['exists'],
                        resources=row['blocked'], faulty=row['faulty'] and not row['exists'])
        for kind, fail in failures.items():
            key, rank = mode + '_' + kind, (n, H, b, start, grant)
            if fail and (key not in minima or rank < minima[key]['rank']):
                prior = evaluate(mode, start, n-1, H, b, grant)[0]
                minima[key] = dict(rank=rank, prior=prior, row=row, **trace)
    with (OUT / 'raw.csv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, KEYS, lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    (OUT / 'witnesses.json').write_text(json.dumps(minima, indent=2, sort_keys=True)+'\n',
                                        encoding='utf-8', newline='\n')
    for target, screens in [('direct', ['fresh', 'edge', 'literal']),
                            ('exists', ['fresh', 'edge', 'transfer', 'faulty', 'silent'])]:
        for screen in screens:
            print(screen, target, 'predicted/actual', sorted(Counter((r[screen], r[target]) for r in rows).items()))
    for m in (*MODES, 'all'):
        part = [r for r in rows if m in ('all', r['mode'])]
        print(m, len(part), Counter(r['rule'] for r in part),
              {k: sum(r[k] for r in part) for k in KEYS[12:]})
    for H, b in product(CAPS, repeat=2):
        group = [r for r in rows if r['mode']=='rollback' and r['n']<=2 and r['grant'] and (r['H'],r['b'])==(H,b)]
        assert len(group) == 6 and all(r['exists'] for r in group) == (min(H,b) >= 5)
    print('minimum witnesses', {k: v['rank'] for k,v in minima.items()})


if __name__ == '__main__':
    main()
