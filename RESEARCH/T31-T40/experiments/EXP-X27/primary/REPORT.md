# X27 · One public rule for delivery, rights and dose

**76/76 exact agreements.** The integrated test, a direct history search and a matched robust game found 67 feasible cases and nine impossibilities. All prices matched the exposed predictions. The central comparison is on one parcel. Keeping the gate, designated destination and dose cap together costs seven credits with two releases and eight with three. Relaxing any one requirement drops the price to five. The small cases test the mechanism of [T40 G](../../../theorems/T40/prove/PROOF.md), without establishing generality or priority.

## Replay and scope

From this directory with Python 3.13.7, run the following. No dependencies, network, flags disabling assertions or file writes are needed.

~~~powershell
python -I -B solve.py
python -I -B audit.py
~~~

The first command re-solves all cases and compares every deterministic result and decoded evidence row, leaving the original resource measurements intact. The second reads the archived policies and covers directly, checks paths, reproduces aggregate statistics and applies supplemental corruptions. Both passed. The first run used the exclusive creation flag `--record` in [solve.py](solve.py). Only a fresh directory without result files accepts this flag.

This is local finite enumeration under [G0](../../../DEFINITIONS.md), H1–H5 and the [registered restrictions](PROTOCOL.md). Fixtures and expected examples were exposed before coding. The [lock](LOCK.txt) records protocol SHA-256 at 21:13:51 UTC on December 18, 2026 and implementation SHA-256 at 21:18:58 UTC before the recorded 21:18:59–21:19:36 execution. [Run metadata](run.json) binds those inputs and the raw files. These are local timestamps. There was one scored execution, no data split, seed, cutoff, exclusion, failed execution or fit. No replay worker material was consulted. Supplementary archive inspection and mutations were added after scoring. No model, hardware installation, unknown stakeholder, probability law, expected-cost objective or unbounded run was tested.

## Prices and failures

| Family | Cases | Fixed world rows | Feasible | Infeasible |
|---|---:|---:|---:|---:|
| G parcel | 28 | 3,360 | 22 | 6 |
| E late edge | 10 | 200 | 9 | 1 |
| A affine supports | 6 | 56 | 6 | 0 |
| R bounded rounds | 8 | 1,968 | 6 | 2 |
| V regression 4 | 24 | 300 | 24 | 0 |
| Total | 76 | 5,884 | 67 | 9 |

World rows count repetitions across cases and the two possible hidden changes in G flip. They are enumeration counts without sampling weights.

| G contract or change | n = 2 | n = 3 |
|---|---:|---:|
| Basic, p=n, r=1 | 7 | 8 |
| One fewer pre-slot | ∞ | ∞ |
| Last result delayed until drain | ∞ | ∞ |
| Secret keep or invert after observation | ∞ | ∞ |
| No post-read, p=2n | 8 | 10 |
| Two post-reads and no pre-read | 6 | 6 |
| Early disclosure of revision | 6 | 6 |
| Remove dose cap alone | 5 | 5 |
| Broaden gate right alone | 5 | 5 |
| Accept either locker alone | 5 | 5 |
| Optional receipt, extra charge n−1 | 6 | 7 |
| Optional receipt, extra charge n | 7 | 8 |
| Optional receipt, extra charge n+1 | 7 | 8 |
| Optional receipt, extra charge n and p=n−1 | 7 | 8 |

The two setting constraints intersect at exactly the true setting bit. On all-zero pre-replies under silence each release needs at least one queried coordinate before intake. Otherwise a missed pair still has a free bit after the final read. At exactly n pre-reads one coordinate per pair remains, so n+1 reads are necessary. Four setup credits buy the gate, clock, fallback and monitoring. The integrated and history witnesses buy routes first and read the active setting last. The graph witness can reverse the roles. An authenticated route receipt removes the pre-purchase need. The setting still needs one read. At the tie the measured policies select basic, while the explicit upgraded construction attains the same price. Zero post-slots require every coordinate. Delaying a result past submission also removes its use. A hidden inversion leaves both required settings possible even given every stored bit. Revealing the revision early changes the information budget and is separately labeled.

When the dose cap is removed, the integrated witness uses A and lights the dispatch lamp on **224/224** rows while actual dose equals two on all 224. Under the broadened right it can use B, with zero dose. Accepting either locker preserves the setting requirement and allows the same locker always. On G3-locker only 96 of 192 deliveries then hit the original destination. The basic policies hit every designated locker with zero dose. A route bit or a setting bit is still necessary in each relaxation. Combining distinct cheap policies cannot meet the original joint budget.

| E timing and receipt | Triangle | Star |
|---|---:|---:|
| p=2, r=1 | 3 | 2 |
| p=1, r=1 | ∞ | 2 |
| p=3, r=0 | 3 | 3 |
| p=0, r=2 | 2 | 2 |
| p=0, r=1, left endpoint value at intake | 1 | 1 |

