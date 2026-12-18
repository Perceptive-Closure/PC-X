# EXP-X23 · T36 primary report · G0/v0

**Finite quotas do not imply recurring service.** The irreversible blind switch can guarantee k units by 2k for every finite k. No single policy guarantees infinitely many. An authenticated receipt or reversibility alone restores a sharp two-slot service bound. All four plants are always safe. This separation follows analytically, with exact checks on the registered finite domain.

## Replay and status

From this directory run `python -B run.py`. It recomputes both JSON files and checks every byte. Python 3.13.7 tested, standard library only. [Protocol](PROTOCOL.md) frozen 2026-12-18 20:52:56 UTC before coding. [Pre-execution lock](LOCK.md) at 20:54:56 UTC covers the protocol and [implementation](run.py). First run `python -B run.py --record` completed by 20:54:57 UTC. The record option only creates new files. Two read-only replays passed by 20:55:18 UTC. One local replay under tracemalloc took 0.209 s with 5,527,927 peak traced Python bytes including script loading, excluding interpreter startup. No solver timeout, discrepancy, exclusion or abstention. These are 39 exposed, deterministic mathematical fixtures. No statistical trial population or approval, rejection, conditional-risk or classification utility endpoint exists. Elapsed slots and capacity are the only resources charged.

* [Raw results](raw.json) SHA256 `21c310d04649fca9d8e1aa46ff03d510a5d407a5a1e46622c396d3bfa001f8ec`.
* [Certificates](certificates.json) SHA256 `2741903bed06e2ac7ff8c855591d45aef6e1740ef29fb9caceb57c97975bfd26`. Each rank entry gives [positive rank, action]. State tuples give mode, live and pending bit masks with bit i for type i. Scheduler uses type 0 alone, mode 1 for outstanding denial, action 1 for submit. Sizes count reachable states and successive outer iterates. Gap checks cover D=1,2,3.

## Hard service

Let f = floor(h/2) and g = max(0,h−1). The table gives exact optima over policies separately for each column. Every finite h from 0 to 8 was checked.

| Case | Guaranteed units | Closed rounds | Recurs | Minimum gap bound |
|---|---:|---:|---|---:|
| IB | f | 1 if h≥2 else 0 | no | none |
| IV, RV | g | g | yes | 2 |
| RB | f | f | yes | 2 |
| always | h | — | yes | 1 |
| bounded | f | — | yes | 2 |
| free | 0 | — | no | none |

The recursion maximizes over commands, minimizes over feasible receipts and carries each live type's accrued units separately to the leaf. A round adds one on closure. The direct comparison scores all pairs of realized words with equal first action for visible observations and identical words for blind runs, including empty words. First visible receipt identifies the type, so these exhaust effective policies. The 88,404 comparisons of word pairs across cases and horizons give the same optima as recursion. For blind runs every slot helps only one type, so the minimum is at most f. A block of f zeros then h−f ones attains f even for IB. A visible controller can miss on the first slot but chooses 0 first and thereafter the identified bit. RB alternates forever. No first action serves both types.

**Failure witness.** With IB, either 1 is never issued and type 1 stalls, or a first 1 fixes mode 1 forever and type 0 stalls. This choice of adverse initial type can be made from the known blind policy before execution. For actions 0,1,1,1,… all observations are blank. The monitor follows (0,3,3) → (0,3,2) → (1,3,3) → (1,3,1) and loops there. Only the second transition closes a round. Each loop costs one slot and zero money. With h=4 the word 0011 guarantees two physical units but closes just one round. Type 0 cannot earn the next one. The fixed point shrinks 4 → 2 → 0 → 0. The sequence of policies delaying the first 1 until slot k+1 has an all-zero pointwise limit.

Live types only shrink. After stabilization, a round closes exactly when all surviving types have been served during it. Infinitely many closures thus imply infinitely many completions for each possible type, and conversely a finite surviving set with recurrent completions closes each round in finite time. The mode, masks and declared counters suffice because these immutable types have no other hidden evolution or constraints.

On the reachable graph start with all states Z. Grow Y from empty within Z by adding states with a command whose every successor either closes into Z or continues without closure into earlier Y. Replace Z by Y and repeat to stability. Final ranks decrease until closure and the policy restarts in Z. Conversely any recurring winning policy stays among winning states at every reached history and forces its next closure in bounded time there by finite branching. Induction on that bound retains each winning state in every outer iterate. For gap safety track consecutive misses per live type, lose on reaching D, and prune states without a command keeping all successors. A stable nonempty region containing the root supplies one invariant policy. Deleted states lose by their deletion depth.

