"""X26 finite design audit. Python 3.10+, no external packages."""
import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import io
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parent
UNIT = (1, 1, 1, 1)
ARCHIVE = (0, 11, 1, 1)
PROTOCOL = "d06cc3a5cf988f7a16a5d0e1a72c88b5656a5bfebbd6c07440e88f771fd283c5"


class World(NamedTuple):
    x: int
    k: int
    flips: int
    low: int
    inverted: int
    b: int
    answers: int


@dataclass(frozen=True)
class Game:
    name: str
    n: int
    m: int  # zero for relay

    def rows(self):
        if not self.m:
            for x in (0, 1):
                yield World(x, 0, 0, 0, 0, 0, x)
            return
        block = (1 << self.m) - 1
        flips = [e for e in range(block + 1) if e.bit_count() <= (2 if self.name == 'X' else 1)]
        for x, k, errors, low, inv in product(
            range(1 << self.n), range(1 << self.n), product(flips, repeat=self.n),
            range(2 if self.name in 'CJH' else 1), range(2 if self.name in 'KJ' else 1)
        ):
            packed = answers = 0
            for i, e in enumerate(errors):
                packed |= e << (i * self.m)
                raw = (block if (x >> i) & 1 else 0) ^ e
                cal = ((k >> i) & 1) ^ inv
                reading = cal | ((0 if low else raw) << 1)
                answers |= reading << (5 + i * (1 + self.m))
            yield World(x, k, packed, low, inv, x ^ k, answers)

    def on_time(self, mask):
        if not self.m:
            if self.name == 'W' or (self.name == 'V' and mask & 2):
                return 0
            return mask & 1
        return mask & ~(1 << 10) if self.name == 'L' else mask

    def prices(self):
        if not self.m:
            return [UNIT, UNIT]
        return [UNIT] * 5 + ([ARCHIVE] + [UNIT] * self.m) * self.n

    def cost(self, mask):
        items = [v for i, v in enumerate(self.prices()) if mask & (1 << i)]
        return tuple(self.n + sum(col) for col in zip((0,) * 4, *items))

    def redundancy(self):
        if not self.m:
            return 3
        return 15 | sum(1 << i for i, p in enumerate(self.prices()) if i >= 5 and p == UNIT)


def physical_actions(n, omissions):
    """Good commands for each target under every subset of enabled failures."""
    safe = []
    for x in range(1 << n):
        commands = set()
        for u in range(1 << n):
            for fault in range(16):
                if fault & ~omissions:
                    continue
                if fault & 13:  # E, T or F suppress delivery
                    break
                actual = u ^ ((1 << n) - 1 if fault & 2 else 0)
                if actual != x:
                    break
            else:
                commands.add(u)
        safe.append(commands)
    return safe


def direct(game, mask, rows, actions):
    # With intact rights, each row has exactly one physically successful command.
    missing = 15 & ~mask if game.m else 0
    if not actions[missing][rows[0].x]:
        return next(c for i, c in enumerate('EITF') if missing & (1 << i)), '0'
    allow = game.on_time(mask)
    decoder, first = {}, {}
    for idx, row in enumerate(rows):
        obs = row.b, row.answers & allow
        if obs not in decoder:
            first[obs] = idx
            decoder[obs] = actions[missing][row.x].copy()
        else:
            decoder[obs].intersection_update(actions[missing][row.x])
        if not decoder[obs]:
            return 'collision', f'{first[obs]}-{idx}'
    return 'win', ''.join(str(min(decoder[obs])) for obs in sorted(decoder))


def minimals(values):
    # Every proper submask is numerically smaller, including nonmonotone cases.
    kept = []
    for v in sorted(set(values)):
        if not any(k & v == k for k in kept):
            kept.append(v)
    return kept


def cuts(game, rows):
    if not game.m:
        return [1]  # transparent sensor assumed by both cut baselines
    edges = {1, 2, 4, 8}
    for a, b in combinations(rows, 2):
        if a.b == b.b and a.x != b.x:
            edges.add(game.on_time(a.answers ^ b.answers))
    return minimals(edges)


def greedy(edges, prices):
    selected, path = 0, []
    while edges:
        gain, _, bit = max(
            (Fraction(sum(bool(e & (1 << i)) for e in edges), sum(c)), -i, 1 << i)
            for i, c in enumerate(prices) if not (selected >> i) & 1
        ) if selected != (1 << len(prices)) - 1 else (0, 0, 0)
        if not gain:
            return None, path
        selected |= bit
        path.append(selected)
        edges = [e for e in edges if not e & bit]
    return selected, path


