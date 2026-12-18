"""Read the frozen archive directly. Supplemental certificate mutations, after scoring."""
import copy
import gzip
import json
from pathlib import Path
from runpy import run_path
from statistics import median

root = Path(__file__).resolve().parent
src = run_path(str(root / "solve.py"))
frozen = json.loads((root / "run.json").read_bytes())
for f, sha in frozen["sha256"].items():
    assert src["digest"](f) == sha
rows = [json.loads(line) for line in (root / "results.jsonl").read_bytes().splitlines()]
with gzip.open(root / "certificates.jsonl.gz") as handle:
    proofs = [json.loads(line) for line in handle]


def normalized(tree):
    if len(tree) == 1:
        return tuple(tree)
    return tree[0], tuple(sorted((y, normalized(node)) for y, node in tree[1]))


def rejected(case, cost, policy, cover):
    try:
        src["audit"](case, cost, policy, cover)
    except AssertionError:
        return 1
    raise AssertionError("Corrupt certificate accepted in " + case.id)


assert __debug__ and len(rows) == len(proofs) == 76
policy_agreement = outcome_agreement = mutations = upper = lower = suites = paths = 0
for c, r, p in zip(src["cases"](), rows, proofs, strict=True):
    assert c.id == r["id"] == p["id"]
    assert json.loads(src["encoded"](c.worlds)) == p["worlds"]
    suites += len(p["fixed_suites"] or [])
    price = r["price"] if r["price"] is not None else src["INF"]
    neg = p["lower"]
    for name, policy in p["policies"].items():
        checked, people = src["audit"](c, price, policy, neg if name == "integrated" else None)
        assert r["checked"][name] == checked and p["paths"][name] == people
        paths += len(people)
    winner = p["policies"]["integrated"]
    if winner:
        upper += 1
        policy_agreement += len({normalized(tree) for tree in p["policies"].values()}) == 1
        outcome_agreement += len({src["encoded"](data) for data in p["paths"].values()}) == 1
        bad = copy.deepcopy(winner)
        bad[1].pop()
        mutations += rejected(c, price, bad, None)
    if neg:
        lower += 1
        bad = copy.deepcopy(neg)
        bad["nodes"][0].pop()
        mutations += rejected(c, price, winner, bad)
print("wins", upper, "lower covers", lower, "replayed paths", paths, "suites", suites)
print("same policy", policy_agreement, "same records", outcome_agreement, "mutations rejected", mutations)
for key in ("states", "actions"):
    print(key, sum(r["checked"]["integrated"].get("rejection", {}).get(key, 0) for r in rows))
for method in ("integrated", "history", "game"):
    t = [r["resources"][method]["wall_ns"] for r in rows]
    b = [r["resources"][method]["peak_bytes"] for r in rows]
    print(method, "total s", sum(t)/1e9, "median ms", median(t)/1e6, "max bytes", max(b))
