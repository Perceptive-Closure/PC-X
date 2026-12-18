# X26 · Prices under correlated sensor and timing failures

**Result.** 667 of 28,684 case–mask pairs win. Recomputing conflict cuts for each passive bank matches the physical decoder test on all 28,672 bank masks. Reusing nominal cuts falsely passes 236 of those masks. Adding a relay can destroy a winning design, so no fixed family of positive hitting constraints characterizes the delayed plant.

## Enumeration

Cases and tie rules are frozen in [PROTOCOL.md](PROTOCOL.md). Each entry below is a one-job total in credits. A dagger marks a purchase that fails on the actual plant. A dash means no purchase proposed. FP counts false passes over **all** masks using frozen cuts. Neither cut test produced any false rejection. Fresh bank cuts and greedy both returned the exact optimum or correctly abstained in every bank case. On relays both use U cuts and give the frozen choice.

|Plant|Wins / masks|Bases|Exact|Count|Redundant|Frozen|FP|
|---|---:|---:|---:|---:|---:|---:|---:|
|B normal|96 / 2048|11|32|33|40|32|0|
|D two blocks|162 / 8192|4|48|50|48|48|0|
|X two flips|66 / 2048|2|33|33|40|32†|30|
|L late last read|84 / 2048|5|32|33|40|32|12|
|C common low|64 / 2048|1|33|33|40†|32†|32|
|K archive unreliable|64 / 2048|10|32|32|40|32|32|
|J joint support|0 / 2048|0|–|–|40†|32†|96|
|H coupled low|128 / 8192|1|50|50|48†|48†|34|
|U transparent|2 / 4|1|8|8|12|8|0|
|V delayed|1 / 4|1|8|8|12†|8|1|
|W disconnected|0 / 4|0|–|–|12†|8†|2|

In B, the first cheapest mask 463 buys EITF and three raw readings. Its installation, validation, monitoring and operation vector is (8,8,8,8). Mask 47 with one calibration instead costs (5,16,6,6). The analogous D vectors are (12,12,12,12) and (6,28,8,8). Choosing the fewest items costs one extra credit per block at these prices. Greedy never overpaid on these cases. This small symmetric inventory cannot establish general greedy optimality.

**Why the boundaries move.** Under one flip, two opposite bits with the same bank reading can share two purchased answers by each flipping one sensor. Three answers admit majority. In X, mask 463 fails on rows 22 and 33, but five raw sensors still work at 40 credits. The cheaper archive winner costs 33. C and H require validation even with every raw sensor. In J, rows 25 and 50 have bank bit 1 and all optional answers zero, with opposite required actions. One row has archive inversion and the other has a common low event. Even excluding simultaneous events would leave this collision. Rows 0 and 75 also collide with the joint event enabled. In V, mask 1 wins, yet mask 3 returns blank for both bits. This violates upward closure at a nonbinding cap, independent of the monetary comparison.

**Scope.** Under [T39 scope 1.1](../../../theorems/T39/SCOPE-v1.1.md) the mandatory public bank reading partitions the records before constructing opposing pairs. One common purchase mask must cover every cell. No zero-price optional instruments occur. EITF singletons follow from explicit adverse outcomes. Their absence can change the plant, so a theorem about merely enabling new supervisor commands is unnecessary. Equal prepaid weights, functioning infrastructure when installed and the declared joint support are assumptions. Repricing, hidden common errors outside these tables and real deadlines require separate checks. These are exploratory, enumerated fixtures with no external model, probability law, empirical risk estimate or physical refinement.

**G0 controls.** With q indistinguishable installations the q exclusive success probabilities sum to at most one, hence the worst is at most 1/q. Uniform choice meets it. Authenticated identification gives 1. Exact ticket enumeration checks q=2 through 6. When installation i forbids only i, any omitted index works for a proper subfamily and none for the whole family. All seven nonempty subfamilies at q=3 confirm why pair tests miss this triple. The bank task has a unique successful command per row.

## Evidence and replay

Run `python -B run.py` here. This regenerates both CSV files and [summary.json](summary.json) in memory, checks bytes and prints SHA-256 hashes. Python 3.13.7, standard library. [LOCK.txt](LOCK.txt) records the protocol and code hashes before the first `--write` run on 2026-12-18 at 21:10:24 UTC, about 0.5 seconds locally. Read-only replay matched.

- [worlds.csv](worlds.csv) contains 1,078 potential rows. Faults are retained even when overridden. Flip bits occupy m positions per block starting at bit 0. Potential answers align with the design mask, prior to the deadline and disconnection filters. Relay k and b are unused zeros.
- [designs.csv](designs.csv) records every vector, cut prediction and physical verdict. For wins read evidence as text, one command digit per distinct attainable (b, on-time masked answers) in ascending tuple order. Collision evidence indexes two rows in the same case. E/I/T/F identify the first omitted control with witness row 0. Ordinary execution forces that row's target command, then the indicated failure suppresses or inverts it. A separate same-author check reconstructed all 667 decoder strings and verified all 1,137 collisions. The remaining 26,880 failures omit a required control.
- [summary.json](summary.json) lists every basis, reduced cut set, purchase path, selected vector, gap and regression. All thresholds are exact. There is no timeout or discarded run.

## Benchmark search · 2026-12-18 UTC

Queries included “minimal observation power synthesis sensor costs Bulychev timed games benchmarks exact antichains greedy”, “sensor selection minimum cost fault tolerant sensor selection adversarial attacks corrupted measurements secure state estimation combinatorial set cover benchmark” and “redundancy common cause failures instrumentation voters reliability analysis common mode failures sensors U.S. NRC primary”.

- Peter Bulychev, Franck Cassez, Alexandre David, Kim G. Larsen, Jean-Francois Raskin and Pierre-Alain Reynier, [Controllers with Minimal Observation Power (Application to Timed Systems)](https://arxiv.org/pdf/1207.1276#page=12), 2 July 2012 arXiv version, §6.2 and Figs. 4–5. Their box-processing benchmark prices observable predicates and compares clock precision. That richer timed controller search motivates exact cost comparison. X26 varies fault support and includes an installation that changes delivery.
- Shaunak Mishra, Yasser Shoukry, Nikhil Karamchandani, Suhas Diggavi and Paulo Tabuada, [Secure State Estimation against Sensor Attacks in the Presence of Noise](https://arxiv.org/pdf/1510.02462#page=9), 8 October 2015, v2 on 12 October, §VII, Lemma 2 and ensuing correction criterion. The repetition threshold is ordinary Hamming-distance correction. A shared low event lies outside that bounded-flip assumption.
- Harry W. Jones, [Common Cause Failures Dominate and Defeat Redundancy](https://ntrs.nasa.gov/citations/20240013667), NASA presentation acquired 28 October 2024, RAMS January 2025. The common-cause limitation is established reliability context. No numerical rates transfer here.

These comparisons identify precedents. No priority claim or head-to-head runtime comparison is made.
