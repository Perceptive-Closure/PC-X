"""Frozen X27 spec reconstructed from the protocol. Zero-based probes and tuples."""
from dataclasses import dataclass
from itertools import product, combinations
from math import inf

def strings(n):
    return product((0, 1), repeat=n)


@dataclass
class Game:
    label: str
    worlds: list
    actions: list
    answers: list
    receipts: dict
    pre: tuple
    post: tuple
    setup: dict
    predicted: int
    early: bool = False
    late: bool = False

    @property
    def slots(self):
        return self.pre + (None,) + self.post

    def signals(self, design, t):
        return self.receipts[design] if t == len(self.pre) else None

    @property
    def tests(self):
        return range(len(self.answers[0]))

    @property
    def maxcost(self):
        return max(self.setup.values()) + min(len(self.tests), sum(self.pre + self.post))

    def failure(self, w, cmd):
        """Return an actual first failing event or None for successful submission."""
        name = self.label
        if cmd not in self.actions:
            return "illegal"
        if name[0] == 'G':
            rev, k, z, flip = w
            locker, setting = cmd
            actual = z[rev] ^ flip
            # Mandatory ticket exists. Work 1 at intake, 1 at dispatch.
            if not name.endswith('-right') and setting not in ('A', actual):
                return 'gate'
            if not name.endswith('-locker') and locker != k[rev]:
                return 'delivery'
            dose = 0 if setting in ('B', actual) else 2
            if not name.endswith('-dose') and dose > 1:
                return 'drain'
        elif name[0] == 'E':
            (i, j), bits = w
            if cmd != (bits[i] ^ bits[j]):
                return 'parity'
        elif name[0] == 'A':
            rev, u, v, h = w
            expected = (u, v)[rev] if '-' in name[2:] else h
            if cmd != expected:
                return 'wrong bit'
        elif name[0] == 'R':
            vertex, bits = w
            if cmd != bits[int('1' + vertex, 2) - 1]:
                return 'wrong vertex answer'
        else:
            g, k, z = w
            if name.endswith('identity'):
                if cmd != w:
                    return 'wrong identity'
            elif name.endswith('verdict'):
                if cmd != g:
                    return 'wrong g'
            elif cmd == 'no':
                if g:
                    return 'unjustified negative'
            elif cmd[0] == 'archive':
                return 'work'
            elif not g or cmd[1] != k:
                return 'route'


