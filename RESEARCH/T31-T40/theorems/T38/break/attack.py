"""Blind T38 finite one-slot audit. Python standard library."""
import itertools
import json

A = ("F", "S")
W = (0, 1)
bits = ("00", "01", "10", "11")  # delivered quality q and physical J
counts = {}
witnesses = {}

def table(key):
    return {a: key[i * 2:i * 2 + 2] for i, a in enumerate(A)}

def test(key):
    t = table(key)
    d = {a for a in A if all(t[a][w][0] == "1" for w in W)}
    j = {a for a in A if all(t[a][w][1] == "1" for w in W)}
    trace = "10" not in key
    policy = d <= j
    joint = bool(d & j)
    informed = all(any(t[a][w] == "11" for a in A) for w in W)
    assert not trace or policy
    assert not (policy and d) or joint
    assert not joint or informed
    label = "".join(str(int(x)) for x in (trace, policy, bool(d), joint, informed))
    counts[label] = counts.get(label, 0) + 1
    if key in selected:
        witnesses[selected[key]] = dict(
            key=key, flags=label, D=sorted(d), J=sorted(j),
            paths=[dict(start=w, policy=a, public=["ready",a,"delivered",int(q)],
                        monitor="ok", exposure=[1,1] if ok=="1" else [2,0],
                        cost=1, D=int(q), J=int(ok))
                   for a in A for w in W for q,ok in (t[a][w],)])
    
selected = {
    ("11","10","01","01"): "unsafe_compliance_and_safe_deviation",
    ("11","10","00","01"): "all_four",
    ("11","11","10","01"): "trace_failure_policy_implication",
    ("11","01","01","11"): "no_common_rule",
    ("11","11","10","10"): "joint_fails_to_protect_other_compliant_policy",
}
for key in itertools.product(bits, repeat=4):
    test(key)
assert sum(counts.values()) == 256 and len(witnesses) == len(selected)
print(json.dumps(dict(flags=["trace","policy","D_exists","joint","informed_joint"],
    key_order=["F0","F1","S0","S1"], starts=list(W), H=1, cap=1,
    model="arbitrary ignored, including silence", counts=counts,
    witnesses=witnesses), sort_keys=True, indent=2))
