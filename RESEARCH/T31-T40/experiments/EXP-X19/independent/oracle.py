"""X19 G0 independent closed-form reference. Emits only to stdout."""
from itertools import combinations
import json

def fixtures():
    for n in range(1, 4):
        for worlds in combinations("012", n):
            yield "F" + "".join(worlds), worlds, ["-"], "-012"
    for k in range(3):
        yield f"P{k}", ["00", "01", "10", "11"], ["-", "x", "y", "xy", "yx"][:1+2*k], "-01"

def predict(name, worlds, schedules, commands, mode):
    # Exactly one schedule-independent forbidden delivery per world.
    blocked = dict(zip(worlds, "1001" if name[0]=="P" else worlds))
    count = sum(len(commands)**(1 if q=="-" else 2**len(q)) for q in schedules)
    repeats = count // len(commands) * len(worlds)
    e_count = 1 + (mode != "sealed")
    active = 1 + (mode == "lamp")
    winners = []
    if mode != "jam":
        if name.startswith("F"):
            winners = [["-", c] for c in "012" if c not in worlds]
        elif name == "P2":
            winners = [["xy", "0110"], ["yx", "0110"]]
    loss = {}
    if not winners:
        for q in schedules:
            r = "" if q == "-" else "0"*len(q)
            # First cell always suffices for these fixtures. In jam the
            # earliest world fails at e=0 for refusal or error, else e=1.
            cell = {"-":worlds, "x":["00","01"], "y":["00","10"],
                    "xy":["00"], "yx":["00"]}[q]
            witness = {}
            for c in commands:
                if c == "-" or mode == "jam":
                    w = cell[0]
                else:
                    w = next(w for w in cell if blocked[w] == c)
                witness[c] = [w, int(c != "-" and c != blocked[w])]
            loss[q] = [r, witness]
    return dict(winners=winners, loss=loss, policies=count, branches=e_count*count*len(worlds),
                unsafe=active*repeats, filled=active*repeats*(len(commands)-2),
                diff=[], accepted=len(winners) or 1, rejected=len(winners) or 2)

if __name__ == "__main__":
    print(json.dumps({f"{n}/{m}":predict(n,w,q,c,m) for n,w,q,c in fixtures()
                      for m in ("sealed","lamp","jam")}, indent=2, sort_keys=True))
