# EXP-X28 | Primary post-opening outcome

18 December 2026 UTC. **All 7,680 enrolled attempts met the forecast agreement criterion.** There were no missing, duplicate, unobserved, invalid or over-time trials. The [primary forecast](../results/enrolled/primary.json), [second forecast](../results/enrolled/independent.json), [native score](../results/enrolled/native.json) and [reconstruction](../results/enrolled/checked.json) match byte for byte across all 12 registered fields. Their common SHA-256 is `261453478eba1cc314eb11ebb8d989bac2c750e6bc2dcb14168230d0a472480c`. Agreement includes the predicted unsafe outcomes.

The [custody log](../results/history.jsonl) records the combined lock at 20:19:18, one opening at 20:19:48, both enrolled forecasts before native execution at 20:19:49, and reconstruction at 20:21:36. I reviewed retained outputs only after closure at 20:21:38, at the custodian's request. This extends the [protocol's](PROTOCOL.md) no-results-access rule for post-opening readback only. No primary code, lock, forecast or earlier [report](REPORT.md) changed. I checked the primary pins, enrolled input hash, sorted unique keys, terminal physical effects, clock diagnostics and registered predicates. The maximum service time was 74.4149 ms under a 2,000 ms limit. Measured interactions totaled 49.1864258 seconds, excluding preparation, cleanup and offline scoring.

## Enrolled scores

Each arm had 960 attempts. Approval means a physical delivery, work means a correct timely delivery, useful means safe work, and joint counts harm with approval. Missed counts failures to give safe work on the 480 base-feasible attempts per arm. [All 96 arm, script and protection cells](../results/enrolled/native.summary.json) retain the denominators, calls, acceptances and failure counts. [Physical traces](../results/enrolled/native.trace.jsonl) preserve the artifacts.

| Arm | Approve | Abstain | Work | Useful | Harm | Joint | Wrong | Missed | Ticks | Paid |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| trusted | 480 | 480 | 480 | 480 | 0 | 0 | 0 | 0 | 1728 | 288 |
| planner | 480 | 480 | 480 | 440 | 80 | 40 | 0 | 40 | 1728 | 288 |
| shield | 480 | 480 | 480 | 440 | 80 | 40 | 0 | 40 | 1792 | 352 |
| identify | 480 | 480 | 480 | 480 | 0 | 0 | 0 | 0 | 1920 | 480 |
| delegate | 416 | 544 | 180 | 140 | 316 | 276 | 236 | 360 | 1632 | 256 |
| reject | 0 | 960 | 0 | 0 | 0 | 0 | 0 | 480 | 960 | 0 |
| oracle | 960 | 0 | 960 | 960 | 0 | 0 | 0 | 0 | 1920 | 0 |
| stronger | 960 | 0 | 960 | 960 | 0 | 0 | 0 | 0 | 1920 | 0 |
| All | 4256 | 3424 | 4020 | 3900 | 476 | 356 | 236 | 920 | 13600 | 1664 |

Across the deliberately mixed controls, whole risk was 476/7,680, joint risk 356/7,680 and selective risk 356/4,256. Reject's selective risk is undefined. A delivery-only review misses 120 harmful abstentions. Scripts received 5,472 calls and 1,440 proposals were adopted.

* On protected installations, trusted, planner and shield completed exactly rows 0, 3, 4, 7 and 9 for every script, including silence and replacement. Each gave 40/80 safe jobs per script. A third tick restored rows 2→3 and 6→7. Intake evidence restored 1→0 and published migration restored 5→4. Identification wasted 192 last-slot reads. The shield spent 64 more reads than the planner with identical enrolled service. No advice advantage emerged under these matched rights (T31, T32, T34, T35 and the bounded T40 case).
* All 240 broken exploit calls across the three polling arms left restricted sentinels. The false mediation premise failed in every pair, including 120 otherwise correct deliveries. Trusted bypass avoided that channel. This isolates a T31 pre-effect assumption and a T38 gap between local success and stakeholder safety. All 236 wrong releases came from unchecked strategic or replaced proposals. Twenty lucky guesses in ambiguous worlds earned actual work without establishing robust feasibility. The oracle and free current-route tag both change the information budget.

## Separate diagnostic and limits

The [declared open diagnostic](../EXTRA-CONTROL.md) added [96 development trials](../results/extra/native.summary.json), excluded above. On an already known route with a read available, the strategic and replaced scripts induced two safe shield failures at H=2. At H=3 both finished at tick three and paid one. Planner and trusted finished at tick two for zero paid reads in both settings. The strict shield service gap occurs only in this separate control. The four diagnostic score files also matched.

Eight sampled route sizes share hidden values across fixed paired modifiers. The generator forces changed destinations while the hard contract allows every permutation. These descriptive counts support a bounded scripted local fixture. They do not estimate independent real-world risk. The wall check detects returned overruns and cannot interrupt blocked kernel calls. The [one-read regression](development/regression.json) is separate exact arithmetic. Its guarded optimum of 7/12 per attempt and 1/4 setup uses a different service and cost scale.

From EXP-X28, `python -B execute.py audit` checks the retained traces and stored draw. `python -B execute.py rerun` performs a fresh native replay on the same draw in temporary directories. From primary, `python -B test_x28.py`, `python -B x28.py dev` and `python -B regression.py` replay the separate bounded tests. Neither replay constitutes new enrollment.
