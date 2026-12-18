"""Author checks for T31, using exact integers and deterministic exhaustive loops."""
from itertools import product


BITS = (0, 1)
INF = float("inf")


def bounded():
    """Two hidden modes, two intake commands, two receipts, two final sends.

    Fix the first free public symbol. Following intake each of two free new
    symbols is possible independently of the genuine receipt. Enumerate all
    second-decision functions on receipt x symbol, including unreachable keys.
    Both stages use one tick. Every operation is lawful and safe. Intake and
    successful dispatch are both required. All other costs are zero.
    """
    count = full = wins = 0
    plans = tuple(product(BITS, repeat=4))
    for supports in product(((0,), (1,), BITS), repeat=4):
        # Each row is indexed by 2 * mode + intake.
        for commit in product(BITS, repeat=4):
            # Dispatch outcome depends on mode and chosen send.
            for cost in product(BITS, repeat=4):
                price, viable = {}, {}
                for a in BITS:
                    tails = {}
                    for y in BITS:
                        modes = [k for k in BITS if y in supports[2 * k + a]]
                        if not modes:
                            continue
                        viable[a, y] = {
                            d for d in BITS if all(commit[2 * k + d] for k in modes)
                        }
                        tails[y] = min((cost[2 + d] for d in viable[a, y]), default=INF)
                    price[a] = cost[a] + max(tails.values())
                for cap in range(3):
                    count += 1
                    predicted = {a for a in BITS if price[a] <= cap}
                    got = set()
                    seen = {}
                    for a, f in product(BITS, plans):
                        full += 1
                        # Direct concrete replay. No child belief or price oracle.
                        ok = True
                        reached = set()
                        for k in BITS:
                            for y, symbol in product(supports[2 * k + a], BITS):
                                d = f[2 * y + symbol]
                                reached.add((y, symbol, d))
                                if not commit[2 * k + d] or cost[a] + cost[2 + d] > cap:
                                    ok = False
                        # Any mixing of locally permissible commands must win.
                        follows = a in predicted and all(
                            d in viable[a, y] and cost[2 + d] <= cap - cost[a]
                            for y, _, d in reached
                        )
                        assert ok == follows, (supports, commit, cost, cap, a, f)
                        if ok:
                            wins += 1
                            got.add(a)
                            for y, symbol, d in reached:
                                seen.setdefault((a, y, symbol), set()).add(d)
                    assert got == predicted, (supports, commit, cost, cap, got, predicted)
                    expected = {
                        (a, y, s): {d for d in options if cost[2 + d] <= cap - cost[a]}
                        for (a, y), options in viable.items() if a in predicted for s in BITS
                    }
                    assert seen == expected, (supports, commit, cost, cap, seen, expected)
    print("bounded cases", count, "policy trees", full, "winners", wins)


def intake_service():
    # The silent sequence is in each of these public-signal classes.
    symbols = ("silence", "invalid", "late", "idle", "I", "J", "send0", "send1")
    cases = 0
    for cap, k, p, q in product((2, 3), BITS, symbols, symbols):
        first = p if p in {"I", "J"} and (p == "I" or cap >= 3) else "I"
        receipt = k
        only = "send" + str(receipt)
        second = q if q == only else only
        paid = {"I": 1, "J": 2}[first] + 1
        assert paid <= cap and second == "send" + str(k)
        cases += 1
        if cap == 3 and k == 1 and (p, q) in {("J", "send0"), ("idle", "send0")}:
            print("messages", (p, q), "physical", (first, receipt, second), "cost", paid)
    # Removing the trusted receipt leaves no common final send on silence.
    assert not any(all(d == k for k in BITS) for d in BITS)
    assert all(any(d == k for d in BITS) for k in BITS)
    print("receipt-based fallback cases", cases)


def phases():
    """Finite tables with hidden branches. Each row lists every outcome as
    (record, next state, elapsed, debit, safe). '*' is an obligatory phase.
    'done' certifies service and absorption. 'lost' is unfinished.
    """
    def step(to, ticks=1, charge=0, safe=True, obs="_"):
        return (obs, to, ticks, charge, safe)

    def menu(rows, cell):
        # Cells are lists of (hidden state, remaining clock, residual cap).
        if not cell or any(h < 0 or b < 0 for _, h, b in cell):
            return set()
        if all(s == "done" for s, _, _ in cell):
            return {"STOP"}
        candidates = set.intersection(*(set(rows.get(s, {})) for s, _, _ in cell))
        result = set()
        for a in candidates:
            groups = {}
            lawful = True
            for s, h, b in cell:
                assert rows[s][a]
                for y, t, dt, charge, safe in rows[s][a]:
                    lawful &= safe and dt <= h and charge <= b
                    groups.setdefault((y, h - dt), []).append((t, h - dt, b - charge))
            if lawful and all(menu(rows, child) for child in groups.values()):
                result.add(a)
        return result

    def root(rows, h=1, cap=1):
        return menu(rows, [("start", h, cap)])

    # The only response to a hidden harmful pre-approval write is too late.
    serve = {"serve": [step("done", charge=1)]}
    assert root({"start": serve}) == {"serve"}
    message = step("ready", 0, obs="serve")
    bad = step("ready", 0, safe=False, obs="serve")
    forced = {"start": {"*": [message, bad]}, "ready": serve}
    assert not root(forced)
    assert root({**forced, "start": {"*": [message]}}) == {"*"}
    print("forced adverse path", bad, "rejected before any veto")

    # Delayed harmful write on approve. The direct command is safe.
    pending = {"start": {**serve, "approve": [step("pending", charge=1)]},
               "pending": {"*": [step("done", 0, safe=False)]}}
    assert root(pending) == {"serve"}
    timeout = {"start": {"*": [step("ready", obs="silence")]}, "ready": serve}
    assert not root(timeout)
    inspect = {"start": {"check": [step("ready", 0, 1)]}, "ready": serve}
    assert not root(inspect)
    assert root(inspect, cap=2) == {"check"}
    prepare = {"start": {"prepare": [step("ready", 0)]}, "ready": serve}
    assert root(prepare) == {"prepare"}
    for reported in (True, False):
        charges = {"start": {"*": [step("high", charge=1, obs="1" if reported else "_"),
                                     step("low", obs="0" if reported else "_")]},
                   "high": {"commit": [step("done")]},
                   "low": {"commit": [step("done", charge=1)]}}
        assert root(charges, h=2) == {"*"}
        assert not root(charges, h=2, cap=0)
    refund = {"start": {"buy": [step("paid", charge=1)]},
              "paid": {"commit": [step("done", charge=-1)]}}
    assert not root(refund, h=2, cap=0)
    costs = ((0, 2), (2, 0))
    assert all(min(row) == 0 for row in zip(*costs))
    assert not any(x <= 1 and y <= 1 for x, y in costs)
    risk = {"start": {"serve": [step("done")], "risk": [step("good", obs="good"),
                                                        step("bad", obs="bad")]},
            "good": {"serve": [step("done")]}, "bad": {"wait": [step("lost")]}}
    assert root(risk, h=2, cap=0) == {"serve"}
    assert menu(risk, [("good", 1, 0)]) == {"serve"}
    assert not menu(risk, [("bad", 1, 0)])
    print("forced phases, actual debits, deadlines and root reachability passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    intake_service()
    phases()
    bounded()

