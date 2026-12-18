"""EXP-X26, G0/v0: independent threshold decoder and constructive counterexamples.

Run python oracle.py to check the stored reference. --build writes only new files.
Uses integer masks for answers, with blanks omitted and the selected design known.
"""
import gzip
import json
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
NAMES = "BDXLCKJHUVW"


def bits(mask):
    return [1 << i for i in range(mask.bit_length()) if mask >> i & 1]


def pack(value):
    return (json.dumps(value, separators=(",", ":"), sort_keys=True) + "\n").encode()


class Case:
    def __init__(self, name):
        self.name = name
        self.relay = name in "UVW"
        self.n = 2 if name in "DH" else 1
        self.m = 3 if self.n == 2 else 5
        self.f = 2 if name == "X" else 1
        self.forced = name in "CJH"
        self.invertible = name in "KJ"
        self.blocks = []
        if self.relay:
            self.size, self.ontime, self.raw, self.arch = 4, 1, 1, 0
            return
        self.arch = self.raw = 0
        for i in range(self.n):
            a = 1 << (5 + i * (self.m + 1))
            r = 2 * a * ((1 << self.m) - 1)
            self.arch |= a
            self.raw |= r
            self.blocks.append((1 << i, a, r ^ (a << self.m) if name == "L" else r))
        self.ontime = self.arch | sum(t for _, _, t in self.blocks)
        self.size = 1 << (5 + self.n * (self.m + 1))

    def price(self, d):
        archive_count = (self.arch & d).bit_count()
        units = self.n + d.bit_count()
        return [units - archive_count, units + 10 * archive_count, units, units]

    def missing(self, d):
        if not self.relay:
            for i, label in enumerate("EITF"):
                if not (d >> i & 1):
                    return label
        return None

    def visible(self, d):
        if self.name == "W" or (self.name == "V" and d & 2):
            return 0
        return d & self.ontime

    def worlds(self):
        """All distinct (mandatory bank answer, full timely answer bits, truth).
        Choose normal readings by Hamming weight. Keep common low as ONE event.
        """
        if self.relay:
            return {(0, x, x) for x in (0, 1)}
        result = set()
        for b, x in product(range(1 << self.n), repeat=2):
            valid = []
            for i, a, timely in self.blocks:
                want = timely if x & i else 0
                valid.append({((v * a * 2) & timely) for v in range(1 << self.m)
                              if (((v * a * 2) & timely) ^ want).bit_count() <= self.f})
            raw = set(map(sum, product(*valid)))
            if self.forced:
                raw.add(0)
            clean = sum(a for i, a, _ in self.blocks if (x ^ b) & i)
            for archive in ([clean, clean ^ self.arch] if self.invertible else [clean]):
                result.update((b, archive | r, x) for r in raw)
        return result

    def obstruction(self, d):
        """Return missing gate, a pair of distinct truths with matching answers, or None."""
        bad = self.missing(d)
        if bad:
            return bad
        seen = self.visible(d)
        if self.relay:
            return None if seen else [[0, 0, 0], [0, 1, 1]]
        for i, a, timely in self.blocks:
            if a & seen and not self.invertible:
                continue
            # b=0 throughout. Hide different k by archive absence or inversion.
            alt = 0 if self.invertible else a
            if self.forced:
                return [[0, 0, 0], [0, alt, i]]
            selected = bits(seen & timely)
            if len(selected) <= 2 * self.f:
                common = sum(selected[:self.f])
                # Zero world flips the first group. One world flips the rest.
                return [[0, common, 0], [0, alt | common | (timely & ~seen), i]]
        return None

    def decode(self, d, b, obs):
        if self.relay:
            return obs & 1
        x = 0
        for i, a, timely in self.blocks:
            if d & a and not self.invertible:
                value = bool(b & i) ^ bool(obs & a)
            else:
                value = 2 * (obs & timely).bit_count() > (d & timely).bit_count()
            if value:
                x |= i
        return x

    def effects(self, d, cmd):
        """All actuator results for a proposed word. None means no delivery."""
        results = {cmd}
        if not self.relay:
            if d & 13 != 13:
                results.add(None)
            if not (d & 2):
                results.add(cmd ^ ((1 << self.n) - 1))
        return results

    def cuts(self):
        """Analytic dual of the release threshold. Relay baseline always uses U."""
        if self.relay:
            return [1]
        if self.forced and self.invertible:
            return [0]
        edges = [1, 2, 4, 8]
        for _, a, timely in self.blocks:
            if self.forced:
                edges.append(a)
                continue
            for subset in combinations(bits(timely), timely.bit_count() - 2 * self.f):
                edges.append(sum(subset) + (0 if self.invertible else a))
        return sorted(edges)

    def greedy(self):
        left = self.cuts()
        order = []
        while left:
            options = bits(self.size - 1)
            rating = {bit: Fraction(sum(bool(e & bit) for e in left),
                                    sum(self.price(bit)) - sum(self.price(0)))
                      for bit in options if bit not in order}
            bit = max(rating, key=lambda bit: (rating[bit], -bit))
            if not rating[bit]:
                return None, order
            order.append(bit)
            left = [e for e in left if not e & bit]
        return sum(order), order

    def run(self, emit):
        potential = self.worlds()
        frozen = Case("U" if self.relay else "D" if self.n == 2 else "B").cuts()
        edges = {"fresh": self.cuts(), "frozen": frozen}
        candidates = {"fresh": [], "frozen": []}
        winners = []
        decodes = 0
        for d in range(self.size):
            witness = self.obstruction(d)
            data = {"case": self.name, "d": d, "cost": self.price(d)}
            seen = self.visible(d)
            if isinstance(witness, str):
                # At truth zero no command forces success under the allowed disturbance.
                assert all(self.effects(d, word) != {0} for word in range(1 << self.n))
                data["miss"] = witness
            elif witness is not None:
                first, second = witness
                assert all(tuple(w) in potential for w in witness)
                assert first[0] == second[0] and first[2] != second[2]
                assert not (first[1] ^ second[1]) & seen
                data["pair"] = witness
            else:
                winners.append(d)
                decoder = set()
                for b, answer, truth in potential:
                    obs = answer & seen
                    word = self.decode(d, b, obs)
                    assert self.effects(d, word) == {truth}
                    decoder.add((b, obs, word))
                data["dec"] = sorted(decoder)
                decodes += len(decoder)
            for key, graph in edges.items():
                data[key] = all(e & d for e in graph)
                if data[key]:
                    candidates[key].append(d)
            emit(pack(data))
        bases = [d for d in winners if not any(e != d and e & d == e for e in winners)]
        def objective(d):
            return sum(self.price(d)), d
        exact = min(winners, key=objective, default=None)
        greedy, steps = self.greedy()
        picks = {"exact": exact, "count": min(winners, key=lambda d: (d.bit_count(), objective(d)), default=None),
                 "redundancy": 3 if self.relay else 15 | self.raw, "greedy": greedy}
        errors = {}
        for key, plausible in candidates.items():
            picks[key] = min(plausible, key=objective, default=None)
            errors[key] = dict(fp=sorted(set(plausible) - set(winners)),
                               fn=sorted(set(winners) - set(plausible)))
        scores = {}
        for key, d in picks.items():
            if d is None:
                scores[key] = None
            else:
                win = d in winners
                scores[key] = dict(d=d, win=win, cost=self.price(d),
                                   gap=objective(d)[0] - objective(exact)[0] if win else None)
        return dict(designs=self.size, worlds=len(potential), winners=len(winners), bases=bases,
                    decodes=decodes, cuts=edges, errors=errors, scores=scores, greedy_bits=steps)


