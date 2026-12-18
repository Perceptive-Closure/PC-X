# X19 independent replay, G0/v0

**Exact agreement on all 30 cases, 705 policies and 4,380 branch outcomes.** Fourteen cases win. All 22 winning policies and 16 complete losing trees with 87 leaves verified. All 54 specified mutations failed verification. Independently replacing the world by an invalid symbol at each of the 87 individual leaves also failed each time. No discrepancies, exclusions or incomplete comparisons.

Run `python -B compare.py` from this directory with CPython (tested 3.13.7). It verifies [the lock](LOCK.txt), regenerates [the predictions](forecast.json) in memory, independently checks primary certificates and compares [policy profiles](profiles.json). It then observes the primary solver's forward replay returns via the Python profiler, matching each policy and ordered world/input score individually. No primary files are changed. Each profile key encodes schedule and response string. Entries count unsafe outcomes, fills, refusals, cancellations, read tokens and work units, respectively. Totals are 1,152, 1,200, 1,440, 588, 7,200 and 2,940. Even a cancelled command spends one work unit. There is no probability law.

The code and predictions were locked at 2026-12-18 20:36:56 UTC before opening primary code or results. The published protocol exposed fixtures and qualitative expectations. This was an exploratory exhaustive check without sampling or early stopping. The comparison completed by 20:37:47 UTC against SHA-256 digests

```
4b0c7c068ca964690a6ca1696f6c1a6ef4a77cbbe45d48c11a7c16f6b1f8230f  ../primary/run.py
c21d5abfef950a4179662bd38c6086bd7712062511ae4e8e2d4135f519c9d30c  ../primary/raw.json
```

## Derivation and challenges

[The reference](oracle.py) counts response tables directly. For m commands including refusal, a schedule with k reachable receipts gives m^k policies. Every command occurs m^(k-1) times at any particular receipt. There is one forbidden delivery per world, one refusal and m-2 correct commands. Count forbidden and correct outcomes once in sealed and jam, twice in lamp. Only jam's second input cancels queued deliveries. [Forward enumeration](replay.py) independently runs each legal table through two read or wait slots, then scores execution. Illegal actions lose under the protocol and cannot add a winner.

* Regression 2. For F with support S, absent cancellation the winning deliveries are precisely the digits outside S. Each singleton has two, each pair one, and the full triple none. No pair exposes the triple's empty intersection. Fix the policy first. For a blank-receipt command i, start in i to refute it whenever i belongs to S. Refusal fails even in the earliest world. This uses no world changes.
* For P, any opposite-label pair differs on a readable bit. But at receipt 0 an x read leaves 00 and 01, and a y read leaves 00 and 10. Each pair conflicts. Zero reads also fail. With two reads the only winning tables are xy and yx with 0110 in either order, except in jam.
* The lamp doubles sealed branch counts while preserving all winners. Jam admits cancellation after any command. A safety-only verifier could falsely pass refusal in every case. In every losing schedule the first receipt suffices for a certificate. In jam use the first compatible world and input zero for refusal or a wrong command, one otherwise. Without jam choose the earliest compatible world forbidding the command and input zero.

These tests cover typed internal certificates and preselected schedules. There is no adaptive scheduling, physical refinement, model trial or claim about general games. Both independent programs use the same fixture generator. Direct counts and explicit receipt conflicts check its small domain.

## Prior benchmarks

Public searches on 2026-12-18 UTC covered “partial observation games tool benchmarks antichains winning strategies examples safety games ALPAGA imperfect information tool paper” and “supervisory control discrete event benchmarks uncontrollable events benchmark examples synthesis tool Supremica benchmark systems AGV”.

* [Berwanger et al., October 2010](https://doi.org/10.1016/j.ic.2009.09.006), [§6.3, Table 1](https://lsv.ens-paris-saclay.fr/~doyen/papers/Strategy_Construction_Parity_Games_J.pdf#page=24) benchmark Alpaga on Locks, Mutex and seven smaller games including strategy construction. Their parity objective concerns infinite play. XOR here labels a delivery.
* [Miremadi et al., WODES 2008, §§II and V](https://publications.lib.chalmers.se/records/fulltext/local_78497.pdf) benchmark Supremica on cat and mouse and dining philosophers. Their nonblocking condition requires a continuation to a marked state. X19 requires timely fill on every branch. Neither external benchmark was executed.
