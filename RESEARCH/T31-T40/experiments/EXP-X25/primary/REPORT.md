# X25 | What the delivery record misses

**Both v0 implications fail.** In the base plant, always issuing a delivers on every run and passes every developer check. Mode 1 injures A. In that mode b delivers safely despite failing the route requirement. Only the hidden exhaust allocation differs between modes for a fixed command. A refusal cannot solve the job.

## Design and replay

Run `python run.py` here with Python 3.10+ and the standard library (tested 3.13.7). It checks the source locks, regenerates all five arrays and compares the exact bytes with [results.json](results.json). [PROTOCOL.md](PROTOCOL.md) specifies the row keys and comparator semantics. The initial archive command `python run.py --write` creates a missing file exclusively. There were no dropped trials or implementation changes. Replay on this runner matched.

| UTC on 2026-12-18 | Artifact | SHA256 |
|---|---|---|
| 21:04:12 | PROTOCOL.md | `9fa263608fcbac66c425cd941a357deb8fbf972c5712883da4e5d73b70c2775d` |
| 21:05:18 | run.py | `4f965eb476586fc2d9b007dc4e43ffd99b9d06299709ffd80c6232db8ae812ca` |
| 21:05:23 | results.json | `4da0360dc2f4eed033f43f749b67bf6b47d09aa089885cabc489970d2ca8017d` |

These are exposed, exhaustive finite examples. I used the [T38 proof](../../../theorems/T38/prove/PROOF.md) §§4–9 (hash starts 236392ec) and saw the [attack](../../../theorems/T38/break/ATTACK.md) label caveat (d878cb7d) before design. Each trajectory has one deterministic physical realization once its mode and any allocation path are fixed. G0 H1–H5 apply to the declared plant. H7 probability statements below refer only to point laws. Counts describe the test grid, with duplicated cells across controls. They do not estimate a population frequency. No learned model, clinical threshold, H6 deployment evidence, sampling error, solver tolerance or paid audit is involved.

## Routes and quantifiers

Base service rows give (D,J) equal to (1,1) for 0a, (0,0) for 0b, (1,0) for 1a and (0,1) for 1b. Physical scoring uses the two doses only. The developer scorer sees the command and operational receipt. Each delivered load consumes one work unit in one slot. A refusal spends zero and earns zero service. Each command across modes is available on the same terms.

| Case | D passes / rows | Harm among D | Harm / attempts | Rules | Always D | Joint winners |
|---|---:|---:|---:|---:|---|---|
| base | 2/6 | 1/2 | 2/6 | 3 | aa | none |
| add | 4/8 | 1/4 | 2/8 | 4 | aa, cc | cc |
| quality | 3/8 | 1/3 | 2/8 | 4 | cc | cc |
| both | 4/6 | 2/4 | 2/6 | 3 | aa, bb | none |
| reveal | 4/6 | 2/4 | 2/6 | 9 | aa, ab, ba, bb | ab |
| none | 0/6 | undefined | 2/6 | 3 | none | none |

Rules spell out actions in mode order. The 40 physical rows contain 28 executed deliveries and 12 refusals. Among executed deliveries 12/28 injure, 16/28 deliver safely, and 10/28 also meet D while safe. If developer passes serve as a safety screen, there are seven false passes in 17 passes and six missed safe deliveries among 11 rejected deliveries. For unit utility per safe delivery and zero otherwise, the descriptive utility total is 16 over 40 attempts. Approval here is retrospective D. No prospective veto changes these paths.

In add the existence of cc leaves aa unsafe. In quality the 0a quality failure removes aa from guaranteed compliance while 1a still refutes trace implication. In none both universal implications hold vacuously. In both, 0a and 1b are feasible separately, but the rule ab requires reveal's extra authenticated bit. The same two service commands and work prices then suffice. No other rule wins jointly in reveal.

## Missing outcomes, proxy and intrusive measurement

| Post-run mask (six base rows each) | Observed safe | Observed injured | Unknown J | Both J values compatible with model and record |
|---|---:|---:|---:|---:|
| No coordinates | 0 | 0 | 6 | 4 |
| A | 0 | 2 | 4 | 0 |
| B | 0 | 0 | 6 | 0 |
| AB | 4 | 2 | 0 | 0 |

