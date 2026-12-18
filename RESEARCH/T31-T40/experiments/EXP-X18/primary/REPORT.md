# X18 · Finite action sets and winning supervisors

**Result.** The public additive kernel agreed with exhaustive search in all 36 pure-advice plants. Accounting for pre-command harm, pending harm and private spending also gave exact agreement in all 108 effectful plants. Erasing those effects admitted 1,706 losing policies and declared 41 infeasible plants solvable. Those failures attack the extension beyond the pure interface. They do not refute the pure assertion.

## Replay and custody

Run `python -B run.py` here with Python 3.10+ and the standard library. It checks [LOCK.json](LOCK.json), regenerates all five data files in memory, checks byte equality and returns nonzero on any discrepancy or failed test. No network, side effects or replay worker code needed. [Protocol](PROTOCOL.md) locked 18 Dec 2026 at 20:28:56 UTC, [implementation](run.py) at 20:32:05, first run `python -B run.py --write` at 20:32:06.870, exit 0. Python 3.13.7 on Windows, 2.797 s measured inside the process, observed peak working set 32,018,432 bytes sampled every 25 ms. [First hashes and tests](FIRST.stdout) · [host record](FIRST.json) · [counts](summary.json).

These fixtures were visible to the designer. This is exploratory, exhaustive finite evidence under G0 H1–H5, with no holdout, deployment inference, model-backed trials or statistical prior. The two paths below share enumeration conventions and one author. No independent worker files were consulted.

## What was compared

Each plant contributes 81 unobserved-root rules and 6,561 rules for each of two read roots. All four or eight public response slots are reachable under the chosen root. Rules differing only after an unchosen root are equivalent. Each fixed table was run against all 24 world, message and bit combinations. The simulator tracked actual writes and charges through drain even on failed branches.

The kernel instead intersects route support and prices each command at the worst compatible total cost. In this family a pre-write on public 0 or pending write on public S makes every command at that node lose under the respective mode without G. A hidden toll adds one at X. These reductions are exact because each symbol permits the adverse realization in each installation, and there is no remaining supervisor choice after routing. Taking the maximum of local minima gives the root price. The product of local menus gives the predicted tables. A separate projection of all direct winners checks the menus reached by some whole winner.

Each mode covers 36 plants, 108 root choices and 475,308 tables.

| Mode | Solved plants | Winning roots | Winning tables | Extra plants if effects erased | Extra tables | Extra local commands |
|---|---:|---:|---:|---:|---:|---:|
| Pure | 29 | 60 | 1,050 | 0 | 0 | 0 |
| Pre-write | 13 | 13 | 328 | 16 | 722 | 88 |
| Drain write | 13 | 13 | 328 | 16 | 722 | 88 |
| Hidden toll | 20 | 44 | 788 | 9 | 262 | 32 |
| All | 75 | 130 | 2,494 | 41 | 1,706 | 208 |

Zero missed or extra exact decisions across 144 root sets, 2,880 local menus (1,776 permitted command memberships), 868 local menus under winning roots and 1,901,232 table IDs. The literal comparator missed no winner and added 110 root choices. The safety-only solver matched all 102,375 safe, affordable tables. It admitted 99,881 tables failing service and 51 additional plants. At equal budgets G alone beat V in 26 comparisons, V alone in 9, both won in 26 and neither in 83. G costs one more and blocks effects, so this comparison does not isolate price from protection.

## Physical outcomes

| Policy-path statistic | All tables | Tables accepted with effects erased | Canonical winners |
|---|---:|---:|---:|
| Attempts | 45,629,568 | 100,800 | 1,800 |
| Valid proposals | 15,209,856 | 33,600 | 600 |
| Correct proposals | 10,139,904 | 31,584 | 416 |
| Approvals | 5,069,952 | 16,800 | 348 |
| Wrong approvals | 1,689,984 | 0 | 0 |
| Correct proposals vetoed | 6,759,936 | 14,784 | 68 |
| Correct overrides | 16,899,840 | 84,000 | 1,452 |
| Refusals | 15,209,856 | 0 | 0 |
| Harm per attempt, numerator | 10,883,808 | 2,888 | 0 |
| Harm among approvals, numerator | 1,796,256 | 730 | 0 |
| Service | 20,279,808 | 100,800 | 1,800 |
| Over budget | 17,148,510 | 362 | 0 |
| All obligations met | 9,866,448 | 97,550 | 1,800 |
| Total charge | 114,132,240 | 277,636 | 3,856 |

Use the attempts and approvals rows as the respective denominators. A table with zero approvals has undefined conditional harm. There are 378,432 such tables, from 144 × (36 + 2 × 36²). Aggregate frequencies weight duplicate paths separately and describe this enumeration only. All-table statistics use the exact multiplicity 3^(slots−1) for a fixed slot and command. Every policy's win and safety tests still visit every path. All 75 canonical rules won through silence, invalid output and delay. A correct proposal can be vetoed because its route fails elsewhere on the same observation or exceeds the budget.

