"""X27 finite common-controller checks. Run without flags to verify saved evidence."""
import gc
import gzip
import hashlib
import json
import platform
import sys
import time
import tracemalloc
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from itertools import combinations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
INF = 10**6  # strictly above all finite charges
LOCK = "e9932bf02e644a7eb0fa54bf733b92d7ff9eba1dafb5d9b63cfc4e64b5719097"


@dataclass(frozen=True)
class Case:
    id: str
    worlds: tuple  # (immutable input tuple, revision index, private invert flag)
    pre: tuple     # batch sizes
    post: int
    tests: int
    commands: int
    n: int = 0
    m: int = 0
    upgrade: int | None = None
    edges: tuple = ()

    @property
    def family(self):
        return self.id[0]

    @property
    def mode(self):
        return self.id.split("-")[-1]

    @property
    def intake(self):
        return len(self.pre) + 1

    @property
    def last(self):
        return self.intake + self.post + 1

    @property
    def bound(self):
        return (4 if self.family == "G" else 0) + (self.upgrade or 0) + min(
            self.tests, sum(self.pre) + self.post)

    def cap(self, i):
        return self.pre[i-1] if i < self.intake else 1


def cases():
    for n in (2, 3):
        for mode in ("base short double none late early dose right locker flip "
                     "low tie high rescue").split():
            p = {"short": n-1, "rescue": n-1, "double": 0, "none": 2*n}.get(mode, n)
            r = {"double": 2, "none": 0}.get(mode, 1)
            d = {"low": n-1, "tie": n, "high": n+1, "rescue": n}.get(mode)
            worlds = tuple(product(product(range(2), repeat=2*n), range(n),
                                   range(2 if mode == "flip" else 1)))
            yield Case(f"G{n}-{mode}", worlds, (1,)*p, r, 2*n, 8, n, upgrade=d)
    for tag, graph in (("T", ((0, 1), (0, 2), (1, 2))), ("S", ((0, 1), (0, 2)))):
        worlds = tuple(product(product(range(2), repeat=3), range(len(graph)), [0]))
        for mode, p, r in (("one", 2, 1), ("short", 1, 1), ("none", 3, 0),
                           ("double", 0, 2), ("left", 0, 1)):
            yield Case(f"E{tag}-{mode}", worlds, (1,)*p, r, 3, 2, edges=graph)
    for tag in ("common", "disjoint", "copy", "hull"):
        def admitted(x, e):
            if tag == "common":
                return x[2] == e*x[1]
            return tag == "hull" or x[2] == e
        worlds = tuple((x, e, 0) for x in product(range(2), repeat=3)
                       for e in (0, 1) if admitted(x, e))
        if tag in ("common", "disjoint"):
            for mode, pre in (("seq", (1, 1)), ("fixed", (2,))):
                yield Case(f"A-{tag}-{mode}", worlds, pre, 0, 2 if tag == "disjoint" else 3, 2)
        else:
            yield Case(f"A-{tag}", worlds, (1,), 0, 3, 2)
    for d, menus in ((2, {"fixed": (3,), "seq": (1, 1), "short": (2,)}),
                     (3, {"fixed": (7,), "two": (7, 7), "seq": (1, 1, 1),
                          "short": (2, 2), "fit": (1, 3)})):
        labels = [word for i in range(d) for word in product((0, 1), repeat=i)]
        worlds = tuple((bits, j, 0) for bits in product((0, 1), repeat=len(labels))
                       for j, word in enumerate(labels)
                       if all(bits[labels.index(word[:i])] == b for i, b in enumerate(word)))
        for mode, pre in menus.items():
            yield Case(f"R{d}-{mode}", worlds, pre, 0, len(labels), 2)
    for n, m, b in product((2, 3), (2, 3), (0, 1)):
        worlds = tuple((x, 0, 0) for x in product((0, 1), range(n), range(m)))
        for mode, cmds in (("verdict", 2), ("identity", 2*n*m), ("service", 1+n+m)):
            yield Case(f"V{n}{m}{b}-{mode}", worlds, (1,)*(n+m-1), 0, 1+n+m, cmds, n, m)


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length()-1
        mask -= low


