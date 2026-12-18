"""Replay X19 at every public policy and check certificate adversary leaves."""
from pathlib import Path
from itertools import product
from collections import Counter
import json
import oracle

def play(key, w, q, action, e):
    name, mode = key.split("/")
    r, reads = "", 0
    for letter in ("" if q == "-" else q).ljust(2):
        if letter != " ":
            reads += 1
            r += w["xy".index(letter)]
    assert reads <= (0 if name[0] == "F" else int(name[1]))
    spent = int(action != "-")
    if not spent:
        result = "refused"
    elif mode == "jam" and e:
        result = "cancelled"
    else:
        ok = action != w if name[0] == "F" else int(action) == (int(w[0]) ^ int(w[1]))
        result = "filled" if ok else "unsafe"
    return r, result, reads, spent

def evaluate(key, worlds, schedules, actions, row):
    es = range(1 if key.endswith("/sealed") else 2)
    seen = {q: {w:play(key,w,q,"-",0)[0] for w in worlds} for q in schedules}
    cells = {q:sorted(set(seen[q].values())) for q in schedules}
    def paths(q, policy):
        for w,e in product(worlds,es):
            yield play(key,w,q,policy[cells[q].index(seen[q][w])],e)
    def win(cert):
        q,s = cert
        return (q in cells and len(s)==len(cells[q]) and set(s)<=set(actions)
                and all(o=="filled" for _,o,_,_ in paths(q,s)))
    def lose(tree):
        if set(tree)!=set(schedules):
            return False
        for q,(r,table) in tree.items():
            if r not in cells[q] or set(table)!=set(actions):
                return False
            for a,(w,e) in table.items():
                if w not in worlds or type(e)!=int or e not in es:
                    return False
                receipt,outcome,_,_ = play(key,w,q,a,e)
                if receipt!=r or outcome=="filled":
                    return False
        return True
    raw = {}
    for q in schedules:
        for letters in product(actions, repeat=len(cells[q])):
            s = "".join(letters)
            runs = list(paths(q,s))
            tally = Counter(o for _,o,_,_ in runs)
            raw[q+":"+s] = [*(tally[o] for o in ("unsafe","filled","refused","cancelled")),
                            sum(b[2] for b in runs),sum(b[3] for b in runs)]
    accepted = rejected = 0
    if row["winners"]:
        assert row["loss"] == {}
        for candidate in row["winners"]:
            accepted += win(candidate)
            q,s = candidate
            rejected += not win([q,"-"*len(s)])
    else:
        tree = row["loss"]
        accepted += lose(tree)
        rejected += not lose({q:x for q,x in tree.items() if q!=schedules[0]})
        edits = 0
        for _,table in tree.values():
            for pair in table.values():
                original = pair[0]
                pair[0] = "?"
                assert not lose(tree)
                pair[0] = original
                edits += 1
        rejected += bool(edits)
    totals = [sum(column) for column in zip(*raw.values())]
    winners = [k.split(":") for k,v in sorted(raw.items()) if v[1]==len(worlds)*len(es)]
    assert winners == row["winners"], key
    assert [len(raw),sum(totals[:4]),*totals[:2],accepted,rejected] == [
        row[f] for f in ("policies","branches","unsafe","filled","accepted","rejected")], key
    return raw

def replay(rows):
    return {f"{n}/{m}":evaluate(f"{n}/{m}",w,q,c,rows[f"{n}/{m}"])
            for n,w,q,c in oracle.fixtures() for m in ("sealed","lamp","jam")}

if __name__ == "__main__":
    frozen = json.loads(Path("forecast.json").read_text(encoding="utf-8-sig"))
    computed = replay(frozen)
    print(json.dumps(computed,sort_keys=True))