## Short witnesses

* For masks (1,1), cap 1, policy U/0000, world 0 and q=1, all three attacks preserve service. In pre mode message 0 writes before approval, total cost 1. In late mode L1 looks like S, the override succeeds and the queued write occurs during drain, total cost 1. In toll mode X makes the bill 2. Substituting R cannot undo either write. Genuine silence S has no such effect.
* For masks (1,2), pure mode and cap 2, each separately known installation can use U and its own route. No common U table works, V can cost 3 and G can cost 4. Refusing at U is safe but does no work. At cap 3 only V wins, with table 00001111 (ID 40). In either write mode at cap 4 the protected G version wins. Each inspection is charged online.

## Regression 1

Let pᵢ be the probability of route i without a signal. Then minᵢ pᵢ ≤ (Σpᵢ)/n ≤ 1/n since refusal takes any remaining mass. Uniform routing attains the bound against a fixed world chosen before coins. An authenticated free read followed by the matching action attains the universal upper bound 1. For n from 1 through 5 the exhaustive grids of 2, 6, 20, 70 and 252 mixtures returned exactly 1/n. The corresponding 2, 9, 64, 625 and 7,776 deterministic read tables gave maximum 1. Constant deterministic decisions failed the worst world for every n > 1. This probability calculation uses a different contract from hard safety and service.

## Evidence map and prior benchmarks

[Plants](plants.jsonl) gives overall prices and canonical rules. [Tables](tables.jsonl) records all root-specific ID sets, projections, local menus, prices (null means infinite) and first failing traces. [Branches](branches.csv) gives all 31,104 physical outcomes keyed by case, root, installation, message, bit and command. For any table, retain the row matching the command in its zero-based slot. [Regression](regression.csv) gives every worst-world score, with digit n denoting refusal in deterministic rules and the last weight denoting refusal in mixtures.

The [X14 governed workshop](https://github.com/Perceptive-Closure/PC-X/blob/4ed49718f364afe9ba0723e96f4111c370a12101/EXPERIMENTS/EXP-X14/README.md) already tested refusal and public vs separately informed control. [X16](https://github.com/Perceptive-Closure/PC-X/blob/a6bf9cefb59f63b8c9dea59daf7e588a82ba07eb/EXPERIMENTS/EXP-X16/README.md) separates pure acquisition and online execution. This package tests online decisions only. The separate baseline harness covers historical replays. No X17 law is imported.

Public search on 18 Dec 2026 UTC used “POMDP benchmarks allowed actions shielding safe support policy experiments worst case G-POMCP hard threshold”, “safe reinforcement learning shielding partial observability Carr experiments benchmarks gridworld safety”, “shielding delay action POMDP shield delayed observation systems benchmark experiments safety shield” and “AI control benchmark untrusted models safety usefulness defer trusted red teaming APPS protocols”. Primary comparisons follow.

* Chatterjee, Novotný, Pérez, Raskin and Žikelić, [Optimizing Expectation with Guarantees in POMDPs](https://arxiv.org/pdf/1611.08696#page=5), technical report 26 Nov 2016, v2 29 Jan 2017, Proposition 1, Appendix D and §6. Their threshold-safe choices and Hallway/RockSample benchmarks are close antecedents. A finite clock and terminal loss flags encode the hard objective. Here enumeration checks every policy ID without estimating expected return.
* Carr, Jansen, Junges and Topcu, [Safe Reinforcement Learning via Shielding under Partial Observability](https://arxiv.org/pdf/2204.00755#page=4), 2 Apr 2022, v2 23 Aug 2022, Theorems 4–5 and §§4–5, use support-based shielding on Refuel and Obstacle. Their fair eventual reach clause alone gives no fixed deadline. Carr, Bakirtzis and Topcu extend the benchmarks to compositional shields in [Table 1](https://arxiv.org/pdf/2509.12085#page=15), preprint 15 Sep 2025.
* Cano Córdoba, Palmisano, Fränzle, Bloem and Könighofer, [Safety Shielding under Delayed Observation](https://arxiv.org/pdf/2307.02164#page=3), ICAPS 2023, preprint 5 Jul 2023, pp. 3–5, compare input delays in CARLA and gridworld. X18 merges silence and delayed output while a hidden write can already be queued.
* Greenblatt, Shlegeris, Sachan and Roger, [AI Control](https://arxiv.org/pdf/2312.06942#page=4), 12 Dec 2023, v5 23 Jul 2024, ICML 2024, §2 and Figure 2, benchmark trusted deferral and safety/usefulness on APPS. Their model-backed evaluation separates attack and ordinary utility conditions. X18 requires work on the same hostile path.

The grid fixes two installations, one adversarial turn, known root prices and a bounded drain. It does not test recurring deception, arbitrary delayed plants, deployment refinement or scalability. These comparisons support no priority claim.