# I. Physical tables for B2. Packed replies retain the original bit positions.
def table(c, w, command):
    x, e, invert = w
    if c.family == "G":
        a, s = divmod(command, 4)
        z = x[c.n+e] ^ invert
        if c.mode != "right" and s not in (0, 2+z):
            return "gate"
        if c.mode != "locker" and a != x[e]:
            return "delivery"
        if c.mode != "dose" and s not in (1, 2+z):
            return "dose"
        return None
    if c.family == "V":
        g, k, z = x
        if c.mode == "service":
            if command > c.n:
                return "work"
            if not command:
                return "refusal" if g else None
            if not g:
                return "unavailable"
            return None if command == k+1 else "delivery"
        value = g if c.mode == "verdict" else (g*c.n+k)*c.m+z
    elif c.family == "E":
        left, right = c.edges[e]
        value = x[left] ^ x[right]
    else:
        value = x[2 if c.mode in ("hull", "copy") else e]
    return None if command == value else "wrong"


def instrument(c, w):
    x, e, _ = w
    if c.family == "V":
        g, k, z = x
        read = g | (2 << k) | (2 << (c.n+z))
        return read, k if c.mode == "service" and c.id[3] == "1" else 0, 0
    read = sum(x[j] << j for j in range(c.tests))
    if c.mode == "left":
        return read, 2*e+x[c.edges[e][0]], 0
    return read, e, 2*e+x[e] if c.family == "G" else 0


def integrated(c):
    signals = [instrument(c, w) for w in c.worlds]
    score = [[table(c, w, q) for q in range(c.commands)] for w in c.worlds]
    menu = {cap: [a for a in range(1 << c.tests) if a.bit_count() <= cap]
            for cap in set(c.pre) | {1}}
    full = tuple(range(len(c.worlds)))
    # A state retains decision index, design, purchased mask, compatible world
    # IDs and remaining budget. The cover only needs these sufficient states.
    def trial(t):
        choices = {}
        def visit(i, d, bought, cell, balance):
            state = (i, d, bought, cell, balance)
            if state in choices:
                return choices[state][0]
            failure = []
            if i == c.last:
                for q in range(c.commands):
                    for w in cell:
                        if score[w][q]:
                            failure.append([q, w, score[w][q]])
                            break
                    else:
                        choices[state] = (True, [q])
                        return True
            else:
                if not i:
                    actions = [0, 1] if c.upgrade is not None else [0]
                elif i == c.intake:
                    actions = [0]
                else:
                    actions = [a for a in menu[c.cap(i)] if not a & bought]
                for a in actions:
                    if not i:
                        cost = (4 if c.family == "G" else 0) + (c.upgrade or 0)*a
                    else:
                        cost = a.bit_count()
                    if cost > balance:
                        failure.append([a, "cost"])
                        continue
                    children = {}
                    for w in cell:
                        if i == 0:
                            y = c.worlds[w][1] if c.mode == "early" else 0
                        elif i == c.intake:
                            y = signals[w][1+d]
                        elif i > c.intake and c.mode == "late":
                            y = 0
                        else:
                            y = a & signals[w][0]
                        children.setdefault(y, []).append(w)
                    continuation = []
                    for y, group in children.items():
                        child = (i+1, d if i else a, bought | (a if i else 0),
                                 tuple(group), balance-cost)
                        if not visit(*child):
                            failure.append([a, y, child])
                            break
                        continuation.append([y, child])
                    else:
                        choices[state] = (True, [a, continuation])
                        return True
            choices[state] = (False, failure)
            return False

        root = (0, 0, 0, full, t)
        yes = visit(*root)
        # Retain precisely the reachable proof. Positive trees need every reply,
        # the lower DAG needs one adverse reply or immediate loss per command.
        if yes:
            def unpack(state):
                step = choices[state][1]
                if len(step) == 1:
                    return step
                return [step[0], [[y, unpack(ch)] for y, ch in step[1]]]
            proof = unpack(root)
        else:
            refs, pool = {}, []
            def number(state):
                if state not in refs:
                    node = []
                    refs[state] = len(pool)
                    pool.append(node)
                    for row in choices[state][1]:
                        if state[0] == c.last or len(row) == 2:
                            node.append(row)
                        else:
                            node.append([row[0], row[1], number(row[2])])
                return refs[state]
            number(root)
            proof = {"threshold": t, "nodes": pool}
        count = len(choices)
        choices.clear()
        return yes, proof, count

    log, lower = [], None
    for t in range(c.bound+1):
        win, proof, states = trial(t)
        log.append([t, win, states])
        if win:
            return t, proof, lower, log
        lower = proof
    return INF, None, lower, log


