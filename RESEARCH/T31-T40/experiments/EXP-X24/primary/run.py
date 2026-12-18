"""Exact finite X24. Standard library, Python 3.9+."""
import json
from functools import cache
from itertools import combinations, product
from pathlib import Path


def subsets(fields):
    for k in range(len(fields) + 1):
        yield from combinations(fields, k)


def rank_rows(length, dark):
    for j, t, z in product(range(4), range(5), range(1, 5)):
        fields = [j % 2, j // 2] + [t if a == j else 0 for a in range(4)]
        if not dark:
            fields.extend(int(z == a) for a in range(1, 5))
        yield (t, z), {(t + 1 + (z - 1 + i) % 4) % 5 for i in range(length)}, fields


def solve(rows, identify):
    worlds, fields = tuple(range(len(rows))), range(len(rows[0][2]))

    def leaf(cell):
        if identify and len({rows[w][0] for w in cell}) > 1:
            return None
        return min(set.intersection(*(rows[w][1] for w in cell)), default=None)

    def groups(cell, qs):
        out = {}
        for w in cell:
            key = tuple(rows[w][2][q] for q in qs)
            out.setdefault(key, []).append(w)
        return {k: tuple(v) for k, v in out.items()}

    @cache
    def adaptive(cell):
        if leaf(cell) is not None:
            return 0, None
        best = None, None
        for q in fields:
            children = groups(cell, (q,))
            if len(children) == 1:
                continue
            costs = [adaptive(c)[0] for c in children.values()]
            if None not in costs and (best[0] is None or max(costs) + 1 < best[0]):
                best = max(costs) + 1, q
        return best

    depth = adaptive(worlds)[0]
    for tried, qs in enumerate(subsets(fields), 1):
        cells = groups(worlds, qs)
        if all(leaf(c) is not None for c in cells.values()):
            break
    else:
        failed = next(c for c in cells.values() if leaf(c) is None)
        assert depth is None and len(qs) == len(fields)
        return [None, None], dict(failed=failed, fixed_tried=tried)

    paths = dict(adaptive=[], fixed=[], fixed_tried=tried)
    for w, (label, accepted, answers) in enumerate(rows):
        for mode in ("adaptive", "fixed"):
            cell, reads = worlds, []
            while True:
                if mode == "adaptive":
                    q = adaptive(cell)[1]
                else:
                    q = qs[len(reads)] if len(reads) < len(qs) else None
                if q is None:
                    break
                reads.append([q, answers[q]])
                cell = tuple(v for v in cell if rows[v][2][q] == answers[q])
            locker = leaf(cell)
            report = rows[cell[0]][0] if identify else None
            assert locker in accepted and (not identify or report == label)
            paths[mode].append([reads, locker, report])
    assert max(len(p[0]) for p in paths["adaptive"]) == depth <= len(qs)
    return [depth, len(qs)], paths


def control_cases():
    for name, sets in dict(same=({0}, {0}), common=({0, 2}, {1, 2}),
                           conflict=({0}, {1}), reveal=({0}, {1})).items():
        yield name, [(i, s, [i] if name == "reveal" else []) for i, s in enumerate(sets)]
    for length in range(1, 5):
        for dark in (False, True):
            yield ("dark" if dark else "rank") + str(length), list(rank_rows(length, dark))


def regret(scale, normalized):
    utilities = [(scale, 0), (0, 2)]
    gaps = [[max(u) - u[a] for u in utilities] for a in range(2)]
    if normalized:
        spans = [max(u) - min(u) for u in utilities]
        assert all(g % d == 0 for row in gaps for g, d in zip(row, spans))
        gaps = [[g // d for g, d in zip(row, spans)] for row in gaps]
    scores = list(map(max, gaps))
    return dict(gaps=gaps, minimizers=[a for a in range(2) if scores[a] == min(scores)])


def main():
    prices, traces, veto, rosters, regrets = {}, {}, {}, {}, {}
    for name, rows in control_cases():
        prices[name], traces[name] = [], {}
        for target in ("accept", "id"):
            pair, traces[name][target] = solve(rows, target == "id")
            prices[name].extend(pair)
    for subset in subsets(range(5)):
        if subset:
            sets = [s for (t, z), s, _ in rank_rows(4, False) if t in subset]
            veto["".join(map(str, subset))] = sorted(set.intersection(*sets))
    missed = [[p for i, p in enumerate("PQ") if i != a] for a in range(2)]
    for group in ("P", "Q", "PQ"):
        wins = [a for a in range(2) if set(group).isdisjoint(missed[a])]
        rosters[group] = dict(wins=wins, missed=missed)
    for s in (1, 3):
        regrets[str(s)] = dict(raw=regret(s, False), normalized=regret(s, True))
    data = dict(prices=prices, traces=traces, veto=veto, rosters=rosters, regret=regrets)
    Path(__file__).with_name("RAW.json").write_bytes((json.dumps(data) + "\n").encode())
    print(json.dumps(prices))


if __name__ == "__main__":
    main()
