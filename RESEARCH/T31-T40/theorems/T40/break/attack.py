"""T40 blind finite attack. Python 3.10+. Standard library only."""
import json
from fractions import Fraction
from functools import cache
from itertools import combinations, product

def powerset(s):
    for i in range(len(s) + 1):
        yield from combinations(s, i)

def catalog(q, d):
    # A revision v fixes the strict ancestors of v. No other restrictions.
    vertices = [v for i in range(d) for v in product(range(q), repeat=i)]
    inputs = list(product(range(q), repeat=len(vertices)))
    targets = []
    for x in inputs:
        path, v = {}, ()
        for _ in range(d):
            i = vertices.index(v)
            path[i] = x[i]
            v += (x[i],)
        targets.append(path)
    all_ids = tuple(range(len(inputs)))
    @cache
    def split(ids, batch):
        groups = {}
        for j in ids:
            key = tuple(inputs[j][i] for i in batch)
            groups.setdefault(key, []).append(j)
        return tuple(tuple(g) for g in groups.values())

    @cache
    def remaining(ids):
        values = [set() for v in vertices]
        for j in ids:
            for i, val in targets[j].items():
                values[i].add(val)
        return tuple(i for i, vals in enumerate(values) if len(vals) > 1)

    @cache
    def solve(ids, caps):
        # Uniform x. Each x permits d revisions and is equally weighted.
        if not remaining(ids):
            return (0, Fraction(0), (), ())
        # Allow idle rounds. Skip constant tests (already known).
        if not caps:
            return None
        unknown = [i for i in range(len(vertices)) if len(split(ids, (i,))) > 1]
        best = mean = None
        for batch in powerset(unknown):
            k = len(batch)
            if k > caps[0]:
                continue
            groups = split(ids, batch)
            if len(caps) == 1 and any(remaining(g) for g in groups):
                continue
            scores = [solve(g, caps[1:]) for g in groups]
            if None in scores:
                continue
            h = k + max(row[0] for row in scores)
            a = k + sum(len(g)*row[1] for row, g in zip(scores, groups))/len(ids)
            best = min(best or (h, batch), (h, batch))
            mean = min(mean or (a, batch), (a, batch))
        if best is not None:
            return best[0], mean[0], best[1], mean[1]

    rows = []
    for caps in [(len(vertices),)*r for r in range(1, d+1)] + (
            [(2, 2), (3, 1), (1, 3)] if (q, d) == (2, 3) else []):
        answer = solve(all_ids, caps)
        trace, ids, tail = [], all_ids, caps
        if answer:
            while remaining(ids):
                batch = solve(ids, tail)[2]
                groups = split(ids, batch)
                tail = tail[1:]
                ids = max(groups, key=lambda g: solve(g, tail)[0])
                trace.append([batch, [inputs[ids[0]][i] for i in batch]])
        example = inputs[ids[0]]
        revision = list(targets[ids[0]])[-1]
        rows.append(dict(caps=caps, optimum=None if not answer else dict(
            worst=answer[0], average=str(answer[1]), first_average=answer[3],
            worst_trace=trace, x=example, revision=revision, submit=example[revision])))
    # Attack a speculative batch with both children read before the root.
    probe = None
    if (q, d) == (2, 3):
        ids = split(all_ids, (1, 2))[0]
        probe = dict(tests=[1, 2], answers=[0, 0], unresolved=remaining(ids))
    return dict(q=q, d=d, vertices=vertices, outcomes=rows, probe=probe)

def graphs():
    vs = tuple(range(3))
    for edges in powerset(list(combinations(vs, 2))):
        if not edges:
            continue
        # Even a single fixed pre-answer transcript needs the following
        # residual tests. A changed unread endpoint flips the answer.
        def suffix(s):
            return max(len(set(e).difference(s)) for e in edges)
        costs = [(len(s), len(s)+suffix(s), s)
                 for s in powerset(vs) if suffix(s) <= 1]
        yield dict(edges=edges, pre=min(costs)[0],
                   total=min(c[1] for c in costs), plans=costs)

if __name__ == '__main__':
    print(json.dumps(dict(graphs=list(graphs()),
                          trees=[catalog(2, 3), catalog(3, 2)]), indent=2))
