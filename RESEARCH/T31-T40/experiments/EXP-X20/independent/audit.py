"""Post-lock audit of primary witnesses. Run with Python 3.10+ and assertions on."""
import hashlib
import itertools
import json
from pathlib import Path

root = Path(__file__).resolve().parent
for line in (root/"LOCK.sha256").read_text(encoding="utf-8").splitlines():
    if line.startswith("#"):
        continue
    digest, path = line.split("  ")
    assert hashlib.sha256((root/path).read_bytes()).hexdigest() == digest, path

import oracle  # rerun the locked comparison with no primary code
diag = json.loads((root/"../primary/diagnostics.json").read_text())
assert not diag["errors"] and len(diag["cases"]) == len(oracle.evidence)
depths = replays = fixed = 0
for name, ref in oracle.evidence.items():
    par = name.split(".")
    row = diag["cases"][name.replace(".", "/")]
    typed = len(par) == 2
    if typed:
        case, s = par[0], int(par[1])
        n = 3 if case == "tri" else 4
        price = {0:0,1:1,2:1,4:2,5:3,6:3}[s]
        W = [[i,b] for i,b in itertools.product(range(n),[0,1])
             if s in (0,4) or b == int(s in (2,6))]
        cap = 1 if case == "token" else n+1
        assert sorted(sorted(W.index(v) for v in B) for B in row["blocks"]) == ref["blocks"]
        assert row["realized_masks"] == ref["realized_masks"]
        assert row["cover"] == ref["fixed_masks"]
    else:
        N, M, r = map(int, par[:3])
        t, cap, price = par[-1], N+M+1, 0
        W = list(map(list, itertools.product(range(2), range(N), range(M))))
        assert row["wins"] == ref["fixed_masks"]
    assert row["worlds"] == W
    assert row["possible"] == [h in ref["feasible_depths"] for h in range(cap+1)]
    depths += cap+1
    mask = row["fixed_mask"]
    if mask is None:
        assert not ref["fixed_masks"] and not row["fixed_policy"]
    else:
        assert mask in ref["fixed_masks"] and mask.bit_count() == min(map(int.bit_count, ref["fixed_masks"]))
    traces = []
    for w in W:
        if typed:
            i,b = w
            bits = [int(i==j) for j in range(n)] + [int(i==0 if n==3 else i>=2)]
            rec = -1
            legal = [j for j in range(n) if ((j==i) == (n==4)) and (b==0 or s>=4)]
        else:
            g,k,z = w
            bits = [g]+[int(k==a) for a in range(N)]+[int(z==a) for a in range(M)]
            rec = k if t=="service" and r else -1
            legal = [{"verdict":g, "identity":w, "service":k if g else -1}[t]]
        if mask is not None:
            key = sum((1<<j) for j,b in enumerate(bits) if b and mask & (1<<j))
            assert row["fixed_policy"][str(key)][str(rec)] in legal
            fixed += 1
        if ref["feasible_depths"]:
            node, path = row["tree"], []
            while isinstance(node, list):
                j = node[0]
                assert 0 <= j < len(bits) and j not in [x[0] for x in path]
                path.append([j,bits[j]])
                node = node[1+bits[j]]
            a = node[str(rec)]
            assert a in legal and len(path) <= cap
            traces.append([path,rec,a,len(path)+price,True])
            replays += 1
    assert traces == row.get("traces", [])
    if traces:
        assert max(t[3] for t in traces) == ref["feasible_depths"][0]+price

guard = diag["cases"]["route/0"]["guard_control"]
assert guard == [[[i,b],i,b==0] for i,b in itertools.product(range(4),range(2))]
assert all(bits for _,_,bits in diag["cases"]["token/1"]["pair_tests"])
print("Verified",depths,"depths,",fixed,"fixed dispatches,",replays,"adaptive traces plus guards")

