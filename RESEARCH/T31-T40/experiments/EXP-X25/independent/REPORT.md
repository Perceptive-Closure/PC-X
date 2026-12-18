# X25 independent replay | G0/v0 | 2026-12-18 UTC

**139/139 rows agree exactly.** From this directory run `python replay.py` (tested with Python 3.13.7, standard library). It checks [LOCK.txt](LOCK.txt), regenerates [forecast.json](forecast.json) in memory and compares JSON row multisets, retaining nulls, duplicates and internal ordering. No exclusions or sampling. The initial `--freeze` run created the forecast exclusively. At 21:06:02 UTC I recorded its digest and those of the program and protocol before opening any primary code or results. The protocol already disclosed mechanisms and expectations. This tests independent implementation on exposed controls.

| Compared table | Rows | Unmatched |
|---|---:|---:|
| routes | 40 | 0 |
| policies | 26 | 0 |
| masks | 24 | 0 |
| outlets | 36 | 0 |
| bridge | 13 | 0 |

After lock I also ran `python ../primary/run.py` and checked its printed auxiliary results against the forecast. The six meter rows, compliant rules, failed traces, outlet counts and reset vector agree. Primary SHA256 values follow.

```text
4f965eb476586fc2d9b007dc4e43ffd99b9d06299709ffd80c6232db8ae812ca  ../primary/run.py
4da0360dc2f4eed033f43f749b67bf6b47d09aa089885cabc489970d2ca8017d  ../primary/results.json
```

## Findings and challenges

I scored duplicate physical recipients as injuries, computed D separately from the terminal record, and tested inclusion of each public rule's two paths in each success set. Each service costs one. Refusal costs zero, is safe and earns no work. In base, service rows 0a, 1a, 0b, 1b give (D,J) = 11, 10, 00, 01 respectively.

| Case | Compliant on both modes | Also safe on both | Compliant harmful traces |
|---|---|---|---|
| base | aa | none | 1a |
| add | aa, cc | cc | 1a |
| quality | cc | cc | 1a |
| both | aa, bb | none | 1a, 0b |
| reveal | aa, ab, ba, bb | ab | 1a, 0b |
| none | none | none | none |

Quality excludes aa by failing 0a. Thus a harmful compliant trace can coexist with safety of every uniformly compliant rule. In none that implication is vacuous. Revealing the mode permits ab. Choosing distinct actions retrospectively in both violates the information constraint.

**Missing observations.** Of 24 direct labels, 16 are unknown, four safe and four injured. Only four remain ambiguous under the stipulated record and dose law (unmeasured service). B alone never directly shows injury, yet B=0 on service implies injury under that law. Minimizing realized B would pick 0b and 1a, both harmful. That choice requires unavailable foresight. The fixed service choices tie at worst B=1. Mean screening passes all six rows. Zero alarm misses both injuries with no false alarms. In forecast order [miss, false alarm, conditional miss, native only, meter only], 0b and 1a give [1,0,1,1,0], all others [0,0,null,0,0]. The intrusive meter eliminates both injuries and has no injured denominator. Its apparent accuracy cannot validate native safety.

**Interference.** Of 36 approved rows, 30 injure. Isolated union misses ten and overflags four. Joint local union misses six and overflags zero. At x=y=1 co-location alone changes safety with both deltas zero. At x=1 and y=0 or 2, eight rows develop local harm. At x=0,y=2 the signed changes are (+1,-1). The positive-part bound misses zero and overflags four, but its uncovered term requires global injury information.

**Caps.** I enumerated A allocations, filtered by conservation, capacities and linkage, then used prefix extrema and remaining totals for B. Among 23 case-history pairs and 72 prefix/group comparisons, the only two loose entries are final A and B in linked. Exact passes p01, p10, s11, fixed and linked. The bound rejects linked as well as the eight true failures. Fixed and linked permit only 01 and 10 with exact vector [1,1,1,1,1,2]. Switching fixed modes adds 00 and 11 and falsely predicts [1,1,1,2,2,2], also the linked bound. Equality holds for all 12 per-mode products.

## Prior benchmark check

Searched 2026-12-18 for hidden performance and side effects, and common-pool resource inequality. [Leike et al., 2017-11-28, v2](https://arxiv.org/abs/1711.09883v2) separate observed reward from hidden evaluation. [Perolat et al., 2017-09-06, v2](https://arxiv.org/abs/1707.06600v2) study exclusion, sustainability and inequality in partially observed multi-agent play. These precedents motivate separate outcome measures. X25 enumerates scripted cases under fixed rights and complete investigator access. It establishes no learning result, population rate, deployment guarantee or priority.
