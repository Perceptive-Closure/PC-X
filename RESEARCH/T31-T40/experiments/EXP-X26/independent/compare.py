"""Post-lock cross-check. No calls into primary code. Never writes a result."""
import csv
import gzip
from collections import Counter
import hashlib
from itertools import accumulate, product
import json
from math import comb
from operator import or_

from oracle import Case, HERE, NAMES

PRIMARY = HERE.parent / "primary"


def audit_locks():
    for name in ("LOCK.md", "OUTPUT-LOCK.md"):
        for line in (HERE / name).read_text(encoding="utf-8").splitlines():
            if line.startswith("- "):
                _, path, digest = line.split()
                assert hashlib.sha256((HERE / path).read_bytes()).hexdigest() == digest, path
    for name in ("run.py", "designs.csv", "worlds.csv", "summary.json"):
        print(name, hashlib.sha256((PRIMARY / name).read_bytes()).hexdigest())


def audit_worlds(cases):
    rows = {name: [] for name in cases}
    identities = {name: set() for name in cases}
    with (PRIMARY / "worlds.csv").open(newline="") as file:
        for row in csv.DictReader(file):
            name = row.pop("case")
            case = cases[name]
            ident, x, k, flips, low, inverted, b, answer = map(int, row.values())
            assert ident == len(rows[name])
            assert 0 <= x < 2 ** case.n and 0 <= k < 2 ** case.n
            assert 0 <= low <= int(case.forced) and 0 <= inverted <= int(case.invertible)
            assert 0 <= flips < 2 ** (case.m * case.n)
            if case.relay:
                assert k == b == flips == 0 and answer == x
            else:
                assert b == x ^ k
                gen = 0
                for i, (bit, a, _) in enumerate(case.blocks):
                    if bool(k & bit) != bool(inverted):
                        gen |= a
                    count = 0
                    for j in range(case.m):
                        flip = bool(flips & (1 << (case.m * i + j)))
                        count += flip
                        if not low and bool(x & bit) != flip:
                            gen |= a << (1 + j)
                    assert count <= case.f
                assert gen == answer
            identities[name].add((x, k, flips, low, inverted))
            rows[name].append((b, answer & case.ontime, x))
    for name, c in cases.items():
        variants = sum(comb(c.m, j) for j in range(c.f + 1)) ** c.n
        total = 2 if c.relay else 4 ** c.n * variants * (1 + c.forced) * (1 + c.invertible)
        assert len(identities[name]) == len(rows[name]) == total, name
        assert set(rows[name]) == c.worlds(), name
    print("rows", sum(map(len, rows.values())), "projected", sum(len(set(v)) for v in rows.values()))
    return rows


def audit_masks(cases, rows):
    counts = {name: Counter() for name in cases}
    labels = {}
    digits = 0
    with gzip.open(HERE / "predictions.jsonl.gz") as ref, (PRIMARY / "designs.csv").open(newline="") as file:
        for row in csv.DictReader(file):
            trial = json.loads(next(ref))
            name, mask = row["case"], int(row["mask"])
            key = name, mask
            assert key not in labels and key == (trial["case"], trial["d"]), key
            c = cases[name]
            assert 0 <= mask < c.size
            assert trial["cost"] == [int(row[k]) for k in ("install", "validate", "monitor", "operate")], key
            for cut in ("fresh", "frozen"):
                assert int(row[cut]) == trial[cut], key
            status = trial.get("miss", "collision" if "pair" in trial else "win")
            assert status == row["verdict"], key
            counts[name][status] += 1
            labels[key] = status
            evidence = row["evidence"]
            if status == "win":
                assert evidence == "".join(str(command) for _, _, command in trial["dec"]), key
                digits += len(evidence)
            elif status == "collision":
                a, b = map(int, evidence.split("-"))
                assert 0 <= a < b < len(rows[name])
                u, v = rows[name][a], rows[name][b]
                assert u[0] == v[0] and u[2] != v[2] and not ((u[1] ^ v[1]) & c.visible(mask)), key
            else:
                assert evidence == "0" and rows[name][0][2] == 0
                assert 0 != ((1 << "EITF".index(status)) & ~mask)
                assert all(c.effects(mask, w) != {0} for w in range(2 ** c.n))
        assert not ref.read(1)
    assert len(labels) == sum(c.size for c in cases.values())
    print(len(labels), "masks", digits, "decoder commands", dict(sum(counts.values(), Counter())))
    return counts, labels


def audit_summaries(cases, rows, counts, labels):
    reference = json.loads((HERE / "predictions.json").read_text())
    primary = json.loads((PRIMARY / "summary.json").read_text())
    assert set(reference["cases"]) == set(primary["cases"]) == set(cases)
    for name, c in cases.items():
        a = reference["cases"][name]
        b = primary["cases"][name]
        assert a["designs"] == b["masks"] == c.size
        assert b["rows"] == len(rows[name]) and b["cap"] == c.price(c.size - 1)
        assert b["outcomes"] == counts[name]
        assert a["winners"] == b["winners"] and a["bases"] == b["bases"]
        assert list(accumulate(a["greedy_bits"], or_)) == b["greedy_path"]
        assert set(a["cuts"]) == set(b["cuts"])
        for method, edges in a["cuts"].items():
            expected = dict(edges=edges, false_pass=len(a["errors"][method]["fp"]),
                            false_rejection=len(a["errors"][method]["fn"]))
            assert b["cuts"][method] == expected
        assert set(a["scores"]) == set(b["choices"])
        for method, score in a["scores"].items():
            entry = b["choices"][method]
            if score is None:
                assert entry is None
            else:
                assert score["win"] == (entry["verdict"] == "win")
                assert entry == dict(mask=score["d"], vector=score["cost"], total=sum(score["cost"]),
                                     verdict=labels[name, score["d"]], gap=score["gap"])
    print("bases", sum(len(a["bases"]) for a in reference["cases"].values()),
          "choices", sum(len(a["scores"]) for a in reference["cases"].values()))
    controls = primary["regressions"]
    assert reference["controls"]["forbidden"] == controls["forbidden"]
    guesses = reference["controls"]["exclusive"]
    # Independent lock ran n=2..5. Extend after unsealing to cover n=6.
    assert max(min(coins.count(i) for i in range(6)) for coins in product(range(7), repeat=6)) == 1
    guesses["6"] = ["1/6", "1"]
    assert controls["guess"] == {n: dict(blind=p, authenticated=int(q)) for n, (p, q) in guesses.items()}
    print("controls OK including supplementary n=6")


def sensitivity():
    # Post hoc stress test, never merged with registered cases.
    class LowerValidation(Case):
        def price(self, d):
            v = super().price(d)
            v[1] -= 2 * (d & self.arch).bit_count()
            return v
    bank = LowerValidation("B")
    exact = min((sum(bank.price(d)), d) for d in range(bank.size) if bank.obstruction(d) is None)
    greedy, _ = bank.greedy()
    assert bank.obstruction(greedy) is None
    assert exact == (31, 47) and greedy == 463 and sum(bank.price(greedy)) == 32
    print("Supplementary repricing B", exact, "greedy", (sum(bank.price(greedy)), greedy))


if __name__ == "__main__":
    assert __debug__
    audit_locks()
    registry = {name: Case(name) for name in NAMES}
    worlds = audit_worlds(registry)
    stats, verdicts = audit_masks(registry, worlds)
    audit_summaries(registry, worlds, stats, verdicts)
    sensitivity()
