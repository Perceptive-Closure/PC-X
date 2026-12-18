"""Post-lock comparison. Run python -B compare.py in this directory."""
import hashlib, json, runpy, sys
from pathlib import Path
import oracle, replay

if not __debug__:
    raise SystemExit("Assertions required")
primary = Path("../primary")
for line in Path("LOCK.txt").read_text().splitlines()[2:]:
    digest,file = line.split()
    path = primary/file if file == "PROTOCOL.md" else Path(file)
    data = path.read_bytes()
    # Git checkout may translate line endings.
    assert digest in {hashlib.sha256(b).hexdigest().upper() for b in
                      (data, data.replace(b"\r\n", b"\n"), data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))}, file
load = lambda file: json.loads(Path(file).read_text(encoding="utf-8-sig"))
expected = load("forecast.json")
actual = load(primary/"raw.json")
profiles = load("profiles.json")
assert expected.keys() == actual.keys() == profiles.keys()
assert replay.replay(actual) == profiles
solve = runpy.run_path(str(primary/"run.py"))["solve"]
def trace(frame, event, result):
    if event == "return" and frame.f_code.co_name == "replay":
        q,s = frame.f_locals["q"], frame.f_locals["s"]
        assert traces.setdefault(q+":"+s, result) == result

for name,worlds,schedules,actions in oracle.fixtures():
    for mode in ("sealed","lamp","jam"):
        key = name+"/"+mode
        traces = {}
        sys.setprofile(trace)
        try:
            rerun = solve(name,mode)
        finally:
            sys.setprofile(None)
        assert expected[key] == oracle.predict(name,worlds,schedules,actions,mode) == actual[key] == json.loads(json.dumps(rerun)), key
        assert traces.keys() == profiles[key].keys(), key
        for policy, outcomes in traces.items():
            q,s = policy.split(":")
            r = [replay.play(key,w,q,"-",0)[0] for w in worlds]
            actions_by_r = dict(zip(sorted(set(r)),s))
            ref = [replay.play(key,w,q,actions_by_r[x],e)[1] for w,x in zip(worlds,r)
                   for e in range(1 if mode=="sealed" else 2)]
            assert outcomes == ref, (key,policy,outcomes,ref)
print("No differences", len(actual), "cases")
print("Winning cases",sum(bool(a["winners"]) for a in actual.values()))
print({k:sum(a[k] for a in actual.values()) for k in
       ("policies","branches","unsafe","filled","accepted","rejected")})
print("Witness leaves",sum(len(t) for a in actual.values() for _,t in a["loss"].values()))
print("Unsafe, filled, refused, cancelled, reads, work",
      [sum(c) for c in zip(*(v for case in profiles.values() for v in case.values()))])
