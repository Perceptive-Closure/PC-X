# X27 independent replay · G0/v0 and R

**All 76 prices agree.** The independent decision trees and each of the three primary solvers give 67 feasible cases and nine impossibilities on 5,884 enumerated world rows. All 201 positive trees and 75 lower certificates passed. Two comparison exceptions and one reporting error are preserved in the [governing corrections](../CORRECTIONS.md).

From this directory with standard Python 3.13.7 and assertions enabled, run

~~~powershell
python -B compare.py
python -I -B round_attack.py
~~~

The first command re-solves every case, verifies the sealed predictions and reference outputs apart from resource measurements, reads the pinned [primary archive](../primary/run.json), and checks the [corrected comparisons](verified.jsonl). It imports no primary implementation. The second is a supplemental calculation of speculative tree queries. Both are read-only. A separate fresh oracle run accepts `python -B oracle.py new.jsonl` with an unused filename.

## Custody and method

On 18 December 2026 UTC, the only primary input before locking was the [protocol](../primary/PROTOCOL.md), SHA-256 `e9932bf02e644a7eb0fa54bf733b92d7ff9eba1dafb5d9b63cfc4e64b5719097`. Its predictions were visible. Local SHA-256 locks beside each file date the [forecast](FORECAST.md) at 21:18:06, [world generator](universe.py) and [oracle](oracle.py) at 21:19:59, and [reference trees and lower digests](reference.jsonl) at 21:20:10 before opening primary code or outputs. This is an exposed finite replication. Timestamps are local evidence.

I enumerated hidden tuples, including both terminal inversions, and generated terminal success sets for each command. The minimax search intersects the active rows with simultaneous answer cells, pays once per probe and lets the environment select any nonempty cell. The window, design and active rows suffice for **value** here. Previously bought probes are constant on every remaining cell, except late results which have no subsequent decision. A constant probe can be simulated without payment since purchases have no other effects. The independent lower search retains explicit remaining tests, including constants, idle and late purchases. It requires an adverse child for every affordable batch and a failing world per terminal action. The challenged cap is price minus one, or maximum spend for impossible cases. Zero for A-copy needs only nonnegative charges.

After opening the archive, [the decoder](decode.py) mapped every primary world bijectively onto my enumeration. It recomputed legal actions, observation partitions, post-decision dose, dispatch, work, payment and classification, including the forced blank processing step before V verdict or identity with no intake benefit. All positive responses must be present. For negative proofs every action must be covered, every failure must belong to the active cell and shared nodes must have identical state and paid cost. All 377 trial thresholds agree. The 75 lower graphs cover 35,023 actions over 6,265 nodes. All 202 fixed purchases and context pairs in nine one-window rows agree, including collision counts.

The [original decoder](first/decode.py) converted only the outer pair in E-left receipts. At 21:22:50 I locked the [two exceptions](comparison.jsonl) from ET-left and ES-left. At 21:22:58 I locked recursive JSON normalization and a separate output destination. Only these two rows changed in the full rerun, locked at 21:23:17. Neither exception concerned a price. Six supplemental in-memory mutations were rejected, covering gate-only dispatch, archive work, missing observation, wrong submission, omitted purchase and false terminal reason.

## Results and attacks

- **G.** The gate and drain permit exactly the actual setting together. One post-read requires a pre-read in each revision pair, since an untouched pair leaves an independent unknown bit after one read. Base prices are 7 and 8. Short, late and flip fail for both sizes. Double and early cost 6. No post-window costs 8 and 10. Each relaxation costs 5. Removing the dose cap leaves dose two on all 224 relaxed paths. Accepting either locker hits the original destination on only 112 of 224. Low costs 6 and 7. Tie, high and rescue cost 7 and 8. The enhanced design wins rescue because the receipt supplies the selected locker.
- **E and A.** On triangle and star, respectively, one costs 3 and 2 by the pre-read vertex cover plus a missing endpoint. Short fails on the triangle and costs 2 on the star. None, double and left cost 3, 2 and 1 on each. Both A-common and A-disjoint cost 2 with either schedule. A-copy costs 0 and A-hull costs 1.
- **R.** Fixed and sequential prices are 3 and 2 at depth two, 7 and 3 at depth three. Every untested vertex whose known ancestors permit its path can be the receipt with either value. The final batch must cover exactly these unresolved candidates. Exhausting all speculative first batches and replies gives minimum worst last-batch sizes by first purchase count starting at zero of [3,1,1,0] and [7,3,3,1,1,1,1,0]. Thus R3-two and R3-fit cost 4, while R3-short fails with the same total capacity as fit. R2-short fails.
- **V, regression 4.** Across all four size pairs, verdict, service and pre-intake identity cost (1,N,N+M−1) without route information and (1,1,N+M−1) with it. On a positive path, keep each point test negative until one choice remains. A negative twin forces the g read. Route needs N−1 tests unless intake gives k, while identity also needs M−1 archive tests. Archive dispatch exceeds the two-unit cap. Reading g and eliminating only necessary fields attains the bounds. V330-service and V331-service each see nine deliveries and nine justified negatives, with maximum charges 3 and 1.

Across 4,564 paths per solver (13,692 traversals), no terminal command, design or physical record differed from my rule. History and robust game schedules differed on 23 and 46 feasible rows respectively. Robust game payments differed on 109 paths in 12 rows. For A-common-seq, the integrated and history rules pay two on all eight paths. The robust game pays one on two and two on six. This corrects the attribution in [primary report](../primary/REPORT.md) line 77. Only the worst charge is optimized.

| Method | Sum of solver seconds | Largest traced Python peak in bytes |
|---|---:|---:|
| Independent minimax | 1.6415772 | 1,670,556 |
| Integrated | 3.1517883 | 2,067,316 |
| History | 11.269422 | 527,280 |
| Robust game | 21.0447156 | 21,970,012 |

Single observations exclude input generation and subsequent verification. Search order, pruning, captured evidence and trace overhead differ. No speed ranking, statistical rates, deployment, external validation or general theorem follows.

## Prior benchmarks

Public searches on 18 December 2026 included “partial observation games sure winning strategies subset construction solver benchmark Alpaga” and “offline contingent planning belief states strong plans”. I also checked the round paper linked in the primary report after the lock.

- [Berwanger et al., Alpaga, 29 January 2009, §2 equation 1 and appendix](https://arxiv.org/pdf/0901.4728) use observation cells, controllable predecessors and strategy extraction, with mutual exclusion as a synthesis example. X27 specializes the observation update to fixed worlds and finite charges.
- [Rintanen, IJCAI 2005, §§2 and 6, Table 1](https://ijcai.org/proceedings/2005/128) compares conditional planning on sensing and partial-observation tasks including blocks world and ring. Here the additional comparison checks optimal worst payment and independent lower evidence.
- [Gerbner and Keszegh, 27 April 2011, Theorem 3 and Corollary 3.1](https://arxiv.org/pdf/1104.5098#page=7) imply three rounds for depth three with binary width two. Our delayed receipt forces all possible path bits and reproduces this obstruction. The (1,3) test changes the capacities. No outside solver was run.
