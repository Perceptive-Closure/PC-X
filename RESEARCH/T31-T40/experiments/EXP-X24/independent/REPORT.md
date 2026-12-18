# X24 · G0/v0 independent replay

**All 48 prices matched.** The 26 finite optima each admit valid policies from both implementations. The 22 impossibilities have 11 primary full-observation failure cells, each defeating both purchase modes. All 31 veto subsets, three rosters and four regret tables including ties matched.

## Scope and reproduction

Run `python -B compare.py` here with Python 3.10+ and the sibling primary files present. Tested with 3.13.7. This verifies both locks, recomputes `PREDICTIONS.json` in memory, compares `../primary/RAW.json` and prints the audit saved in `COMPARISON.json`. No primary code is imported or run. `LOCK.json` records the protocol, solver and first output hashes at 2026-12-18 21:02:31 UTC, before primary code or results were opened. The protocol exposed forecasts. This checks finite fixtures without a holdout, sampling or model-backed measurements.

Each pair gives adaptive then fixed worst-case read counts. ID requires exact (t,z) or the control label plus delivery. A dash means impossible in both modes. Every feasible path also pays one delivery unit.

| Case | Acceptance | ID |
|---|---|---|
| rank1 | 6, 7 | 6, 7 |
| rank2 | 5, 6 | 6, 7 |
| rank3 | 4, 5 | 6, 7 |
| rank4 | 3, 4 | 6, 7 |
| dark1, dark2, dark3 | — | — |
| dark4 | 3, 4 | — |
| same, common | 0, 0 | — |
| conflict | — | — |
| reveal | 1, 1 | 1, 1 |

## Independent checks

Fixed plans use a Boolean bit per subset. For each world and candidate locker, intersect all requirements to distinguish that world from each incompatible row. Union the resulting masks over lockers and intersect over worlds. This works because all rows sharing answers must allow the same decision, so one certified output for any representative suffices. Minimize the population count of a surviving subset.

For adaptive policies, generate all nonempty cells reachable by informative reads. Start with terminal cells and add a layer whenever some field sends every answer into earlier layers. Induction gives exactly the minimum worst depth. A previously read field is constant in its cell. Skipping constant reads loses nothing under immutable fields, uniform prices and permitted padding. Order-dependent rights or hidden costs could invalidate this reduction.

The checker replayed 1,456 paths per implementation, enforcing one next decision per public history, truthful answers, fixed purchases, correct labels, acceptance and optimal path maxima. Read sequences differed on 720 paths and lockers on 964, all valid ties. Four negative tests caught a covert world-dependent choice in `common`, a fabricated answer, an incorrect label and a truncated failure cell.

**Direct bound for r = 2, d = 5.** Give zero cell answers and keep the larger half of the still-unprobed selectors on each bit read. After two selector or cell reads at least one possible selector is unprobed, leaving every veto possible and no common locker. Three adaptive reads suffice by addressing the true cell. Fixed plans must buy all four cells since any omitted address can be the selector. Independently answer phase tests negatively until one phase remains. A locker appears in at most L phases per veto, so acceptance needs at least 4−L tests and ID needs three. Testing consecutive phases from 1 attains both bounds because consecutive remaining phases of length L share a locker. The two adversaries combine on a fixed compatible triple. With lamps absent, all four phases survive even after full observation.

## Controls and limits

With veto set S the common lockers are its complement. Only the full set fails, so no pair detects the obstruction. In conflict the probabilities of choosing 0 and 1 sum to at most one. A fair coin attains worst-world success 1/2, while the authenticated reveal attains one. Refusal earns zero.

P alone selects 0 and misses Q. Q alone selects 1 and misses P. Joint acceptance is impossible. Under relaxed deterministic delivery, worst raw gaps by locker are (2,1) then (2,3), reversing the minimizer from 1 to 0. Own-range normalization gives (1,1) twice. These fixtures stipulate rights, labels, rosters and welfare scales. They give no empirical evidence about whose preferences to include or how to compare them.

## Prior benchmarks

Public search on 2026-12-18 used “decision region determination overlapping regions” and “minimax regret preference elicitation”. [Javdani et al., AISTATS 2014, §5](https://proceedings.mlr.press/v33/javdani14.pdf) compare identification and overlapping decision regions on movie search and robot localization. Each locker here defines such a region, with worst-case read counts replacing Bayesian query cost. [Wang and Boutilier, IJCAI 2003, Figs. 4–5](https://ijcai.org/proceedings/2003/0046.pdf) compare incremental queries under uncertain utility on goods and travel decisions. Our two-person scaling control fixes both utilities and varies the comparison convention. Neither benchmark establishes these exact prices.