def games():
    for name in 'BDXLCKJHUVW':
        yield Game(name, 2 if name in 'DH' else 1, 3 if name in 'DH' else 0 if name in 'UVW' else 5)


def analyze(game, nominal, designs, worlds):
    rows = list(game.rows())
    for i, row in enumerate(rows):
        worlds.writerow([game.name, i, *row])
    fresh = cuts(game, rows)
    nominal.setdefault(game.m, fresh)
    frozen = nominal[game.m]
    sets = dict(fresh=fresh, frozen=frozen)
    allowed = {k: [] for k in sets}
    outcomes, price, winners = {}, {}, []
    actions = [physical_actions(game.n, i) for i in range(16)]
    masks = range(1 << len(game.prices()))
    for mask in masks:
        price[mask] = game.cost(mask)
        status, evidence = direct(game, mask, rows, actions)
        outcomes[mask] = status
        if status == 'win':
            winners.append(mask)
        predicted = []
        for label, edges in sets.items():
            hit = all(mask & e for e in edges)
            predicted.append(int(hit))
            if hit:
                allowed[label].append(mask)
        designs.writerow([game.name, mask, *price[mask], *predicted, status, evidence])

    def cheapest(values):
        return min(values, key=lambda d: (sum(price[d]), d), default=None)

    opt = cheapest(winners)
    count = min(winners, key=lambda d: (d.bit_count(), sum(price[d]), d), default=None)
    approx, path = greedy(fresh, game.prices())
    selected = dict(exact=opt, count=count, redundancy=game.redundancy(),
                    fresh=cheapest(allowed['fresh']), frozen=cheapest(allowed['frozen']),
                    greedy=approx)
    summary = {}
    for label, d in selected.items():
        if d is None:
            summary[label] = None
            continue
        cost = sum(price[d])
        gap = cost - sum(price[opt]) if outcomes[d] == 'win' else None
        summary[label] = dict(mask=d, vector=price[d], total=cost, verdict=outcomes[d], gap=gap)
    comparison = {
        label: dict(edges=sets[label], false_pass=len(set(pos) - set(winners)),
                    false_rejection=len(set(winners) - set(pos)))
        for label, pos in allowed.items()
    }
    return dict(rows=len(rows), masks=len(masks), outcomes=Counter(outcomes.values()),
                winners=len(winners), bases=minimals(winners), choices=summary,
                cuts=comparison, greedy_path=path, cap=game.cost(len(masks)-1))


def regressions():
    guess = {}
    for n in range(2, 7):
        # n equiprobable tickets assigned to n actions or expiry. The averaging
        # upper bound in REPORT covers arbitrary probability distributions.
        p = max(min(tickets.count(i) for i in range(n))
                for tickets in combinations_with_replacement(range(n+1), n))
        identified = min(max(int(a == x) for a in range(n)) for x in range(n))
        guess[n] = dict(blind=str(Fraction(p, n)), authenticated=identified)
    actions = {s: [i for i in range(3) if not (s >> i) & 1] for s in range(1, 8)}
    return dict(guess=guess, forbidden=actions)


def build():
    data, records = io.StringIO(), io.StringIO()
    designs, worlds = (csv.writer(f, lineterminator='\n') for f in (data, records))
    designs.writerow(['case','mask','install','validate','monitor','operate',
                      'fresh','frozen','verdict','evidence'])
    worlds.writerow(['case','id',*World._fields])
    nominal, results = {}, {}
    for g in games():
        results[g.name] = analyze(g, nominal, designs, worlds)
    bundle = dict(cases=results, regressions=regressions())
    return {'designs.csv': data.getvalue(), 'worlds.csv': records.getvalue(),
            'summary.json': json.dumps(bundle, indent=2) + '\n'}, results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='create raw data and summary once')
    args = parser.parse_args()
    if hashlib.sha256((ROOT/'PROTOCOL.md').read_bytes()).hexdigest() != PROTOCOL:
        raise ValueError('X26 protocol differs from freeze')
    files, results = build()
    for name, data in files.items():
        path = ROOT / name
        raw = data.encode('utf-8')
        if args.write:
            with path.open('xb') as f:
                f.write(raw)
        if raw != path.read_bytes():
            raise ValueError(f'replay mismatch in {name}')
        print(name, hashlib.sha256(raw).hexdigest())
    for name, r in results.items():
        opt = r['choices']['exact']
        print(name, r['winners'], '/', r['masks'], 'bases', len(r['bases']),
              'minimum', opt['total'] if opt else 'infeasible')
        if name not in 'UVW' and any(r['cuts']['fresh'][k] for k in ('false_pass','false_rejection')):
            raise ValueError(f'{name} fresh bank cut mismatch')


if __name__ == '__main__':
    main()