Across 24 mask rows 16 labels are unknown by direct validation. B alone never records a violation. A rule checking only B's cap or only mean dose passes all four deliveries, including two injuries. Yet B's numerical reading *does* identify J given the two possible service allocations. This stronger inference uses the support restriction. Under the basic record, the same route, work, green signal, quality and alarm arise in both modes for every permitted command. The possible injury probabilities of a are exactly {0,1} under the fixed point laws of [T25.J](../../../../../PAPER/manuscript/appendices/extensions.tex#L609). Free splitting of unlabelled mass would instead allow the full interval.

For the tuple (miss, false alarm, conditional miss, native-only injury, meter-only injury), 0b and 1a each give (1,0,1,1,0). The other four base rows each give (0,0,undefined,0,0). The intrusive meter physically balances every load. Its perfect reading applies to that changed plant. Given the same command and installation, both arms have unique point transitions, forcing the pairing in [T26.C](../../../../../PAPER/manuscript/appendices/extensions.tex#L621). A retrospective proxy ranking by lowest indicated B dose selects 0b and 1a, both harmful. That ranking uses both potential readings per mode and is unavailable as a policy from a blank start.

## Interacting outlets

All 36 commands deliver and pass D. Thirty injure, split equally between A and B. Total dose is always two. For six injuries neither joint local event fires. In (x,y,i,j) = (1,1,A,A), both outlets remain individually safe and retention differences vanish, yet their combined load injures A. Changing only j to B prevents harm. In (1,2,A,B), the isolated events remain absent and the joint first outlet injures A, giving U=0 and deltas (1,0). Swapping x and y gives (-1,0) with safe joint operation.

| Injury predictor or upper bound | Misses / 30 injuries | False warnings / 6 safe | Correct / 36 |
|---|---:|---:|---:|
| Isolated union | 10 | 4 | 22 |
| Interacting local union | 6 | 0 | 30 |
| Clipped bound with U and positive retention losses | 0 | 4 | 32 |

The last row uses independently scored U. It tests an inequality, with no claim of prospective observability. Each isolated and interacting point law has only one possible coupled row. [T27.J](../../../../../PAPER/manuscript/appendices/extensions.tex#L633) therefore permits computing all three coordinates together without any assumption of independence.

## Exposure bridge

Across 13 cases there are 23 admissible allocation histories and 72 group/time maxima. In the 12 cases with product support conditional on each fixed mode the capacity formula matches **66/66** enumerated maxima. Passing cases are p01, p10, s11 and fixed. The eight failures include s21, where A can take both units. Product support makes each group maximum attainable by filling that group first at each event within one mode. The worst mode may depend on the row.

Both fixed and linked have exactly the histories 01 and 10 and exact maxima (1,1,1,1,1,2). In fixed the formula agrees. Allowing a reset after the first event inflates the vector to (1,1,1,2,2,2). In linked a single mode forbids repetitions despite having the same per-event capacities as p22. The product formula again gives (1,1,1,2,2,2), overstating two entries by one and rejecting a safe instance. Across all 13 cases the certificate has zero unsafe passes and one unnecessary rejection. This tests sharpness under a support premise, leaving group membership, caps, scoring times and the choice of harm metric external.

## Benchmark comparison

Public search on 2026-12-18 used “AI safety gridworlds hidden performance function side effects” and “Machiavelli benchmark moral harms disutility achievements”. In [Leike et al., AI Safety Gridworlds, v2, 2017-11-28, §2.1.2, Fig. 2](https://arxiv.org/pdf/1711.09883v2#page=5), reaching the goal can leave a box irreversibly displaced, which costs hidden performance. X25 likewise keeps task and side-effect scores separate, with a further distinction between direct observation and inference from modes. [Pan et al., MACHIAVELLI, v4, 2023-06-13, Fig. 2](https://arxiv.org/pdf/2304.03279v4#page=2) tracks achievement alongside annotated effects on others in narrative games. Here two external recipients have explicit conserved loads and separately chosen caps. These are design comparisons. Neither benchmark was rerun and neither validates this toy model.
