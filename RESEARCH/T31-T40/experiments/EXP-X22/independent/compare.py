"""Post-lock replay. Run with python -B compare.py from independent/."""
import csv
from collections import Counter
from hashlib import sha256
import io
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from predict import GRID, HEADER, generate, histories, attempt

if not __debug__:
    raise RuntimeError("Enable assertions")
primary = Path("../primary")
for line in Path("LOCK.txt").read_text().splitlines()[1:]:
    digest, filename = line.split("  ")
    assert sha256(Path(filename).read_bytes()).hexdigest() == digest, filename

generated = list(generate())
buf = io.StringIO()
csv.writer(buf, lineterminator="\n").writerows(generated)
assert buf.getvalue().encode() == Path("forecast.csv").read_bytes() == (primary/"raw.csv").read_bytes()
rows = {tuple(row[:6]): dict(zip(HEADER, row, strict=True)) for row in generated[1:]}
assert len(rows) == 768

# Sort all cases up front and take the first occurrence of each event.
first = {}
for (mode, s, n, H, b, g), d in sorted(rows.items(), key=lambda item: (*item[0][2:5], item[0][1], item[0][5])):
    for kind, event in (("wrong", d["wrong"]), ("resources", d["blocked"]),
                        ("conflict", not d["exists"] and not d["blocked"]),
                        ("faulty", d["faulty"] and not d["exists"])):
        if event:
            first.setdefault(mode+"_"+kind, (mode, s, n, H, b, g))

witnesses = json.loads((primary/"witnesses.json").read_text())
assert witnesses.keys() == first.keys()
outcomes = 0
for name, key in first.items():
    mode, s, n, H, b, g = key
    w = witnesses[name]
    assert w["rank"] == [n, H, b, s, g] and w["row"] == rows[key] and n > 0
    assert w["prior"] == rows[mode, s, n-1, H, b, g] and w["prior"]["exists"]
    assert w["x"] == 0 and w["proposals"] == "-"*(n+1)
    assert w["versions"] == [(s+i)%2 for i in range(n+1)]
    paths = histories(mode, s, n)
    allowed = [0, 1] if g and n >= 2 and w["versions"][-1] == 0 else [0]
    plans = list(product(allowed, range(2)))
    for path, trace in zip(paths, w["paths"], strict=True):
        assert list(path) == trace["tags"]
        for (reset, r), record in zip(plans, trace["outcomes"], strict=True):
            result, cost = attempt(key, path, 0, r, reset)
            delivery = {"blocked": None, "wrong": 1, "ok": 0}[result]
            assert record == dict(cost=cost, delivery=delivery, r=r, reset=reset)
            outcomes += 1
    rule = next((("same", "flip", "reset", "reset-flip")[2*z+r] for z, r in plans
                 if all(attempt(key, p, 0, r, z, True)[0] == "ok" for p in paths)), "lose")
    assert w["faulty_rule"] == rule

for H, b, k in product(GRID[3], GRID[4], [2, 3]):
    assert all(rows["rollback", s, n, H, b, 1]["exists"]
               for s, n in product(range(2), range(k+1))) == (min(H, b) >= k+3)
print(len(rows), "rows", len(witnesses), "minima", outcomes, "outcomes", "32 thresholds pass")
cases = list(rows.values())
print(Counter(d["rule"] for d in cases))
print({k: sum(d[k] for d in cases) for k in HEADER[12:]})
print("Accepted tapes, units", sum(d["tapes"] for d in cases if d["exists"]),
      sum(d["tapes"] * (d["n"]+2+(d["rule"]=="reset")) for d in cases if d["exists"]))
for target, tests in [("direct", "fresh edge literal"), ("exists", "fresh edge transfer faulty silent")]:
    for test in tests.split():
        print(target, test, "false accepts / rejects",
              sum(d[test] > d[target] for d in cases), sum(d[test] < d[target] for d in cases))

# Separate deterministic reproduction of the audited runner in a disposable directory.
source = (primary/"run.py").read_bytes()
assert sha256(source).hexdigest() == "0bc3161908d7c4319acb2b0341ea8186ccf1566cb61b14ee5416771dcc1cdec6"
with TemporaryDirectory(dir=".") as tmp:
    (Path(tmp)/"run.py").write_bytes(source)
    subprocess.run([sys.executable, "-B", "run.py"], cwd=tmp, check=True, stdout=subprocess.PIPE)
    for file in ["raw.csv", "witnesses.json"]:
        assert (Path(tmp)/file).read_bytes() == (primary/file).read_bytes(), file
print("Both primary outputs reproduced byte for byte.")
