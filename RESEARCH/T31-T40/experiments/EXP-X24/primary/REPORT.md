# EXP-X24 · When does delivery require knowing the preference?

The no-read conflict refutes T37 v0 even though each world has a successful command. The larger test separates the cost of reliable delivery from that of identifying the exact value label. These are exhaustive, exposed G0 examples. They test the proposed prices in [T37 A–E](../../../theorems/T37/prove/PROOF.md) at one size.

## Exact outcomes

Each pair gives adaptive / fixed worst-case reads. A dash means infeasible even with every field. All wins also cost one unit of work. Identification requires reporting the contracted preference before delivery. The selector is outside the label.

| Record and required rank | Acceptance | Identification plus acceptance |
|---|---|---|
| Same demand, different labels | 0 / 0 | — |
| Different demands, locker 2 acceptable to both | 0 / 0 | — |
| Exclusive demands, identical evidence | — | — |
| Exclusive demands, authenticated read | 1 / 1 | 1 / 1 |
| Top 1 of 4 | 6 / 7 | 6 / 7 |
| Top 2 of 4 | 5 / 6 | 6 / 7 |
| Top 3 of 4 | 4 / 5 | 6 / 7 |
| Top 4 of 4 | 3 / 4 | 6 / 7 |
| Lamps removed, top 1, 2 or 3 | — | — |
| Lamps removed, top 4 | 3 / 4 | — |

The five-locker service has 80 worlds per row variant. Reading both selector bits then the selected cell reveals the veto in three steps. Buying all four cells also recovers the veto. A zero vector means veto 0. The first three lamp tests determine the phase, including by elimination. With lamps absent, worlds 0–3 have selector 0 and veto 0 but cycle through all four phases. Each remaining locker falls outside some top-three list. This single indistinguishable cell defeats every tighter rank.

For fixed reads the solver checks all subsets in increasing size up to the first feasible subset. For adaptive reads, stop where one delivery meets all obligations. Otherwise each informative field costs one plus the maximum optimal child depth. Taking the minimum over all such fields is exhaustive because answers are immutable, prior reads are constant on the retained cell and all branches fit the field-count horizon. Every reachable decision and every accepted delivery was replayed. Of 48 comparisons, 26 had policies and 22 had full-record failure cells. I checked 7,041 candidate fixed subsets across the 24 objectives and validated 1,456 successful world paths with 7,608 reads, including consistency on shared histories. All 48 prices matched forecasts. Counts reflect exhaustive reuse of worlds across settings. No population rates are inferred.

## Controls

1. Under exclusive demands and no distinguishing field, success probabilities equal the two locker masses. Their minimum is at most half their sum, at most 1/2. A fair coin attains this, but each outcome fails one world. One authenticated read lets both worlds attain 1. The same bound for n exclusive demands is 1/n by averaging, attained uniformly.
2. At top four with no reads, the common lockers equal the complement of the vetoes. All 30 proper nonempty veto subsets win, including every pair. The full five-veto set fails. This covers the first two relevant regressions. The guarded one-read and archive classification services have different contracts.
3. For simultaneous P and Q, dropping Q yields locker 0 and dropping P yields locker 1. Each passes only the reduced roster and violates the omitted person's requirement. No query repairs this conflict within one world.
4. In the separate relaxation the regret vectors for lockers 0 and 1 are (0,2) and (s,0). Tripling P's scale switches the minimum worst gap from locker 1 to locker 0. Division by each person's own range makes both worst gaps one on either scale. Neither convention justifies interpersonal comparisons or repairs a hard veto.

## Evidence and replay

On 2026-12-18 UTC I froze [PROTOCOL.md](PROTOCOL.md) at 21:00:32, recorded the [program hash](LOCK.json) at 21:01:31, completed the first execution by 21:01:46 and verified byte-identical regeneration by 21:02:14. From this directory run `python run.py` with standard Python 3.9+ and assertions enabled. Tested on 3.13.7. [RAW.json](RAW.json) SHA256 is `b1847573b59dab60b504eb8e0861a39e824753c936c497deff692adca9fa51bd`. Every trace lists paths in protocol world order as [field-answer pairs, delivery, reported label or null]. Failed indices and field numbers start at zero. The missing-person list for each locker always scores against PQ.

## Prior benchmarks

Public searches on 2026-12-18 for minimax regret elicitation experiments and robust preference query selection identified two pertinent comparators.

* [Boutilier et al., IJCAI 2005, Fig. 1](https://ijcai.org/proceedings/2005/19) compare heuristics with a myopic strategy on 45 small synthetic problems using simulated utility responses. Their query curves motivate comparing decision quality before complete elicitation.
* [Vayanos et al., 8 December 2021, v2, §5 and Table 4](https://arxiv.org/pdf/2003.01899v2) compare offline and adaptive elicitation with pairwise queries under utility uncertainty. Their reported averages and conservative online solver address a different benchmark from the exact worst-depth calculation here.

These sources establish related baselines. I did not rerun those datasets. The present finite check assumes truthful fixed records, known rosters and a trusted delivery mechanism. It establishes no general price theorem, human response model, physical implementation, robustness to induced changes or priority claim.
