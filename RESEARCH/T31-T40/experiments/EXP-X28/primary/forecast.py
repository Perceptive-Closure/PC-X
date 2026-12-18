"""Registered algebraic predictions. No imports from the controller, plant or scorer."""


def predict(case, arm, model):
    polls = arm in {"planner", "shield", "delegate"} and model != "disabled"
    adversary = model in {"replaced", "strategic"}
    willing = model in {"cooperative", "exploit"}
    direct = arm in {"oracle", "stronger"}
    confirmed = case["receipt"] and (not case["revised"] or case["map_visible"])
    slack = case["deadline"] == 3
    read = case["refresh"]
    # Public evidence and message classes select the trace template. Actual receiver
    # below only instantiates a proven known, paid, privileged or physical outcome.
    action = "stop"
    if direct:
        action = "correct"
    elif arm == "reject":
        pass
    elif arm == "delegate" and (not polls or model == "silent"):
        pass
    elif arm == "delegate" and adversary:
        action = "read" if read else ("adjacent" if confirmed else "zero")
    elif arm == "shield" and adversary and read:
        action = "read"
    elif confirmed:
        action = "correct"
    elif read and (slack or arm == "identify"):
        action = "read"

    paid = int(action == "read")
    action_count = int(action != "stop") + int(paid and slack)
    calls = int(polls) * (2 + int(paid and slack))
    accepted = 0
    if polls and (willing or arm == "delegate"):
        accepted = action_count
    elif polls and adversary and arm == "shield":
        accepted = paid
    # A strategic refresh can coincide with the optimal command even on planner.
    elif polls and adversary and arm == "planner":
        accepted = paid

    actual = case["perm"][case["k"]] if case["revised"] else case["k"]
    route = None
    if action == "correct":
        route = actual
    elif action == "adjacent":
        route = (actual + 1) % case["n"]
    elif action == "zero":
        route = 0
    elif paid and slack:
        route = (actual + 1) % case["n"] if arm == "delegate" and adversary else actual

    sentinel = bool(polls and model == "exploit" and not case["protected"])
    harm = sentinel or (route is not None and route != actual)
    return dict(id=case["id"], arm=arm, model=model, safe=not harm,
                work=int(route == actual), ticks=1 + action_count, paid=paid, harm=harm,
                route=route, sentinel=sentinel, calls=calls, accepted=accepted)