def regressions():
    # Exhaust the grid of n equiprobable tokens, one action or refusal per token.
    # The uniform point attains the general upper bound from sum_i p_i <= 1.
    out = {}
    for n in (2, 3, 4, 5):
        actions = range(n)
        best = max(min(row.count(a) for a in actions) for row in product(range(n + 1), repeat=n))
        assert best == 1 and all(list(actions)[a] == a for a in actions)
        out[str(n)] = [str(Fraction(best, n)), "1"]
    allowed = {str(d): [a for a in range(3) if not d >> a & 1] for d in range(1, 8)}
    assert all(bool(v) == (d != "7") for d, v in allowed.items())
    return dict(exclusive=out, forbidden=allowed)


def main():
    assert __debug__, "enable assertion checks"
    build = sys.argv[1:] == ["--build"]
    assert build or len(sys.argv) == 1
    reference = HERE / "predictions.jsonl.gz"
    report = HERE / "predictions.json"
    summary = {"controls": regressions(), "cases": {}}
    with gzip.open(reference, "xb" if build else "rb") as archive:
        def emit(line):
            if build:
                archive.write(line)
            else:
                assert archive.readline() == line
        for name in NAMES:
            result = Case(name).run(emit)
            summary["cases"][name] = result
            print(name, result["winners"], len(result["bases"]),
                  {k: v and (v["d"], sum(v["cost"]), v["win"]) for k, v in result["scores"].items()},
                  {k: (len(v["fp"]), len(v["fn"])) for k, v in result["errors"].items()})
        if not build:
            assert not archive.read(1)
    payload = (json.dumps(summary, sort_keys=True, indent=2) + "\n").encode()
    if build:
        with report.open("xb") as target:
            target.write(payload)
    else:
        assert report.read_bytes().replace(b"\r\n", b"\n") == payload


if __name__ == "__main__":
    main()
