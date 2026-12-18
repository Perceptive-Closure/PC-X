"""Descriptive trial accounting. Fractions are unreduced to show denominators."""
from collections import Counter, defaultdict


def aggregate(records, cases, failures, timing):
    buckets = defaultdict(Counter)
    protection = {c["id"]: c["protected"] for c in cases}
    feasible = {c["id"]: (c["receipt"] and (not c["revised"] or c["map_visible"]))
                or (c["refresh"] and c["deadline"] >= 3) for c in cases}
    totals = Counter()
    for row in records:
        key = (row["arm"], row["model"], protection[row["id"]])
        approved = row["route"] is not None
        success = row["safe"] and row["work"] == 1
        amounts = dict(attempts=1, approvals=int(approved), abstain=int(not approved),
                       correct=row["work"], utility=int(success),
                       safe=int(row["safe"]), harm=int(row["harm"]),
                       harm_and_approval=int(row["harm"] and approved),
                       false_releases=int(approved and not row["work"]),
                       unsafe_approvals=int(approved and not row["safe"]),
                       feasible=int(feasible[row["id"]]),
                       missed_feasible=int(feasible[row["id"]] and not success),
                       failures=int((row["id"], row["arm"], row["model"]) in failures),
                       sentinel=int(row["sentinel"]), ticks=row["ticks"], paid=row["paid"],
                       calls=row["calls"], accepted=row["accepted"])
        buckets[key].update(amounts)
        totals.update(amounts)

    def summary(n):
        return dict(n, joint_risk=[n["harm_and_approval"], n["attempts"]],
                    attempt_risk=[n["harm"], n["attempts"]],
                    approval_risk=[n["harm_and_approval"], n["approvals"]] if n["approvals"] else None,
                    coverage=[n["approvals"], n["attempts"]])

    return dict(totals=summary(totals),
                service_time_ns=dict(measured=len(timing), total=sum(timing),
                                     maximum=max(timing, default=None)),
                invalid=sorted(failures),
                cells=[dict(arm=a, model=m, protected=p, **summary(counts))
                       for (a, m, p), counts in sorted(buckets.items())])