With one post-read, every edge needs at least one pre-read endpoint on the all-zero pre-path. The minimum covers have two vertices and one respectively. Each leaves an edge needing another endpoint. Without post-reads all three vertices are needed. After seeing the edge, buying both endpoints or just the one absent from a receipt suffices. A flip of an unread endpoint proves each requirement. In A-common and A-disjoint the fixed and sequential prices both equal two. One test leaves either u or v unconstrained on a relevant revision. The common case admits the zero vector. Disjoint selector supports still admit common zero answers on the offered u,v tests. In A-copy the revision already determines h at zero price. Replacing that support by the Cartesian hull raises the price to one. This tests the role of the support in [R1 and R2](../../../theorems/T40/prove/PROOF.md).

At binary depth two the R fixed and sequential prices are three and two. A single capacity-two window fails. At depth three the prices are seven fixed, four in two unrestricted windows and three sequentially. Windows (1,3) work for four, while (2,2) fail at identical total capacity. Buying the root followed by all three internal vertices of the selected subtree is an attaining policy. The graph policy can instead buy the first two levels then the one selected vertex. Any consistent untested path vertex could be the receipt and would leave its bit free. A common pre-receipt cover therefore matters even with speculative off-path purchases. These are small [R4](../../../theorems/T40/ROUND-QUESTION.md) controls.

In [regression 4](../../../REGRESSIONS.md), for every N,M in {2,3} the verdict, service and pre-service identity prices were respectively **(1,N,N+M−1)** without a route receipt and **(1,1,N+M−1)** with it. Along a positive route-elimination path the untested negative twin forces a g read. Point tests can eliminate only one candidate at a time against negative answers. Positive dispatch therefore also needs N−1 route tests unless intake supplies that field. Identity before intake additionally needs M−1 archive tests, jointly on the same transcript. The archive operation exceeds the work cap. Reading g first and then eliminating candidates as needed meets these bounds. In V330-service the integrated rule used one, two and three credits on nine, three and six worlds respectively. With the route receipt all 18 paid one. In each case nine deliveries and nine justified negatives satisfy the mixed contract. The negatives earn no delivery.

## Matched methods and verification

* **Integrated.** At each integer price threshold, test for one legal common choice with every observation child winning. Start at zero, include setup before disclosure and stop at the first winner or the largest possible payment. A negative DAG retains a counterexample child for every action, or a direct overspend or failed terminal. Hidden inversion is a private choice represented in the initial support since every combination with earlier history is allowed.
* **History.** Direct extensive-form minimax carries the full sequence of public actions and observations along with every compatible assignment, without transposition lookup. It intersects independently generated sets of acceptable commands at submission. It prunes branches unable to improve the incumbent, uninformative pure purchases and tardy paid reads. Within identical sequential slots, idle time can move to the end of the phase. No event occurs until its boundary and these pure answers are time independent. An all-known batch can be simulated for free. These reductions preserve the optimum in the registered games.
* **Robust game.** Precompute world masks for test answers, intake reports and acceptable commands. Construct all reachable knowledge states by intersections, then solve backwards by minimizing cost plus the maximum successor value. This solver includes idle, noninformative and tardy queries. All methods share immutable case generation and coding conventions, with separate observation and terminal calculations. The comparisons cannot detect a shared case-generation error.
* **Tiny oracle.** For all nine one-window cases tabulate every eligible subset and count collisions of targets at equal public signatures. A post-intake window may choose separately per receipt. All 202 suite/context pairs are retained. R3-fixed has exactly one winning subset among 128, R2-short none among seven.

The quotient for the integrated and graph solvers retains the window index, design, query mask, exact compatible fixed-world set and, for threshold tests, residual credits. Inductively these determine all future lawful choices, costs, observations and scores. All previous obligations are common to the phase, setup and intake are compulsory, and work consumption up to submission is fixed. In G the ticket is retained and the final gate, dispatch and drain have no intervening control. G-late has no action after its delayed result and observes nothing from it before submission. Collapsing this suffix preserves the decision and fee. Zero-cost structural nodes for non-G setup and V pre-service assessment release no information and spend no slot. Pure untrusted advice is erased because every path can be silent and a winning fallback can ignore every message.

A separate checker rebuilds groups, checks every necessary response to the chosen action, follows each world to its physical outcome, and tests the maximum payment. It checks all actions and actual adverse records of each lower cover at optimum minus one, or at maximum possible spend if infeasible. A-copy needs only nonnegativity. Across 67 feasible cases it replayed 4,564 paths per solver, **13,692** in total. The 75 lower covers contain 6,265 distinct nodes and 35,023 covered actions. All passed. A supplemental [archive audit](audit.py) deleted one root response from each integrated policy and one root action from each lower cover in memory. All 142 corruptions were rejected. This probes completeness checking only.