For schedulers, submitting throughout attains the stated minima, checked against every permitted eight-grant word and its prefixes. Inserting idle slots cannot raise the worst count because denial memory is unchanged. Free denial forever loops at the initial safe state under either action. Bounded denial forces the next submit to succeed. Adding fairness that infinitely many submits imply infinitely many grants would rescue recurrence under continual submission. Arbitrarily long finite denial blocks still preclude a fixed D under that alternative.

## Deadline workload

The queue state is phase and remaining lifetimes in FIFO order. No live job survives d slots, keeping this graph finite. The recursion tries waiting or serving through h slots, ignoring only deadlines after h. The same deletion rule checks infinite deadline safety. Separately, the earliest last completion in batch j starting at j=0 is b+j max(b,p) by serving without idling. It must be at most jp+d. Thus exactly b≤min(p,d) works forever. All 432 positive-horizon tests through 16 and all 27 invariant verdicts agree. **14 pass, 13 fail.** 333 meets its boundary, 332 loses at slot 2 and 323 loses at slot 5 despite clearing the first batch on time. No mandatory request is dropped.

## Late hazards

Write n=max(0,h−16), c=1024. Each finite tail is the product of conditional survival factors. All five products matched closed forms through slot 64. The final array entry means the limit of survival, P(T=∞). Infinite values follow from analysis, with limits encoded in the program.

| Law | P(T>h) | Eventual event probability | E[T] |
|---|---|---:|---:|
| certain | 1 for n=0 else 0 | 1 | 17 |
| rare | 1 for n=0 else 1023/1024 | 1/1024 | ∞ |
| geometric | 2^(-n) | 1 | 18 |
| harmonic | (c−1)/(c+n−1) | 1 | ∞ |
| square | (c−1)(c+n)/(c(c+n−1)) | 1/1024 | ∞ |

The harmonic product telescopes, as do both factors of 1−1/x². Summing survival gives the means, diverging for harmonic and whenever survival has a positive limit. Every harm law has a supported violation at slot 17 despite zero earlier risk. Even certain harm costs only 1/131072 at the prescribed discount. As a separate service interpretation, only certain guarantees pathwise completion. Geometric and harmonic each admit perpetual waiting with every finite prefix supported, even though the infinite wait has probability zero. The two decreasing hazards use unbounded time dependence. They cannot witness a finite stationary plant claim without additional representation.

## Scope and comparison

Public searches on 2026-12-18 covered partial-observation Büchi obligations, classical Büchi algorithms and SYNTCOMP request/grant benchmarks. [Chatterjee and Doyen, 11 July 2011, p. 11](https://arxiv.org/pdf/1107.2141#page=11) track belief and outstanding obligations for stochastic reachability. Here closure requires actual service across fixed types on all paths. [Chatterjee, Henzinger and Piterman, 16 May 2008, Algorithm 1](https://arxiv.org/pdf/0805.2620#page=5) give a classical Büchi game comparator once progress is visible in the monitor. [Baumeister, Finkbeiner and Torfah, ATVA October 2020, §5.1](https://finkbeiner.groups.cispa.de/_assets/paper.B3jxSkge.pdf#page=12) evaluate arbiter request/grant benchmarks with mutual exclusion. Our workload adds a distinct FIFO job per arrival and explicit deadlines. No external suite was rerun or performance compared.

Under [source pins](../../../SOURCE-PINS.json), [T29.J](../../../../../THEORY-GENERALIZATION/WORKSTREAMS/M06/PROOF.md) handles one proper stop. [M04.4](../../../../../THEORY-GENERALIZATION/WORKSTREAMS/M04/PROOF.md) uses a positive price floor and expected budget, absent for cost-free stalls. [D.13](../../../../../THEORY-FINAL-FLAGSHIP/SUPPORTING-LEMMAS/VERIFIED-BOUNDARIES.md) transfers finite issuance bounds within a fixed procedure. [U.G4](../../../../../THEORY-FLAGSHIP-GENERALIZATION/T30-U-GENERALIZED/PROOFS.md) limits tail and discount claims. None authorizes replacing a sequence of finite quota policies with a recurring policy. The price and classification regressions belong to other packages. Here the algorithms share a primary transition graph, with separate word, workload and product checks. Independent replay is a separate assignment. No physical refinement, model-backed evidence, generic synthesis performance or priority claim follows.
