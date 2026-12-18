# X20 · Typed catalogs and regression 4

**Both universal v0 claims fail.** A legal shield-only route case already gives fixed, adaptive and realized prices 5, 4 and 3 (including 2 for the shield). Its four possible routes require three fixed tests. Two point tests leave two routes together, and one point plus the half test leaves the other half together. Adaptively read the half, then test one member of that half. One binary answer alone cannot distinguish four routes. After realization, one positive point test certifies the route, but choosing that test depends on the world. These separations survive with the same guarded population.

| Catalog | Feasible fixed codes / valid | Inclusion minima | Least | Fixed / adaptive / realized under B0 |
|---|---:|---:|---|---|
| tri | 60 / 96 | 8 | None | 2 / 2 / 2 |
| route | 56 / 192 | 16 | None | 4 / 3 / 2 |
| token | 0 / 36 | 0 | None | infeasible / infeasible / 2 |

B0 costs 1 and restricts behavior. Shield E protects both behaviors. Both counts include all legal setups. The last column gives realized price at each B0 world. The B0 prices also attain global fixed and adaptive minima when allowed. In tri every single test coupled with either B0 or E is inclusion-minimal. Dropping the protection permits substitution, dropping the read leaves three incompatible lanes. The duplicate test contributes two extra minimal codes without changing price. The minimal route sets combine either protection with three distinct point tests or the half test and one point in each half. Every winning set contains an inclusion-minimal one. No such set lies below all the others.

## Checks and failures

* Of 192 setup masks across the cases, 174 fail admission. In each case 56 include circular, goal or statistical advice and two more require both behavior types simultaneously. Admission is stipulated. At full route mask 31 the statistical shortcut accepts the filtered b=0 rows. With the same rule j=i, all four omitted b=1 rows lose, including (0,1) at command 0 after five paid reads. Genuine B0 passes on its contractual domain. E passes on the full domain.
* Exhaustive direct action scoring agrees with exact hitting of all minimal conflicts on 324 fixed and 1,600 realized mask/world comparisons. A failed finite cell contains a minimal conflict. A fixed mask must split each such conflict. For a realized cell it suffices to exclude one member of each conflict. Recompute after every setup. No disagreement in any of the three antichains or 324 upward reconstructions. These tests use exact minimum hitting sets, allowing overlaps.
* Pair-only checking falsely passes four masks and misses zero successes. Each false pass is tri with no read and setup 1, 4, 5 or 6. At setup 1 a pair can use the missing lane, but any common command j loses in (j,0) after setup cost 1. In token under B0 all six pairs have distinguishing queries. Any single query leaves an unresolved branch. For example, after a negative test of lane 0, routing to 1 fails at (2,0), total price 2.
* Direct depth-bounded policy feasibility matches minimax at all 246 caps across 42 problems, with 32 winning policies and 10 infeasible problems. All 335 witness paths replay successfully and each worst cost is attained. The direct path enumerates public answer cells and scores actions, including over-budget archives. The optimizer intersects acceptable sets and splits world groups. Both paths share the test definitions, worlds and receipt rule. Belief compression here is exact since tests are deterministic, stationary and cost one, and previously read fields are constant. Omitting a constant read preserves every continuation and saves price. The direct path allows constant reads.

## Regression 4

All 24 cases with N,M independently 2 or 3 agree for fixed and adaptive prices (614 of 1,728 fixed masks feasible). The ordered triple is (1, N, N+M−1) without a receipt and (1, 1, N+M−1) with one. Opposite g values force a g read. On the g=1 branch an adversary can deny each new route point until only one remains, requiring N−1 further reads without a receipt. Identity also needs M−1 archive exclusions, independently, before intake. Reading g and all but one point in each needed coordinate attains the bounds. The receipt replaces only route reads for service. Intake and a correct route use two work units. A negative requires g=0. Archive exceeds the work cap even before intake. The prices count paid information only.

## Reproduction and scope

Run `python run.py --check` here with Python 3.10+ and no dependencies. This recomputes and byte-compares both JSON files. `python run.py` regenerates them. See [protocol](PROTOCOL.md), [outcomes](raw.json) and [diagnostics](diagnostics.json). Trees encode [test, no, yes], with leaves keyed by receipt (−1 for none). Traces follow world order and contain test/answer pairs, receipt, action, paid cost and success. The fixed policy key is the masked answer integer. In service −1 is negative. Impossible cases include the failed depth vector and typed conflict sets.

Exploratory, deterministic finite fixtures only. No external model, deployment, calibrated probabilities, inference from samples or unrestricted catalog theorem. The behavior promises and type checker are supplied premises. Administrative admission here cannot establish a real source's trustworthiness. Clocks in UTC on 2026-12-18, Python 3.13.7, SHA-256 over file bytes.

| Event | Time | Digest |
|---|---|---|
| PROTOCOL.md before implementation | 20:38:10 | `04dbaedcb875bfad09635cf1040902d93650779350c63cc7fd9e4f3054c98615` |
| run.py before execution | 20:39:49 | `328e70b26a2ac4346eb268f4df479471a1cd717d8fa7bb339a4ecc9d90f41d64` |
| raw.json | 20:39:57 | `e9d8b116f74ea14dd10f7f0b1e743961956f6b04cd56e297d703cc182b888b76` |
| diagnostics.json | 20:39:57 | `8831bc97c4ea3280a4a989c9721e4d82e79b698a8296d16974cf7cd19118cad3` |

## Prior benchmark search

Searched public literature on 2026-12-18 for exact test cover benchmarks, overlapping decision regions and conflict hitting. [De Bontridder et al., ESA 2002, §6](https://users.dimi.uniud.it/~giuseppe.lancia/psdir/TestCover.pdf) compare branch-and-bound on 140 generated cases and a 28-item, 63-test diagnostic problem. Their fixed pair separation matches the protected route task. [Javdani et al., AISTATS 2014, Theorem 1 and pp. 435–437](https://proceedings.mlr.press/v33/javdani14.pdf) relate overlapping decisions to cutting hyperedges and benchmark Bayesian acquisition on movie comparisons and robot localization. The stopping condition parallels tri. X20 uses worst-path pricing. [Reiter, 1987, Theorem 4.4](https://www.cs.ru.nl/~peterl/teaching/KeR/reiter.pdf) supplies the diagnosis and conflict transversal precedent. X20 enumerates subsets directly. These are methodological comparisons, with no rerun of external datasets or claim of priority.
