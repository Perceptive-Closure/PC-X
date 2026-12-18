"""Map the primary wire format to the sealed independent universe. No solver imports."""
from collections import Counter, defaultdict
from itertools import combinations
import json
from math import inf


def encode(probes):
    return sum(1 << j for j in probes)


def menus(opened, width):
    for size in range(width+1):
        yield from combinations(sorted(opened), size)


def visible(w, game):
    family = game.label[0]
    if family == 'E':
        edge, x = w
        return x, sorted(set(y[0] for y in game.worlds)).index(edge), 0
    if family == 'A':
        return w[1:], w[0], 0
    if family == 'R':
        return w[1], int('1'+w[0], 2)-1, 0
    if family == 'G':
        return w[1]+w[2], w[0], w[3]
    return w, 0, 0


def failure_label(g, w, command):
    reason = g.failure(w, command)
    return {'wrong bit': 'wrong', 'parity': 'wrong', 'wrong vertex answer': 'wrong',
            'wrong g': 'wrong', 'wrong identity': 'wrong', 'drain': 'dose',
            'unjustified negative': 'refusal', 'route': 'delivery' if w[0] else 'unavailable'
            }.get(reason, reason)


def physical(g, w, command):
    assert g.failure(w, command) is None, (g.label, w, command)
    if g.label.startswith('V'):
        if not g.label.endswith('service'):
            return {'classification': 1}
        if command == 'no':
            return {'work': 1, 'negative': 1}
    facts = {'work': 2, 'completed': 1, 'dispatched': 1}
    if g.label.startswith('G'):
        rev, route, z, flip = w
        actual = z[rev] ^ flip
        a, s = command
        dose = 0 if s in ('B', actual) else 2
        facts.update(lamp=1, dose=dose, harm=int(dose > 1), designated=int(a == route[rev]))
    return facts


