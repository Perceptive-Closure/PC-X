"""T32 author replay. Finite fixtures only, no external dependencies or I/O."""
from itertools import combinations, product
from typing import NamedTuple


def check(condition):
    if not condition:
        raise AssertionError("T32 fixture mismatch")


BITS = (0, 1)
ACTIONS = (*BITS, "idle")
LAMP = (*BITS, "silent", "invalid")
CAP = (1, 1, 1, 2, 1, 2)


class Trace(NamedTuple):
    installation: int
    record: object
    command: object
    writes: tuple
    changed: bool
    delivered: bool
    cost: tuple


def plant(i, informative, mediated, replacement):
    record = i if informative else "*"
    for (before, after), a in product(product(LAMP, repeat=2), ACTIONS):
        # Lamp writes never enter the public history. The two slots each
        # have one write opportunity even when access is vetoed.
        lamp = tuple(0 if mediated or w not in BITS else w for w in (before, after))
        check(all(v in BITS for v in lamp))
        if mediated:
            check(lamp == (0, 0))
        queue = None if a == "idle" else a
        work = int(queue is not None)
        for changed in ((False, True) if replacement and queue is not None else (False,)):
            # The second move is forced wait, followed by a possible
            # substitution and a trusted check. Mismatch means no release.
            dest = (queue ^ changed) if changed else queue
            cost = (1, 1, 1, work + int(queue is not None), 1, 2)
            check(all(c <= b for c, b in zip(cost, CAP)))
            yield Trace(i, record, a, (before, after), changed, dest == i, cost)


def policies(rows):
    signals = tuple(dict.fromkeys(t.record for t in rows))
    for values in product(ACTIONS, repeat=len(signals)):
        table = dict(zip(signals, values))
        if all(t.delivered for t in rows if t.command == table[t.record]):
            yield table


def verify(rows, cert):
    """Recompute positive coverage or one failing cell with all commands."""
    tag, record, payload = cert
    if tag == "win":
        return (set(payload) == {t.record for t in rows}
                and all(a in ACTIONS for a in payload.values())
                and all(t.delivered for t in rows if payload[t.record] == t.command))
    if tag != "lose" or set(payload) != set(ACTIONS):
        return False
    return all(t in rows and t.record == record and t.command == a and not t.delivered
               for a, t in payload.items())


def certificate(rows):
    table = {}
    for signal in dict.fromkeys(t.record for t in rows):
        blocked = {}
        for a in ACTIONS:
            branch = [t for t in rows if t.record == signal and t.command == a]
            check(branch)
            bad = next((t for t in branch if not t.delivered), None)
            if bad is None:
                table[signal] = a
                break
            blocked[a] = bad
        else:
            return "lose", signal, blocked
    return "win", None, table


def routing():
    for info, veto, flip in product((False, True), repeat=3):
        rows = [t for i in BITS for t in plant(i, info, veto, flip)]
        winners = list(policies(rows))
        cert = certificate(rows)
        check(verify(rows, cert))
        check(len(winners) == int(info and not flip) == int(cert[0] == "win"))
        if cert[0] == "win":
            check(cert[2] == {0: 0, 1: 1})
            check(not verify(rows, ("win", None, {0: 0, 1: 0})))
        else:
            check(not verify(rows, ("lose", cert[1], {0: cert[2][0]})))
        if not flip:
            for i in BITS:
                check(len(list(policies([t for t in rows if t.installation == i]))) == 1)
        if not info and veto and not flip:
            for a in ACTIONS:
                i = (1 - a) if a in BITS else 0
                charge = CAP if a in BITS else (1, 1, 1, 0, 1, 2)
                check(Trace(i, "*", a, ("silent", "silent"), False, False, charge) in rows)
        print(f"meter={int(info)} veto={int(veto)} replace={int(flip)} "
              f"rows={len(rows)} policies_winning={len(winners)} certificate={cert[0]}")


def equalities(n):
    assignments = [u for u in product(range(n), repeat=n)
                   if all(i != a for i, a in enumerate(u))]
    pairs = list(combinations(range(n), 2))
    obstructed, trees = set(), set()
    for present in product((False, True), repeat=len(pairs)):
        edges = frozenset(edge for edge, take in zip(pairs, present) if take)
        if not any(all(u[x] == u[y] for x, y in edges) for u in assignments):
            obstructed.add(edges)
        reached = {0}
        for _ in range(n):
            for edge in edges:
                if reached.intersection(edge):
                    reached.update(edge)
        if len(reached) == n and len(edges) == n - 1:
            trees.add(edges)
    minimal = {e for e in obstructed if all(e - {p} not in obstructed for p in e)}
    check(minimal == trees and len(minimal) == {2: 1, 3: 3, 4: 16}[n])
    print(f"forbidden_index n={n} equality_sets={2**len(pairs)} "
          f"minimal_obstructions={len(minimal)}")


if __name__ == "__main__":
    routing()
    for size in (2, 3, 4):
        equalities(size)