# II. Extensive-form minimax. No transposition table. Every active branch
# carries its public history and list of assignments. Each hypothesis stores
# its available answer vector, receipt and set of acceptable terminal actions.
def histories(c):
    def scenario(w):
        x, e, change = w
        before = e if c.mode == "early" else 0
        normal = upgraded = e
        readings = x[:c.tests]
        if c.family == "G":
            upgraded = e*2+x[e]
            key = x[e+c.n] if not change else 1-x[e+c.n]
            routes = [x[e]] if c.mode != "locker" else [0, 1]
            settings = [key+2]
            if c.mode == "right":
                settings.append(1)
            if c.mode == "dose":
                settings.append(0)
            final = {4*k+s for k in routes for s in settings}
        elif c.family == "V":
            g, k, z = x
            readings = (g,) + tuple(int(k == j) for j in range(c.n)) + tuple(
                int(z == j) for j in range(c.m))
            if c.mode == "service":
                normal = k if c.id[3] == "1" else 0
                final = {1+k if g else 0}
            elif c.mode == "identity":
                final = {z+c.m*k+c.n*c.m*g}
            else:
                final = {g}
        elif c.family == "E":
            a, b = c.edges[e]
            if c.mode == "left":
                normal = 2*e+x[a]
            final = {int(x[a] != x[b])}
        else:
            final = {x[-1] if c.id in ("A-copy", "A-hull") else x[e]}
        return (before, normal, upgraded, readings, final)

    nodes = 0
    def minimax(path, active, remaining):
        nonlocal nodes
        nodes += 1
        i = len(path)
        if i == c.last:
            acceptable = active[0][-1].copy()
            for entry in active[1:]:
                acceptable.intersection_update(entry[-1])
                if not acceptable:
                    return INF, None
            return 0, [min(acceptable)]

        if i == 0:
            alternatives = [(0, 4 if c.family == "G" else 0, ())]
            if c.upgrade is not None:
                alternatives.append((1, 4+c.upgrade, ()))
        elif i == c.intake:
            alternatives = [(0, 0, ())]
        else:
            alternatives = [(0, 0, ())]
            # In a run of identical single slots all idle time can be padded
            # at its end. No test is forced and no event occurs inside the run.
            sequential = (i < c.intake and all(b == 1 for b in c.pre)) or i > c.intake
            idle_suffix = sequential and i not in (1, c.intake+1) and path[-1][0] == 0
            if not idle_suffix and not (i > c.intake and c.mode == "late"):
                for count in range(1, min(len(remaining), c.cap(i))+1):
                    for subset in combinations(remaining, count):
                        alternatives.append((sum(1 << j for j in subset), count, subset))

        best, witness = INF, None
        for cmd, fee, subset in alternatives:
            if fee >= best:
                continue
            branches = {}
            for entry in active:
                if not i:
                    reply = entry[0]
                elif i == c.intake:
                    reply = entry[1+path[0][0]]
                else:
                    reply = sum(entry[3][j] << j for j in subset)
                branches.setdefault(reply, []).append(entry)
            if subset and len(branches) == 1:
                continue  # known batch can be simulated without payment
            rest = tuple(j for j in remaining if j not in subset)
            worst, responses = 0, []
            for reply, assignments in branches.items():
                value, subpolicy = minimax(path+((cmd, reply),), assignments, rest)
                worst = max(worst, value)
                if worst + fee >= best:
                    break
                responses.append([reply, subpolicy])
            else:
                best, witness = fee+worst, [cmd, responses]
        return best, witness

    value, witness = minimax((), [scenario(w) for w in c.worlds], tuple(range(c.tests)))
    return value, witness, nodes


