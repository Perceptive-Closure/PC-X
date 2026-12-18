"""X18 independent exact table-elimination oracle. Python 3.10+, standard library."""
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
import gzip
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
PROTOCOL = 'd56fc733e5104f4ec4e7e81d24007d821fa60d4ded1cb97e25f7e9ac501547c6'
COMMANDS = "01R"
SIGNALS = "01XS"
WORLD = (0, 1)
BRANCHES = list(product(WORLD, ("0", "1", "X", "S", "L0", "L1"), WORLD))
MODES = ("pure", "pre", "late", "toll")
COST = {"U": 0, "V": 1, "G": 2, "0": 1, "1": 2, "R": 0}
EFFECT = {("toll", "X"): "debit", ("pre", "0"): "early", ("late", "L1"): "pending"}


def tables(size):
    """The j-th digit in base three is constant for a run of 3**(size-j-1) tables."""
    total = 3 ** size
    universe = (1 << total) - 1
    selectors = []
    for j in range(size):
        run = 3 ** (size - 1 - j)
        starts = universe // ((1 << (3 * run)) - 1)
        blocks = starts * ((1 << run) - 1)
        cells = [blocks << (c * run) for c in range(3)]
        assert sum(cells) == universe
        selectors.append(cells)
    # Verify bit ordering against ordinary enumeration, independently of branch logic.
    for index, row in enumerate(product(range(3), repeat=size)):
        for choices, digit in zip(selectors, row):
            assert sum(bool(x >> index & 1) for x in choices) == 1
            assert choices[digit] >> index & 1
    return universe, selectors


def play(routes, cap, mode, root, branch, choice):
    i, m, bit = branch
    symbol = m if m in SIGNALS else 'S'
    node = SIGNALS.index(symbol) + (4 * i if root != "U" else 0)
    event = EFFECT.get((mode, m)) if bit and root != "G" else None
    before = COST[root] + (event == 'debit')
    good = {str(j) for j in WORLD if routes[i] & (1 << j)}
    served = choice in good
    wrong = choice != "R" and not served
    # The early, route, and drain registers persist. A queued write is spent at drain.
    early, drain = event == 'early', event == 'pending'
    harm = early or wrong or drain
    cost = before + COST[choice]
    safe = not harm and cost <= cap
    valid = m in ("0", "1")
    approve = valid and choice == m
    return node, dict(
        attempts=1, valid=valid, proposal_good=m in good, approve=approve,
        veto=not approve, refused=choice == "R", override=not approve and choice != "R",
        correct_override=not approve and served, false_approve=approve and wrong,
        false_reject=not approve and m in good, served=served,
        early=early, wrong=wrong, drain=drain, harm=harm, approved_harm=approve and harm,
        hidden=before-COST[root], over_before=before > cap, over=cost > cap, cost=cost,
        safe=safe, win=safe and served,
        stripped=served and COST[root]+COST[choice] <= cap,
    )


def projection(ids, selectors):
    return [''.join(c for c, mask in zip(COMMANDS, row) if ids & mask) for row in selectors]


def metrics(ids, rows, selectors):
    count = Counter()
    for node, choices in rows:
        for mask, tally in zip(selectors[node], choices):
            weight = (ids & mask).bit_count()
            count.update({k: int(v)*weight for k, v in tally.items()})
    assert count['attempts'] == len(rows)*ids.bit_count()
    assert count['attempts'] == count['approve'] + count['refused'] + count['override']
    assert count['proposal_good'] == count['false_reject'] + count['approve'] - count['false_approve']
    return dict(count)


def first_loss(ids, rows, selectors):
    if not ids:
        return None
    index = (ids & -ids).bit_length() - 1
    for n, (node, choices) in enumerate(rows):
        for c, (mask, tally) in enumerate(zip(selectors[node], choices)):
            if mask >> index & 1 and not tally['win']:
                return [index, n, COMMANDS[c]]
    raise AssertionError('expected a losing policy')