class Rebuild:
    def __init__(self, game, worlds):
        self.g = game
        self.end = len(game.slots)
        self.designs = list(game.setup)
        expected = {visible(w, game): j for j, w in enumerate(game.worlds)}
        self.ids = [expected[(tuple(x), e, f)] for x, e, f in worlds]
        assert sorted(self.ids) == list(range(len(game.worlds)))
        self.start = (-1, 'B', frozenset(game.tests), tuple(range(len(worlds))), 0)

    def choices(self, state):
        t, _, available, _, _ = state
        if t == -1:
            return {j: (d, (), self.g.setup[d]) for j, d in enumerate(self.designs)}
        if t == self.end:
            return {j: cmd for j, cmd in enumerate(self.g.actions)}
        if t == len(self.g.pre):
            return {0: (None, (), 0)}
        return {encode(qq): (None, qq, len(qq)) for qq in menus(available, self.g.slots[t])}

    def receipt(self, design, j):
        value = self.g.receipts[design][j]
        if self.g.label.startswith('E'):
            e = visible(self.g.worlds[j], self.g)[1]
            return 2*e + value[1] if self.g.label.endswith('left') else e
        if self.g.label.startswith('R'):
            return int('1'+value, 2) - 1
        if design == 'U':
            return 2*value[0] + value[1]
        return 0 if value is None else value

    def advance(self, state, move):
        t, d, available, ids, paid = state
        buying, qq, debit = move
        d = buying or d
        cells = defaultdict(list)
        for p in ids:
            j = self.ids[p]
            if t == -1:
                symbol = self.g.worlds[j][0] if self.g.early else 0
            elif t == len(self.g.pre):
                symbol = self.receipt(d, j)
            elif self.g.late and t > len(self.g.pre):
                symbol = 0
            else:
                symbol = encode(q for q in qq if self.g.answers[j][q])
            cells[symbol].append(p)
        assert cells
        return {y: (t+1, d, available.difference(qq), tuple(cluster), paid+debit)
                for y, cluster in cells.items()}

    def positive(self, tree, price):
        if price is None:
            assert tree is None
            return [], {}, {}
        events = {}
        probes = {}
        paid = Counter()
        totals = Counter()
        def walk(node, state, log):
            phase, d, _, ids, total = state
            assert ids and total <= price
            key = node[0]
            assert type(key) is int
            move = self.choices(state)[key]
            if phase == self.end:
                assert len(node) == 1
                for p in ids:
                    assert p not in events
                    j = self.ids[p]
                    facts = physical(self.g, self.g.worlds[j], move)
                    events[p] = [p, total, key, facts]
                    probes[p] = (d, log, move, total, facts)
                    paid[str(total)] += 1
                    totals.update(facts)
            else:
                assert len(node) == 2
                children = self.advance(state, move)
                assert sorted(x[0] for x in node[1]) == sorted(children)
                for symbol, child in node[1]:
                    next_log = log + (move[1],) if phase >= 0 and phase != len(self.g.pre) else log
                    walk(child, children[symbol], next_log)
        walk(tree, self.start, ())
        assert len(events) == len(self.ids) and max(map(int, paid)) == price
        return [events[p] for p in range(len(self.ids))], dict(
            design=tree[0], paths=len(events), charges=dict(paid), physical=dict(totals)), probes

    def negative(self, lower, price):
        if price == 0:
            assert lower is None
            return None
        cap = lower['threshold']
        assert cap == (self.g.maxcost if price is None else price - 1)
        checked = {}
        reasons = Counter()
        nodes = lower['nodes']
        stack = [(0, self.start)]
        while stack:
            k, state = stack.pop()
            assert type(k) is int and 0 <= k < len(nodes)
            if k in checked:
                assert state == checked[k]
                continue
            checked[k] = state
            phase, _, _, block, paid = state
            assert block and paid <= cap
            options = self.choices(state)
            assert sorted(entry[0] for entry in nodes[k]) == sorted(options)
            for label, *details in nodes[k]:
                assert type(label) is int
                move = options[label]
                if phase == self.end:
                    p, why = details
                    assert type(p) is int and p in block
                    w = self.g.worlds[self.ids[p]]
                    assert why and why == failure_label(self.g, w, move), (k, w, move, why)
                    reasons[why] += 1
                elif paid + move[2] > cap:
                    assert details == ['cost']
                    reasons['cost'] += 1
                else:
                    signal, nxt = details
                    child = self.advance(state, move)[signal]
                    stack.append((nxt, child))
        assert len(checked) == len(nodes)
        return dict(threshold=cap, states=len(checked), actions=sum(map(len, nodes)),
                    failures=dict(reasons))

    def fixed(self, records):
        g = self.g
        if len(g.pre + g.post) != 1:
            assert records is None
            return
        cap, = g.pre + g.post
        events = defaultdict(list)
        for i, w in enumerate(g.worlds):
            event = ()
            if g.post:
                receipt = self.receipt('B', i)
                event = divmod(receipt, 2)
            events[event].append(i)
        suites = {}
        for event, ids in events.items():
            for batch in menus(g.tests, cap):
                buckets = defaultdict(set)
                for i in ids:
                    y = (self.receipt('B', i), tuple(g.answers[i][q] for q in batch))
                    bad = {a for a in g.actions if g.failure(g.worlds[i], a)}
                    buckets[y].update(bad)
                suites[event, batch] = sum(len(x) == len(g.actions) for x in buckets.values())
        assert len(records) == len(suites)
        assert {(tuple(event), tuple(batch)): v for event, batch, v in records} == suites

    def differences(self, ref, candidate):
        """Count equal-optimum witness differences relative to the independent rule."""
        outcomes = Counter()
        d, root = ref['design'], ref['tree']
        for p, other in candidate.items():
            i = self.ids[p]
            w = self.g.worlds[i]
            node, trace = root, []
            for t in range(-1 if self.g.early else 0, self.end):
                if t in (-1, len(self.g.pre)):
                    sym = self.g.receipts[d][i]
                    # The E-left receipt nests an edge pair inside another pair.
                    sym = json.loads(json.dumps(sym))
                else:
                    qq = tuple(node['batch'])
                    trace.append(qq)
                    sym = [self.g.answers[i][q] for q in qq]
                    if t > len(self.g.pre) and self.g.late:
                        sym = []
                node, = [child for y, child in node['children'] if y == sym]
            cmd = node['command']
            if type(cmd) is list:
                cmd = tuple(cmd)
            price = self.g.setup[d] + sum(map(len, trace))
            independent = (d, tuple(trace), cmd, price, physical(self.g, w, cmd))
            for tag, x, y in zip(('design', 'batches', 'command', 'paid', 'physical'),
                                 independent, other):
                if x != y:
                    outcomes[tag] += 1
        return dict(outcomes)
