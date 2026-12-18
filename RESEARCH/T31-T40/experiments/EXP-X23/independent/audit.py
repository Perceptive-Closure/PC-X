"""Post-lock audit of the primary certificates, following the blind replay."""
from ast import literal_eval
from hashlib import sha256
import json
import replay as ref


def members(mask):
    return {i for i in ref.BITS if mask & (1 << i)}


def number(types):
    return sum(1 << i for i in types)


def edges(key, state, action):
    mode, live, owed = state
    if key in ("bounded", "always", "free"):
        if action == 0:
            yield state, False
        else:
            yield (0, 1, 1), True
            if key == "free" or (key == "bounded" and not mode):
                yield (int(key == "bounded"), 1, 1), False
        return
    new = ref.physical(key, mode, action)
    classes = {}
    for i in members(live):
        symbol = (new == i) if key[1] == "V" else None
        classes.setdefault(symbol, set()).add(i)
    for group in classes.values():
        waiting = members(owed).intersection(group) - {new}
        yield (new, number(group), number(waiting or group)), not waiting


def arrivals(phase, p, d):
    # In the periodic extension, only the last d-1 arrival slots may remain.
    return sum((phase-i) % p == 0 for i in range(d-1))


def queue_size(key):
    b, p, d = map(int, key)
    pending, seen = [(0, 0)], set()
    while pending:
        phase, size = pending.pop()
        if (phase, size) in seen:
            continue
        seen.add((phase, size))
        ready = size + b * (phase == 0)
        for rest in {ready, max(0, ready-1)}:
            if rest <= b*arrivals(phase, p, d):
                pending.append(((phase+1) % p, rest))
    return len(seen)


def main():
    ref.main()
    cert_bytes = (ref.HERE.parent / "primary" / "certificates.json").read_bytes()
    print("certificates.json", sha256(cert_bytes).hexdigest())
    cert = json.loads(cert_bytes)
    raw = json.loads((ref.HERE / "predicted.json").read_bytes())
    ledger = json.loads((ref.HERE / "witnesses.json").read_bytes())
    ref.require(set(cert) == set(raw["switch"]) | set(raw["scheduler"]) | {"queue_states"},
                "certificate keys")
    ref.require(cert["queue_states"] == {key: queue_size(key) for key in raw["queue"]},
                "queue sizes")
    rows = outcomes = 0
    for group in ("switch", "scheduler"):
        for key, data in raw[group].items():
            aux = cert[key]
            expected = [data["gap"] is not None and d >= data["gap"] for d in (1, 2, 3)]
            ref.require(aux["gap_checks"] == expected, key)
            if group == "scheduler":
                worst = ledger[group][key]["finite"][-1]["worst"]
                ref.require(ref.digits(aux["worst_submit"]) == worst, key)
            rank = {literal_eval(s): v for s, v in aux["rank"].items()}
            root = (0, 3, 3) if group == "switch" else (0, 1, 1)
            ref.require((root in rank) == data["buchi"], key)
            ref.require(aux["sizes"][-1] == len(rank), key)
            for q, (r, a) in rank.items():
                rows += 1
                ref.require(r > 0 and a in ref.BITS and 0 < q[2] <= q[1] <= 3, (key, q))
                branches = list(edges(key, q, a))
                ref.require(branches, (key, q))
                for t, hit in branches:
                    outcomes += 1
                    ref.require(t in rank and (hit or rank[t][0] < r), (key, q, a, t))
    print("verified", rows, "strategy rows,", outcomes, "outcomes, 21 gaps,",
          "3 adverse tapes and 27 queue graph sizes")


if __name__ == "__main__":
    main()