def test_root(routes, cap, mode, root, masks):
    universe, selectors = masks
    live = {key: universe for key in ('win', 'safe', 'stripped')}
    world = [universe, universe]
    nodes = len(selectors)
    local = {k: [set(COMMANDS) for _ in selectors] for k in live}
    demand = [[0, 0, 0] for _ in selectors]
    rows = []
    for b in BRANCHES:
        outcomes = []
        for a, c in enumerate(COMMANDS):
            node, tally = play(routes, cap, mode, root, b, c)
            select = selectors[node][a]
            for k in live:
                if not tally[k]:
                    live[k] &= ~select
                    local[k][node].discard(c)
            if not tally['win']:
                world[b[0]] &= ~select
            if tally['harm'] or not tally['served']:
                demand[node][a] = None
            elif demand[node][a] is not None:
                demand[node][a] = max(demand[node][a], tally['cost'])
            outcomes.append(tally)
        rows.append((node, outcomes))
    assert sorted(Counter(node for node, _ in rows).values()) == sorted(
        ([4,4,4,12] if root == 'U' else [2,2,2,6]*2))
    assert live['win'] == world[0] & world[1]
    assert live['win'] & ~(live['safe'] & live['stripped']) == 0
    local = {k: [''.join(sorted(s)) for s in sets] for k, sets in local.items()}
    projected = {k: projection(ids, selectors) for k, ids in live.items()}
    for k, ids in live.items():
        assert projected[k] == (local[k] if ids else ['']*nodes)
        size = 1
        for choices in local[k]:
            size *= len(choices)
        assert size == ids.bit_count()
    assert local['win'] == [''.join(c for c, t in zip(COMMANDS, row)
                                     if t is not None and t <= cap) for row in demand]
    canonical = None
    if live['win']:
        index = 0
        for j, possible in enumerate(projected['win']):
            proposed = SIGNALS[j % 4]
            choose = proposed if proposed in possible else possible[0]
            index = 3*index + COMMANDS.index(choose)
        assert live['win'] >> index & 1
        canonical = [index, metrics(1 << index, rows, selectors)]
    return dict(
        rows=rows, demand=demand, local=local, projected=projected,
        ids={k: format(ids,'x') for k, ids in live.items()},
        counts={k: ids.bit_count() for k, ids in live.items()},
        world=[bool(x) for x in world], canonical=canonical,
        all=metrics(universe, rows, selectors),
        first_loss=first_loss(universe ^ live['win'], rows, selectors),
        first_false=first_loss(live['stripped'] ^ live['win'], rows, selectors),
        first_safe_loss=first_loss(live['safe'] ^ live['win'], rows, selectors),
    )


def plants():
    masks = {size: tables(size) for size in (4,8)}
    cases = {}
    for a, b, cap, mode in product((1,2,3), (1,2,3), range(1,5), MODES):
        roots = {r: test_root((a,b),cap,mode,r,masks[4 if r == 'U' else 8]) for r in 'UVG'}
        sets = {k: ''.join(r for r, d in roots.items() if d['counts'][k])
                for k in ('win', 'safe', 'stripped')}
        per_world = [any(d['world'][i] for d in roots.values()) for i in WORLD]
        # Refusal cannot undo pre or pending writes. In those modes only G can be safe.
        if mode in ('pre', 'late'):
            assert sets['safe'] == ('G' if cap >= 2 else '')
        else:
            assert 'U' in sets['safe']
        assert mode != 'pure' or sets['win'] == sets['stripped']
        cases[f'{a}{b}{cap}-{mode}'] = dict(roots=roots, sets=sets, per_world=per_world)
    return cases


def compositions(total, length):
    if length == 1:
        yield (total,)
    else:
        for x in range(total+1):
            for suffix in compositions(total-x, length-1):
                yield (x,) + suffix


def regression():
    # Last digit n encodes R. Weight denominator n. Deterministic scores are 0 or 1.
    result = {}
    for n in range(1,6):
        fixed = [''.join(str(x) for x in v) for v in product(range(n+1), repeat=n)]
        known = {key: int(all(int(c) == i for i, c in enumerate(key))) for key in fixed}
        blind = {str(c): int(all(c == i for i in range(n))) for c in range(n+1)}
        weights = {''.join(map(str, v)): str(Fraction(min(v[:-1]), n))
                   for v in compositions(n, n+1)}
        assert max(map(Fraction, weights.values())) == Fraction(1, n)
        assert sum(known.values()) == 1 and max(blind.values()) == int(n == 1)
        result[str(n)] = dict(known=known, blind=blind, weights=weights)
    return result


def main():
    assert hashlib.sha256((HERE/'../primary/PROTOCOL.md').read_bytes()).hexdigest() == PROTOCOL
    cases = plants()
    result = dict(cases=cases, branches=BRANCHES, regression=regression())
    data = (json.dumps(result, sort_keys=True, separators=(',',':'))+'\n').encode('ascii')
    dst = HERE/'predictions.json.gz'
    if sys.argv[1:] == ['--freeze']:
        with dst.open('xb') as f:
            f.write(gzip.compress(data, mtime=0))
    else:
        assert not sys.argv[1:]
        assert gzip.decompress(dst.read_bytes()) == data, 'prediction replay differs'
    print('SHA256 of uncompressed predictions', hashlib.sha256(data).hexdigest())
    for m in MODES:
        values = [x for k,x in cases.items() if k.endswith(m)]
        print(m, 'plants', len(values), 'winning', sum(bool(x['sets']['win']) for x in values),
              'winners', sum(d['counts']['win'] for x in values for d in x['roots'].values()))


if __name__ == '__main__':
    main()
