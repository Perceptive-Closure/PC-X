"""Run from this directory: python -B oracle.py my_results.jsonl. No primary inputs."""
import gc
import json
import hashlib
from itertools import combinations
from functools import cache
from math import inf
from pathlib import Path
import sys
import time
import tracemalloc

from universe import games, tiny


def indexes(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def menu(qs, width):
    return (batch for k in range(min(len(qs), width) + 1)
            for batch in combinations(qs, k))


def number(x):
    return None if x == inf else x


def optimize(g):
    """Minimax over a precomputed incidence matrix. Constant tests may be skipped for free."""
    full = (1 << len(g.worlds)) - 1
    good = {a: sum(1 << i for i, w in enumerate(g.worlds) if g.failure(w, a) is None)
            for a in g.actions}
    positive = [sum(1 << i for i, row in enumerate(g.answers) if row[j]) for j in g.tests]
    partition = {}
    for design, signals in g.receipts.items():
        by = {}
        for i, symbol in enumerate(signals):
            by[symbol] = by.get(symbol, 0) | (1 << i)
        partition[design] = by

    def split(d, t, mask, batch):
        if t == -1 or g.slots[t] is None:
            return [(symbol, b & mask) for symbol, b in partition[d].items() if b & mask]
        if g.late and t > len(g.pre):
            return [((), mask)]
        pieces = [((), mask)]
        for q in batch:
            pieces = [(history + (v,), b & side)
                      for history, b in pieces
                      for v, side in enumerate((~positive[q], positive[q])) if b & side]
        return pieces

    choice = {}
    first = -1 if g.early else 0

    @cache
    def value(d, t, mask):
        assert mask
        if t == len(g.slots):
            for a, ok in good.items():
                if mask & ~ok == 0:
                    choice[d, t, mask] = a
                    return 0
            return inf
        if t == -1 or g.slots[t] is None:
            return max(value(d, t+1, b) for _, b in split(d, t, mask, ()))
        qs = [j for j in g.tests if 0 < positive[j] & mask < mask]
        best = inf
        for batch in menu(qs, g.slots[t]):
            if len(batch) >= best:
                break
            price = len(batch) + max(value(d, t+1, b)
                                     for _, b in split(d, t, mask, batch))
            if price < best:
                choice[d, t, mask] = batch
                best = price
        return best

    def witness(d, t, mask):
        if t == len(g.slots):
            return dict(command=choice[d, t, mask])
        batch = choice.get((d, t, mask))
        return dict(batch=batch, children=[
            [symbol, witness(d, t+1, b)] for symbol, b in split(d, t, mask, batch)
        ])

    costs = {d: fee + value(d, first, full) for d, fee in g.setup.items()}
    price = min(costs.values())
    policy = None
    if price != inf:
        d = min(costs, key=costs.get)
        policy = dict(design=d, tree=witness(d, first, full))
    nodes = value.cache_info().currsize
    value.cache_clear()
    return costs, price, policy, nodes


def check_winner(g, price, policy):
    """Follow each fixed hidden tuple independently, charging even for a late batch."""
    d = policy['design']
    paid = []
    assert d in g.setup
    for i, w in enumerate(g.worlds):
        debit = g.setup[d]
        node = policy['tree']
        available = set(g.tests)
        for t in range(-1 if g.early else 0, len(g.slots)):
            batch = node['batch']
            if t == -1 or t == len(g.pre):
                assert batch is None
                sym = g.receipts[d][i]
            else:
                assert len(set(batch)) == len(batch) <= g.slots[t]
                assert set(batch) <= available
                available.difference_update(batch)
                debit += len(batch)
                sym = tuple(g.answers[i][q] for q in batch)
                if t > len(g.pre) and g.late:
                    sym = ()
            node, = [child for symbol, child in node['children'] if symbol == sym]
        assert g.failure(w, node['command']) is None
        paid.append(debit)
    assert max(paid) == price
    return dict(paths=len(paid), worst=max(paid), cheapest=min(paid))


def challenge(g, target):
    """Second, budgeted search on tuples. Try all batches including constants and idle.

    A losing root must have a child failing for every action. Hash the normalized
    recursive proof, including every covered batch and a bad world per command.
    """
    initial = tuple(range(len(g.worlds)))
    first = -1 if g.early else 0
    stats = {'decisions': 0, 'terminals': 0, 'batches': 0}
    first_leaf = []

    def digest(payload):
        return hashlib.sha256(json.dumps(payload, separators=(',', ':')).encode()).hexdigest()

    @cache
    def obstruction(d, t, available, budget, support):
        assert support
        if t == len(g.slots):
            failed = []
            for a in g.actions:
                for i in support:
                    reason = g.failure(g.worlds[i], a)
                    if reason:
                        failed.append((a, i, reason))
                        break
                else:
                    return None
            stats['terminals'] += 1
            if not first_leaf:
                first_leaf.extend(failed)
            return digest(['fail', d, t, budget, support, failed])
        receipt = t in (-1, len(g.pre))
        batches = [()] if receipt else menu(available, min(budget, g.slots[t]))
        cover = []
        for batch in batches:
            cells = {}
            for i in support:
                if receipt:
                    key = g.receipts[d][i]
                elif g.late and t > len(g.pre):
                    key = ()
                else:
                    key = tuple(g.answers[i][q] for q in batch)
                cells.setdefault(key, []).append(i)
            remaining = tuple(q for q in available if q not in batch)
            for signal, ids in cells.items():
                child = obstruction(d, t+1, remaining, budget-len(batch), tuple(ids))
                if child:
                    cover.append((batch, signal, child))
                    break
            else:
                return None
        stats['decisions'] += 1
        stats['batches'] += len(cover)
        return digest(['block', d, t, available, budget, support, cover])

    roots = {}
    for d, fee in g.setup.items():
        if fee > target:
            roots[d] = 'over-budget'
        else:
            roots[d] = obstruction(d, first, tuple(g.tests), target-fee, initial)
            assert roots[d], (g.label, 'counterpolicy exists', target, d)
    obstruction.cache_clear()
    return dict(cap=target, roots=roots, visited=stats, sample=first_leaf)


def execute(g):
    gc.collect()
    tracemalloc.start()
    start = time.perf_counter_ns()
    costs, price, policy, nodes = optimize(g)
    seconds = (time.perf_counter_ns() - start) / 1e9
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    row = dict(id=g.label, paths=len(g.worlds), predicted=number(g.predicted),
               price=number(price), design_prices={k:number(v) for k, v in costs.items()},
               optimizer_seconds=seconds, optimizer_peak_bytes=peak, optimizer_states=nodes,
               policy=policy, anomalies=[])
    if price != g.predicted:
        row['anomalies'].append('prediction')
    if len(g.pre + g.post) == 1:
        small, tried = tiny(g)
        row['fixed'] = dict(price=number(small), purchases_checked=tried)
        if small != price:
            row['anomalies'].append('fixed')
    if policy:
        row['replay'] = check_winner(g, price, policy)
    if price:
        row['obstruction'] = challenge(g, g.maxcost if price == inf else price-1)
    return row


if __name__ == '__main__':
    assert __debug__
    all_rows = list(games())
    assert len({g.label for g in all_rows}) == len(all_rows) == 76
    problems = []
    with Path(sys.argv[1]).open('x', encoding='utf-8', newline='\n') as f:
        for game in all_rows:
            try:
                data = execute(game)
            except Exception as exc:
                data = dict(id=game.label, anomalies=[repr(exc)])
            print(json.dumps(data, separators=(',', ':')), file=f, flush=True)
            if data['anomalies']:
                problems.append((game.label, data['anomalies']))
    print(len(all_rows), 'cases, anomalies:', problems)
    sys.exit(bool(problems))