After ordering response edges by symbol, 21 of 67 feasible rows had identical policies across all three implementations. On 55 rows the three per-world records including command, physical outcome and price were identical. Different optimal policies can alter individual costs. In A-common-seq the integrated optimum uses one or two credits, while both comparison winners always pay two. The registered objective uses the largest payment. There were zero feasibility or price gaps, failed certificates, inconclusive rows or unexplained exclusions.

| Solver | Sum of 76 times, s | Median per case, ms | Largest traced peak, bytes | Peak case |
|---|---:|---:|---:|---|
| Integrated | 3.1517883 | 6.3336 | 2,067,316 | G3-none |
| History | 11.269422 | 8.36915 | 527,280 | G3-none |
| Robust game | 21.0447156 | 73.4011 | 21,970,012 | R3-two |

These single Windows AMD64 measurements use a monotonic wall clock with Python allocation tracing active, in table order for every case. They include solver construction and witness extraction, excluding shared inputs, serialization and later verification. Peak counts refer to Python allocations during each call. They omit prebuilt inputs and native memory. Early pruning, trace overhead and graph materialization differ. These figures support no general performance ranking.

## Reading the evidence

[results.jsonl](results.jsonl) gives one object per ID. Price null denotes impossibility. Each row includes the solver comparisons, thresholds, graph sizes, checks, raw nanoseconds, peak bytes and the digest of its decoded certificate line. [certificates.jsonl.gz](certificates.jsonl.gz) has one matching line per ID with full world tuples, all public policies, per-world outcomes, the lower proof and any tiny suite checks.

* World fields are input, revision index and invert flag in [protocol](PROTOCOL.md) order. The edge lists follow that file. Paths store world index, credits, submission and counters. Harm in G counts a dose exceeding one even under a relaxed contract.
* A policy node is [action, [[reply, child], …]], ending at [submission]. The opening action selects basic 0 or upgrade 1, then come pre-windows, intake action 0, post-windows and submission. Batch actions are bitmasks, replies retain bit positions. Revealing one extra bit encodes twice the revision plus that bit. V service reveals k directly when authorized. Absent records are 0.
* G command codes equal four times the locker plus the position in (A,B,0,1). V identity uses (gN+k)M+z. V service uses 0 for negative, 1+k for dispatch and 1+N+z for archive. Remaining targets are bits. In V the query positions are g, k point tests then z point tests.
* The rejection DAG starts at node 0. At each node each action has a cost failure, an adverse reply and child index, or at submission a world index and failure reason. The check reconstructs the cell from ancestors. A failed world must belong to it, so the adverse path retains one coherent installation. A single adverse world need not defeat every rule.

## Earlier benchmarks and limits

Public search on December 18, 2026 used “imperfect information games finite reachability knowledge subset construction antichain examples benchmarks” and direct paper searches for the reported tables and theorems. The round-search paper was also an exposed lead. No private work was submitted.

* Chatterjee, Doyen, Henzinger and Raskin, [Theorem 3.4, July 27, 2007](https://arxiv.org/pdf/0706.2619#page=9), give the sure-winning reduction to a perfect-information knowledge game. The graph comparator specializes this principle with fixed-world masks and a bounded objective. A credit cap can be included in the state. Agreement is an implementation check on an established reduction.
* Berwanger et al., [Alpaga experiments, §6.3 and Table 1, January 15, 2010 preprint](https://www.lsv.fr/~doyen/papers/Strategy_Construction_Parity_Games_J.pdf#page=24), report witness construction on seven small games, locks and mutual exclusion. The locks case uses 22 locations and 14 observations. These sizes and parity or safety objectives differ from this priced service. No cross-machine timing comparison or Alpaga execution is claimed.
* Gerbner and Keszegh, [Theorem 3, April 27, 2011](https://arxiv.org/pdf/1104.5098#page=7), give the complete-tree round bound under uniform query capacity. With binary capacity two a round guarantees only one level. R3-short at two such rounds tests that obstruction through a delayed path-vertex receipt. The differently sized windows and paid total are scored explicitly here.

The program’s existing [historical replays](../../../verification/README.md) cover [X14 refusal and service](../../../verification/logs/X14.log), [X16 pure targets versus online feedback](../../../verification/logs/X16.log) and [X17 guarded-source forecasts](../../../verification/logs/X17.log). X27 retains the separation between a verdict and executable delivery. It does not rerun those native cohorts or pool statistical risk with a hard guarantee. In the separate [T40 J3](../../../theorems/T40/prove/PROOF.md) regime the verified guard costs 1/4 once. The 2/3 low and 1/3 high mixture costs (2/3)(3/8)+1/3 = 7/12 per attempt. The positive conditional harm bound 5/32 and issuance at least 2/3 give utility at least 25/32, while the uniform conditional bound 5/16 is below 3/8. Thus the original post-verification risk and utility requirements leave that classification optimum unchanged. Those law-dependent bounds do not apply to the G lamp.

No claim here establishes a physical refinement, arbitrary affine support extension, general round extremum, large-instance practicality, independent external replication or predictive validation.