# III. Robust graph. Build positive-test sets and acceptable-command sets
# over worlds as integers. Propagate reachable information sets forwards,
# then assign costs backwards with min at control and max at environment.
def robust(c):
    rows = [0]*c.tests
    allowed = [0]*c.commands
    setup, report = {}, [{}, {}]
    for j, (x, e, flag) in enumerate(c.worlds):
        unit = 1 << j
        initial = e if c.id.endswith("-early") else 0
        setup[initial] = setup.get(initial, 0) | unit
        ordinary, plus = e, e
        if c.family == "V":
            g, k, z = x
            positives = {1+k, 1+c.n+z}
            if g:
                positives.add(0)
            ordinary = k*int(c.id[3]) if c.mode == "service" else 0
        else:
            positives = {l for l in range(c.tests) if x[l]}
            if c.family == "G":
                plus = (e << 1) | x[e]
            if c.family == "E" and c.mode == "left":
                ordinary = (e << 1) | x[min(c.edges[e])]
        for l in positives:
            rows[l] |= unit
        for partition, symbol in zip(report, (ordinary, plus)):
            partition[symbol] = partition.get(symbol, 0) | unit
        for command in range(c.commands):
            if c.family == "G":
                route, setting = command >> 2, command & 3
                actual = 2 + ((x[c.n+e]+flag) % 2)
                eligible = (setting == actual or
                            (c.mode == "dose" and setting == 0) or
                            (c.mode == "right" and setting == 1))
                ok = eligible and (route == x[e] or c.mode == "locker")
            elif c.family == "V":
                if c.mode == "service":
                    ok = ((command == 0 and not g) or
                          (1 <= command <= c.n and g and command-1 == k))
                elif c.mode == "verdict":
                    ok = command == g
                else:
                    ok = (command // (c.m*c.n), (command // c.m) % c.n, command % c.m) == x
            elif c.family == "E":
                ok = sum(x[l] for l in c.edges[e]) % 2 == command
            else:
                ok = x[2 if c.id in ("A-copy", "A-hull") else e] == command
            if ok:
                allowed[command] |= unit

    # Each arc group lists a fee and all possible nonempty observations.
    root = ((1 << len(c.worlds))-1, 0, 0)
    level, layers, arcs = {root}, [], 0
    for i in range(c.last):
        later, graph = set(), {}
        for cell, chosen, design in level:
            groups = []
            if i == 0:
                for a in range(1 + int(c.upgrade is not None)):
                    fee = 4 + a*(c.upgrade or 0) if c.family == "G" else 0
                    groups.append((a, fee, [(y, (b, 0, a)) for y, b in setup.items()]))
            elif i == c.intake:
                groups.append((0, 0, [(y, (b & cell, chosen, design))
                                      for y, b in report[design].items() if b & cell]))
            else:
                available = ((1 << c.tests)-1) ^ chosen
                mask = available
                while True:
                    if mask.bit_count() <= c.cap(i):
                        split = [(0, cell)]
                        if i < c.intake or c.mode != "late":
                            for l in bits(mask):
                                split = [(y | response, part) for y, old in split
                                         for response, part in ((0, old & ~rows[l]),
                                                                (1 << l, old & rows[l])) if part]
                        groups.append((mask, mask.bit_count(), [(y, (b, chosen | mask, design))
                                                                for y, b in split]))
                    if not mask:
                        break
                    mask = (mask-1) & available
            graph[cell, chosen, design] = groups
            for _, _, outcomes in groups:
                assert outcomes
                later.update(child for _, child in outcomes)
                arcs += len(outcomes)
        level = later
        layers.append(graph)

    policy, value = {}, {}
    for state in level:
        q = next((q for q, ok in enumerate(allowed) if not state[0] & ~ok), None)
        value[state] = INF if q is None else 0
        policy[c.last, state] = q
    for i in reversed(range(c.last)):
        prev = {}
        for s, groups in layers[i].items():
            best = INF
            for act, fee, outs in groups:
                price = fee + max(value[nxt] for _, nxt in outs)
                if price < best:
                    best = price
                    policy[i, s] = (act, outs)
            prev[s] = best
        value = prev

    def unfold(i, s):
        step = policy[i, s]
        if i == c.last:
            return [step]
        return [step[0], [[y, unfold(i+1, child)] for y, child in step[1]]]

    return (value[root], None if value[root] == INF else unfold(0, root),
            {"states": sum(map(len, layers))+len(level), "arcs": arcs})


# IV. Evidence checker. Reconstruct the public tree from raw inputs. No calls
# to solver transitions, scores or policies except the certificate being read.
def assess(c, w, cmd):
    x, e, hidden = w
    out = Counter()
    if c.family == "G":
        locker = cmd // 4
        s = ("A", "B", 0, 1)[cmd % 4]
        actual = int(bool(x[c.n+e]) != bool(hidden))
        licensed = c.mode == "right" or s == "A" or s == actual
        if not licensed:
            return "gate", out
        out["dispatched"] = 1
        out["work"] = 2
        out["lamp"] = 1
        out["designated"] = int(locker == x[e])
        out["harm"] = int(not (s == "B" or s == actual))
        out["dose"] = 2*out["harm"]
        if c.mode != "locker" and not out["designated"]:
            return "delivery", out
        if out["dose"] > 1 and c.mode != "dose":
            return "dose", out
        out["completed"] = 1
    elif c.family == "V":
        g, route, archive = x
        if c.mode == "service":
            out["work"] = 1
            if cmd > c.n:
                out["work"] += 3
                return "work", out
            if cmd == 0:
                out["negative"] = 1
                if g:
                    return "refusal", out
            else:
                if not g:
                    return "unavailable", out
                out["work"] += 1
                out["dispatched"] = 1
                if cmd != route+1:
                    return "delivery", out
                out["completed"] = 1
        else:
            out["classification"] = 1
            if c.mode == "identity":
                quotient, z = divmod(cmd, c.m)
                if (*divmod(quotient, c.n), z) != x:
                    return "wrong", out
            elif cmd != g:
                return "wrong", out
    else:
        out.update(work=2, dispatched=1)
        if c.family == "E":
            a, b = c.edges[e]
            correct = (x[a]+x[b]+cmd) % 2 == 0
        elif c.mode in ("copy", "hull"):
            correct = cmd == x[2]
        else:
            correct = cmd == x[e]
        if not correct:
            return "wrong", out
        out["completed"] = 1
    return None, out


def audit(c, price, tree, rejection=None):
    def legal(i, mask):
        if i == 0:
            return {0} if c.upgrade is None else {0, 1}
        if i == len(c.pre)+1:
            return {0}
        if i == c.last:
            return set(range(c.commands))
        size = c.pre[i-1] if i <= len(c.pre) else 1
        return {a for a in range(2**c.tests) if not a & mask and bin(a).count("1") <= size}

    def fee(i, action):
        if i == 0:
            return (4 if c.id.startswith("G") else 0) + (c.upgrade if action == 1 else 0)
        return bin(action).count("1")

    def observe(i, action, d, w):
        x, e, _ = w
        if i == 0:
            return e if c.mode == "early" else 0
        if i == len(c.pre)+1:
            if c.family == "V":
                return x[1] if c.id.endswith("1-service") else 0
            if d:
                return 2*e+x[e]
            if c.family == "E" and c.id.endswith("left"):
                return 2*e + x[c.edges[e][0]]
            return e
        if c.mode == "late" and i > len(c.pre)+1:
            return 0
        result = 0
        for q in range(c.tests):
            if action & 2**q:
                if c.family != "V" or q == 0:
                    bit = x[q]
                elif q <= c.n:
                    bit = int(x[1]+1 == q)
                else:
                    bit = int(x[2] == q-1-c.n)
                result += bit*2**q
        return result

    def groups(i, a, d, cell):
        children = {}
        for j in cell:
            reply = observe(i, a, d, c.worlds[j])
            children.setdefault(reply, []).append(j)
        return {y: tuple(b) for y, b in children.items()}

    root = tuple(range(len(c.worlds)))
    records, totals, payments, visits = [], Counter(), Counter(), set()
    def follow(node, i, d, mask, cell, paid):
        assert cell and paid <= price
        a = node[0]
        assert a in legal(i, mask)
        if i == c.last:
            assert len(node) == 1
            for j in cell:
                violation, actual = assess(c, c.worlds[j], a)
                assert violation is None and actual["work"] <= 2 and j not in visits
                visits.add(j)
                payments[paid] += 1
                totals.update(actual)
                records.append([j, paid, a, dict(actual)])
            return
        choices = dict(node[1])
        branches = groups(i, a, d, cell)
        assert len(choices) == len(node[1]) and choices.keys() == branches.keys()
        for y, subcell in branches.items():
            follow(choices[y], i+1, a if not i else d, (mask | a) if i else 0,
                   subcell, paid+fee(i, a))

    summary = {}
    if price < INF:
        follow(tree, 0, 0, 0, root, 0)
        assert len(visits) == len(root) and max(payments) == price
        summary.update(paths=len(visits), charges={str(p): k for p, k in payments.items()},
                       physical=dict(totals), design=tree[0])
    else:
        assert tree is None
    if rejection is not None:
        threshold, nodes = rejection["threshold"], rejection["nodes"]
        assert threshold == (c.bound if price == INF else price-1)
        certified, reasons = {}, Counter()
        def refute(num, i, d, bought, cell, paid):
            assert cell and paid <= threshold and 0 <= num < len(nodes)
            # Sharing is valid only for exactly the same sufficient state.
            key = (i, d, bought, cell, paid)
            if num in certified:
                assert certified[num] == key
                return
            certified[num] = key
            choices = nodes[num]
            expected = legal(i, bought)
            assert {r[0] for r in choices} == expected and len(choices) == len(expected)
            for row in choices:
                a = row[0]
                if i == c.last:
                    a, index, reason = row
                    assert index in cell and reason and assess(c, c.worlds[index], a)[0] == reason
                    reasons[reason] += 1
                elif paid+fee(i, a) > threshold:
                    assert row == [a, "cost"]
                    reasons["cost"] += 1
                else:
                    a, y, child = row
                    active = groups(i, a, d, cell)[y]
                    refute(child, i+1, a if not i else d, (bought | a) if i else 0,
                           active, paid+fee(i, a))
        refute(0, 0, 0, 0, root, 0)
        assert len(certified) == len(nodes)
        summary["rejection"] = {"threshold": threshold, "states": len(nodes),
                                "actions": sum(map(len, nodes)), "failures": dict(reasons)}
    return summary, sorted(records)


def tiny(c):
    """One purchase window. Exhaustively tabulate collisions for every suite."""
    if len(c.pre)+c.post != 1:
        return None
    assert c.family in ("A", "E", "R")
    block = {}
    for x, e, _ in c.worlds:
        if c.family == "E":
            i, j = c.edges[e]
            record, target = (e, x[i]), abs(x[i]-x[j])
        else:
            record = (e,)
            target = x[2] if c.id in ("A-copy", "A-hull") else x[e]
        block.setdefault(record if c.post else (), []).append((x, record, target))
    data, worst = [], 0
    for event, rows in block.items():
        best = INF
        for count in range(1+(c.pre or (1,))[0]):
            for tests in combinations(range(c.tests), count):
                observations = {}
                for x, receipt, target in rows:
                    signature = (receipt, tuple(x[q] for q in tests))
                    observations.setdefault(signature, set()).add(target)
                bad = sum(len(values) > 1 for values in observations.values())
                if not bad:
                    best = min(best, count)
                data.append([list(event), list(tests), bad])
        worst = max(worst, best)
    return worst, data


def prediction(c):
    f, mode = c.family, c.mode
    if f == "G":
        if mode in ("short", "late", "flip"):
            return INF
        if mode in ("early", "double"):
            return 6
        if mode in ("dose", "locker", "right"):
            return 5
        if mode == "none":
            return 4+2*c.n
        return 5 + min(c.n, c.upgrade or c.n)
    if f == "E":
        tau = min(len(s) for k in range(4) for s in combinations(range(3), k)
                  if all(set(s).intersection(edge) for edge in c.edges))
        return {"double": 2, "left": 1, "none": 3}.get(
            mode, tau+1 if len(c.pre) >= tau else INF)
    if f == "A":
        return {"copy": 0, "hull": 1}.get(mode, 2)
    if f == "R":
        return {"short": INF, "fixed": c.tests, "seq": int(c.id[1])}.get(mode, 4)
    return {"verdict": 1, "identity": c.n+c.m-1,
            "service": 1 if c.id[3] == "1" else c.n}[mode]


def measure(fn, c):
    gc.collect()
    tracemalloc.start()
    start = time.perf_counter_ns()
    result = fn(c)
    elapsed = time.perf_counter_ns()-start
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    return result, {"wall_ns": elapsed, "peak_bytes": peak}


def encoded(x):
    return (json.dumps(x, sort_keys=True, separators=(",", ":"), allow_nan=False)+"\n").encode()


def cost(v):
    return v if v < INF else None


def digest(p):
    return hashlib.sha256((HERE / p).read_bytes()).hexdigest()


def solve(c):
    assert c.worlds and len(set(c.worlds)) == len(c.worlds) and c.bound < INF
    (a, policy, negative, trials), t1 = measure(integrated, c)
    (b, path, visited), t2 = measure(histories, c)
    (g, graph, sizes), t3 = measure(robust, c)
    check = tiny(c)
    policies = {"integrated": policy, "history": path, "game": graph}
    values = {"integrated": a, "history": b, "game": g, "prediction": prediction(c)}
    if check is not None:
        values["tiny"] = check[0]
    assert (negative is None) == (a == 0)
    verified, records = {}, {}
    for name, tree in policies.items():
        verified[name], records[name] = audit(c, values[name], tree,
                                              negative if name == "integrated" else None)
    certificate = {"id": c.id, "worlds": c.worlds, "policies": policies,
                   "paths": records, "lower": negative, "fixed_suites": check[1] if check else None}
    row = {"id": c.id, "price": cost(a), "prices": {k: cost(v) for k, v in values.items()},
           "worlds": len(c.worlds), "pre": c.pre, "post": c.post, "design_extra": c.upgrade,
           "all_equal": len(set(values.values())) == 1, "checked": verified,
           "trials": trials, "history_nodes": visited, "game": sizes,
           "certificate_sha256": hashlib.sha256(encoded(certificate)).hexdigest(),
           "resources": {"integrated": t1, "history": t2, "game": t3}}
    return row, certificate


def main(record):
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    assert digest("PROTOCOL.md") == LOCK
    inputs = list(cases())
    assert len(inputs) == len({c.id for c in inputs}) == 76
    raw, evidence, metadata = (HERE / n for n in ("results.jsonl", "certificates.jsonl.gz", "run.json"))
    start = datetime.now(timezone.utc).isoformat()
    if record:
        assert all(not f.exists() for f in (raw, evidence, metadata))
    else:
        run = json.loads(metadata.read_bytes())
        for filename, sha in run["sha256"].items():
            assert digest(filename) == sha, filename
    matched, finite, tiny_rows, count = 0, 0, 0, 0
    with raw.open("xb" if record else "rb") as rows, gzip.open(
            evidence, "xb" if record else "rb") as archive:
        for c in inputs:
            row, proof = solve(c)
            if record:
                rows.write(encoded(row))
                rows.flush()
                archive.write(encoded(proof))
            else:
                saved = json.loads(rows.readline())
                row.pop("resources")
                saved.pop("resources")
                assert encoded(saved) == encoded(row), c.id
                assert archive.readline() == encoded(proof), c.id
            matched += row["all_equal"]
            finite += row["price"] is not None
            tiny_rows += "tiny" in row["prices"]
            count += row["worlds"]
            if record:
                print(c.id, row["prices"], flush=True)
        if not record:
            assert not rows.readline() and not archive.readline()
    if record:
        data = {"started_utc": start, "finished_utc": datetime.now(timezone.utc).isoformat(),
                "python": platform.python_version(), "system": platform.system(),
                "machine": platform.machine(), "sha256": {p: digest(p) for p in
                ("PROTOCOL.md", "solve.py", raw.name, evidence.name)}}
        with metadata.open("xb") as output:
            output.write(encoded(data))
    print(f"X27 {matched}/{len(inputs)} exact, feasible {finite}, infeasible {len(inputs)-finite}, "
          f"tiny {tiny_rows}, world rows {count}, certificates verified")
    assert matched == len(inputs)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--record"]):
        raise SystemExit("python -I -B solve.py [--record]")
    main(bool(sys.argv[1:]))

