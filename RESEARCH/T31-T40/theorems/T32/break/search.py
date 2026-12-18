"""Blind T32 falsifier. Python 3.10+, standard library. Prints canonical JSON."""
from hashlib import sha256
from itertools import product
from collections import Counter
import json

BITS = (0, 1)
PLANS = tuple(product(BITS, repeat=3))
TABLES = sorted(product(range(4), repeat=4),
                key=lambda T: (sum(x.bit_count() for x in T), T))
MUTANTS = ('see_hidden_letter', 'forget_public_letter', 'split_all_prefixes',
           'skip_drain', 'pool_cost_maxima', 'reset_installation',
           'drop_illegal_starts', 'assume_service_is_free')


def plays(R, G, cap, public, plan):
    """Forward paths of one complete policy. Stop on the first fault."""
    a, x, y = plan
    for c in BITS:
        row = R[2*c+a]
        if row == 0:
            yield dict(C=c, a=a, costs=[0], result='illegal')
            continue
        for w in BITS:
            if not (row >> w) & 1:
                continue
            o = w if public else 0
            d = (x, y)[o]
            costs = [1 + (a ^ c), 2 - c]
            p = dict(C=c, a=a, w=w, o=o, d=d, costs=costs, pending=a ^ w)
            if sum(costs) > cap:
                yield dict(p, result='overspend')
                continue
            service = bool(G[2*c+(a ^ w)] & (1 << d))
            p.update(service=service, costs=costs + [0])
            if a == 1 and w == 1 and d == 0:
                yield dict(p, result='unsafe_drain')
            elif not service:
                yield dict(p, result='no_work')
            else:
                yield dict(p, result='win')


def exhaustive(R, G, cap, public):
    """No predecessor, prune one policy only after witnessing its failure."""
    answer = 0
    for index, (a, x, y) in enumerate(PLANS):
        loses = False
        for c in BITS:
            row = R[2*c+a]
            if row == 0 or 1+(a ^ c)+2-c > cap:
                loses = True
                break
            for w in BITS:
                if row & (1 << w):
                    d = y if public and w else x
                    if (a and w and not d) or not G[2*c+(a ^ w)] & (1 << d):
                        loses = True
                        break
            if loses:
                break
        if not loses:
            answer |= 1 << index
    return answer


def requirements(R, cap, public, flaw='exact'):
    """Group all reachable hidden prefixes by observation.

    Each record is (letter, goal-row, nonhazardous final command mask).
    An empty record list here is an excluded first command.
    """
    if flaw == 'see_hidden_letter':
        public = True
    if flaw == 'forget_public_letter':
        public = False
    by_action = []
    for a in BITS:
        rows = (R[a], R[2+a])
        if 0 in rows and flaw != 'drop_illegal_starts':
            by_action.append([])
            continue
        records = []
        for start, row in enumerate(rows):
            for w in BITS:
                if not row & (1 << w):
                    continue
                o = int(public and w)
                # No contingent command can tolerate drain conflict on d=0.
                mask = 2 if (a, w) == (1, 1) and flaw != 'skip_drain' else 3
                for end in BITS if flaw == 'reset_installation' else (start,):
                    paid = 1 if a == start else 2
                    fee = 1 if end else 2
                    if flaw == 'pool_cost_maxima':
                        paid, fee = 2, 2
                    if flaw == 'assume_service_is_free':
                        fee = 0
                    records.append((o, 2*end+int(a != w),
                                    mask if paid+fee <= cap else 0))
        by_action.append(records)
    return by_action


# Bits 2*x+y describe a pair of second commands for letters 0 and 1.
PAIR = [[sum(1 << (2*x+y) for x, y in product(BITS, repeat=2)
             if (mx >> x) & (my >> y) & 1)
         for my in range(4)] for mx in range(4)]


def predecessor(require, G):
    answer = 0
    for a, records in enumerate(require):
        if not records:
            continue
        ok = [3, 3]  # Unreachable letter slots in a complete plan are arbitrary.
        for o, k, allowed in records:
            ok[o] &= G[k] & allowed
        answer |= PAIR[ok[0]][ok[1]] << (4*a)
    return answer


def private_choice(require, G):
    return any(records and all(G[k] & m for _, k, m in records)
               for records in require)


def explain(R, G, cap, public, true, wrong):
    plans = []
    for i, plan in enumerate(PLANS):
        trace = list(plays(R, G, cap, public, plan))
        if bool((true >> i) & 1) != all(p['result'] == 'win' for p in trace):
            raise RuntimeError('path extractor disagrees')
        plans.append(dict(plan=plan, paths=trace))
    return dict(R=R, G=G, cap=cap, public=public, exact_win=bool(true),
                exact_mask=true, mutant_win=bool(wrong), policies=plans)


def search():
    tally = Counter()
    changes = {m: {'false_positive': 0, 'false_negative': 0} for m in MUTANTS}
    minimal = {}
    digest = sha256()
    for R in TABLES:
        for cap, public in product((2, 3, 4), (False, True)):
            tables = {m: requirements(R, cap, public, m)
                      for m in ('exact',) + MUTANTS}
            for G in TABLES:
                direct = exhaustive(R, G, cap, public)
                calc = predecessor(tables['exact'], G)
                if direct != calc:
                    raise RuntimeError((R, G, cap, public, direct, calc))
                digest.update(bytes([direct]))
                tally[direct.bit_count()] += 1
                for flaw in MUTANTS:
                    req = tables[flaw]
                    wrong = (private_choice(req, G) if flaw == 'split_all_prefixes'
                             else bool(predecessor(req, G)))
                    if wrong != bool(direct):
                        field = 'false_positive' if wrong else 'false_negative'
                        changes[flaw][field] += 1
                        if flaw not in minimal:
                            minimal[flaw] = explain(R, G, cap, public, direct, wrong)
    if set(minimal) != set(MUTANTS) or sum(tally.values()) != 393216:
        raise RuntimeError('coverage failure')
    return dict(games=sum(tally.values()), exhaustive_policy_count=8*sum(tally.values()),
                games_by_winning_policy_count=dict(tally),
                mask_stream_sha256=digest.hexdigest(), errors=changes,
                first_witnesses=minimal)


def flat():
    # A row is a nonempty subset of safe useful commands. Refusal never wins.
    counts = {}
    for n in range(1, 4):
        useful = range(1, 2**n)
        cases = Counter()
        for rows in product(useful, repeat=n):
            works = {a for a in range(n) if all(r & (1 << a) for r in rows)}
            cases['total'] += 1
            cases['joint_losses'] += int(not works)
            cases['minimal_losses'] += int(not works and all(
                any(all(rows[j] & (1 << a) for j in range(n) if j != i)
                    for a in range(n)) for i in range(n)))
        counts[n] = dict(cases)
    return counts


if __name__ == '__main__':
    print(json.dumps(dict(flat=flat(), delayed=search()), indent=2, sort_keys=True))