def games():
    for n in (2, 3):
        prices = dict(base=n+5, short=inf, double=6, none=4+2*n, late=inf,
                      early=6, dose=5, right=5, locker=5, flip=inf,
                      low=4+n, tie=5+n, high=5+n, rescue=5+n)
        for test, expected in prices.items():
            setup = {'B': 4}
            if test in ('low', 'tie', 'high', 'rescue'):
                setup['U'] = 4+n+dict(low=-1, tie=0, high=1, rescue=0)[test]
            worlds = list(product(range(n), strings(n), strings(n),
                                  (0, 1) if test == 'flip' else (0,)))
            answers = [k+z for e, k, z, f in worlds]
            receipts = {d: [(e, k[e]) if d == 'U' else e for e, k, z, f in worlds]
                        for d in setup}
            p, r = {'short': (n-1, 1), 'rescue': (n-1, 1), 'double': (0, 2),
                    'none': (2*n, 0)}.get(test, (n, 1))
            yield Game(f'G{n}-{test}', worlds, list(product((0, 1), ('A', 'B', 0, 1))),
                       answers, receipts, (1,)*p, (1,)*r, setup, expected,
                       test == 'early', test == 'late')

    bits = [0, 1]
    for graph, edges, cover in [('T', [(0, 1), (0, 2), (1, 2)], 2),
                                ('S', [(0, 1), (0, 2)], 1)]:
        worlds = list(product(edges, strings(3)))
        for test, p, r, expected in [('one', 2, 1, cover+1),
                                     ('short', 1, 1, 2 if cover == 1 else inf),
                                     ('none', 3, 0, 3), ('double', 0, 2, 2),
                                     ('left', 0, 1, 1)]:
            receipts = [(e, x[e[0]]) if test == 'left' else e for e, x in worlds]
            yield Game(f'E{graph}-{test}', worlds, bits, [x for e, x in worlds],
                       {'B': receipts}, (1,)*p, (1,)*r, {'B': 0}, expected)

    for family in ('common', 'disjoint', 'copy', 'hull'):
        worlds = []
        for e, u, v, h in strings(4):
            if family == 'common' and h != (0, v)[e]:
                continue
            if family in ('disjoint', 'copy') and h != e:
                continue
            worlds.append((e, u, v, h))
        answers = [w[1:3] if family == 'disjoint' else w[1:] for w in worlds]
        variants = [('-seq', (1, 1), 2), ('-fixed', (2,), 2)]
        if family in ('copy', 'hull'):
            variants = [('', (1,), int(family == 'hull'))]
        for suffix, pre, expected in variants:
            yield Game(f'A-{family}{suffix}', worlds, bits, answers,
                       {'B': [w[0] for w in worlds]}, pre, (), {'B': 0}, expected)

    for d, variants in [(2, [('fixed', (3,), 3), ('seq', (1, 1), 2),
                             ('short', (2,), inf)]),
                        (3, [('fixed', (7,), 7), ('two', (7, 7), 4),
                             ('seq', (1, 1, 1), 3), ('short', (2, 2), inf),
                             ('fit', (1, 3), 4)])]:
        # A word e is a valid revision precisely when it is visited. Retain all prefixes.
        worlds = []
        for x in strings(2**d-1):
            e = ''
            for _ in range(d):
                worlds.append((e, x))
                e += str(x[int('1'+e, 2)-1])
        for variant, pre, expected in variants:
            yield Game(f'R{d}-{variant}', worlds, bits, [x for e, x in worlds],
                       {'B': [e for e, x in worlds]}, pre, (), {'B': 0}, expected)

    for n, m, b in product((2, 3), (2, 3), (0, 1)):
        worlds = list(product(bits, range(n), range(m)))
        answers = [(g,) + tuple(int(k == j) for j in range(n)) +
                   tuple(int(z == j) for j in range(m)) for g, k, z in worlds]
        dispatch = ['no'] + [('go', i) for i in range(n)] + [('archive', j) for j in range(m)]
        for variant, commands, expected in [('verdict', bits, 1),
                                            ('identity', worlds, n+m-1),
                                            ('service', dispatch, 1 if b else n)]:
            receipt = [k if b and variant == 'service' else None for g, k, z in worlds]
            yield Game(f'V{n}{m}{b}-{variant}', worlds, commands, answers,
                       {'B': receipt}, (1,)*(n+m-1), (), {'B': 0}, expected)


def tiny(g):
    """Fixed purchase enumeration on the literal tuples, including all terminal commands."""
    assert len(g.pre + g.post) == 1 and not g.early
    cap, = g.pre + g.post
    assert not g.late
    optimum = inf
    tried = 0
    for design, fee in g.setup.items():
        cells = set(g.receipts[design]) if g.post else {None}
        prices = []
        for current in cells:
            best = inf
            for count in range(1+cap):
                for batch in combinations(g.tests, count):
                    tried += 1
                    buckets = {}
                    for i, w in enumerate(g.worlds):
                        rec = g.receipts[design][i]
                        if g.post and current != rec:
                            continue
                        obs = rec, tuple(g.answers[i][j] for j in batch)
                        buckets.setdefault(obs, []).append(w)
                    if all(any(all(g.failure(w, a) is None for w in block)
                               for a in g.actions) for block in buckets.values()):
                        best = min(best, count)
            prices.append(best)
        optimum = min(optimum, fee + max(prices))
    return optimum, tried
