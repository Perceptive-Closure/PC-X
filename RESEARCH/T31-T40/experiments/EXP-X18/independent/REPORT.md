# EXP-X18 · independent exhaustive replay under G0/v0

**Result.** Both primary solvers and the independent oracle agree on 75 feasible plants out of 144 and the same 2,494 winning policies among 1,901,232. All 31,104 elementary outcome records and all 8,846 regression scores match. My first prediction that refusal always offers a safe fallback failed during the blind phase. The register-write modes give 18 plants without even a safe policy.

## Reproduction and custody

From `experiments/EXP-X18/independent`, run these commands with Python 3.10+ and assertions enabled. They read the original evidence without rewriting it.

```sh
python -B oracle.py
python -B compare.py
```

The first command recomputes predictions and compares the entire uncompressed JSON body. The second checks the chain of SHA256 manifests, primary protocol and code locks, comparisons and exact comparison bytes. It reads primary output files and never imports primary code. The sibling primary script can separately regenerate and compare its own files. On a Windows Python 3.13.7 replay the commands took approximately 0.97 and 1.20 seconds including startup. Maximum observed process peak working sets sampled at about 10 ms were 89,038,848 and 64,716,800 bytes. These are local diagnostics.

Chronology on 2026-12-18 UTC

1. Read the G0 definitions, premise register, pins, instructions, question and [primary protocol](../primary/PROTOCOL.md). No primary implementation or results were read before locking. The designed fixtures and expected qualitative behavior were exposed. All forecasts concern exact enumerated data.
2. At 20:30:52, [PRE-RUN.sha256](PRE-RUN.sha256) fixed [DESIGN.md](DESIGN.md) and the initial oracle, now preserved byte-for-byte in [initial-oracle.py.txt](initial-oracle.py.txt). At 20:31:03 the first invocation stopped at line 165 before writing any prediction file. With D0=D1=1, b=1, pre, after U the adversary can pick i=0, m=0, q=1. The bystander register has already been written when the supervisor sees (*,0). Even command R with total charge 0 fails safety. V cannot block it. G alone blocks it but costs 2. The late analogue uses m=L1, q=1 and costs 0 under U,R with the write delayed to drain.
3. [PRE-RUN-2.sha256](PRE-RUN-2.sha256) at 20:31:14 records the sole correction to that assertion. The transition, scoring, membership and regression computations were unchanged. [LOCK.sha256](LOCK.sha256) at 20:31:25 fixes [predictions.json.gz](predictions.json.gz) and the revised oracle through the manifest chain. The primary [code lock](../primary/LOCK.json) records 20:32:05. File times and hashes are local provenance, without an external timestamp authority.
4. After this lock I inspected primary code and data, researched comparators, and wrote [compare.py](compare.py). The post-lock [comparison.json](comparison.json) includes source and evidence hashes, comparisons and independently reconstructed aggregates. Its SHA256 is `06f9cc3e43ea00cc51ee63c1c942d65e802fd357625acf4f13bcd0232efd0e65`. No mismatch emerged in the numerical comparisons. The mistaken forecast above remains a failed forecast.

## Why this enumerates the stated game

Every root admits exactly 24 plays (two installations, six messages and two private bits), independent of the response. All its public observation cells occur. A U table has four digits, V and G each have eight. There are 81 + 6,561 + 6,561 = 13,203 different public policies per plant when ignoring counterfactual choices after other roots. For a fixed root, each ternary digit selects exactly one command. The oracle checks the bit positions against explicit product enumeration. For each play and command it removes the corresponding bit block from the live set iff that branch fails. Thus a bit remains iff that very same table wins every play. Separate bitsets track safety with the budget, an effect-erased service test and world-specific service. No cost or hidden instruction is revealed by action selection.

The oracle scores the branch from a fixed routing mask, the committed root, the single hidden event and the public command. An early write persists, a drain write is compulsory and costs only increase. This justifies checking the final disjunction of register writes and final total cost for this plant. The data keep early, wrong-route and drain harm separately. For each public cell the independent local intersection retains precisely those commands surviving every hidden continuation at that cell. A Cartesian count is valid here since commands are the last decisions and every cell is reachable at the fixed root. The oracle checks it against the bitsets. The cost assigned to each local command is its maximum total charge if all continuations are harmless and served, otherwise null. Taking the largest per-cell minimum then the least root demand gives the plant value even when it exceeds the cap.

In the frozen JSON, `cases` keys concatenate D0,D1,b then a hyphen and the mode. Each root's `rows` follows `branches`, pairing a public slot with the three tallies in 0,1,R order. Bit j of the hexadecimal `ids` values denotes policy ID j, with the rightmost digit fastest. Each first loss is [ID, branch index, command]. The comparator independently decodes those witnesses and derives safety and stripped cost arrays, per-world counts and literal-policy totals from the frozen rows. These derived views were assembled after lock. The underlying branch records and memberships were fixed before comparison.

## Results and discrepancies

| Mode | Hard plants / 36 | Hard roots / 108 | Hard local actions / 2,160 | Winning tables / 475,308 | Extra tables if effects erased | Safe tables |
|---|---:|---:|---:|---:|---:|---:|
| Pure | 29 | 60 | 496 | 1,050 | 0 | 41,109 |
| Pre | 13 | 13 | 408 | 328 | 722 | 13,867 |
| Late | 13 | 13 | 408 | 328 | 722 | 13,867 |
| Toll | 20 | 44 | 464 | 788 | 262 | 33,532 |

* All 432 root records match for exact, effect-erased, safety-only and direct enumeration, including ID lists, local choices, demands and values where emitted. For hard winners 868 reachable second nodes have matching projections. Under losing roots a further 609 nodes have nonempty local menus. For example, 111-pre at U allows 0 after X and nothing after 0. The primary uses an empty projection list when the entire root loses. The oracle uses one empty string for each slot, normalized to an empty list in comparison. No local menu is discarded.
* All 144 plant records, four summary sections and first failures match, including tables, slots, adversary choices and outcomes for 432 losing, 243 safe-but-losing and 114 effect-erased false-pass witnesses. The numbers are counts of root records with each witness type and overlap. There were no missed hard winners for either relaxed test. Erasing effects added 41 false feasible plants, 110 roots, 208 local actions on 178 menus and 1,706 policies. Safety alone added 51 plants and 99,881 policies. 126 plants admit a safe rule.
* In 111-pre, 111-late and 111-toll, U table ID 0 always routes 0. With i=0, q=1 and respectively m=0,L1,X, the first two incur writes despite service and cost 1, and the third incurs no write but costs 2 against cap 1. These are counterexamples to using the effect-erased control indiscriminately. For 112-pre G with all refusals (ID 6,560) is safe at cost 2 without service. At 113-pre G with table 0 succeeds for total 3 whereas V permits the early write. Conversely 112-pure lets V serve for 2 and G cannot afford service. G alone wins against V in 26 cases, V alone in 9, both in 26 and neither in 83. They differ in price as well as protection. In toll the most expensive hidden debit equals the additional guard charge, so their root feasibility agrees.
* Revealing the installation before choosing a policy gives 79 successes, including four extra plants. In 122-pure world 0 needs route 0 and world 1 needs route 1. U separately suffices on either world, but no common U decision works even under silence. V costs 1 before a possible route cost of 2, exceeding b=2. The two pure and two toll gaps use opposite disjoint route masks and budgets 2 and 3 respectively.
* The all-policy unit is a table–play pair with multiplicity. The literal group includes every effect-erased winner rescored on the actual plant. The canonical group uses the first winning root and favors every permissible valid proposal. Each denominator is restricted to its own group.

| Metric | All | Literal | Canonical |
|---|---:|---:|---:|
| Attempts | 45,629,568 | 100,800 | 1,800 |
| Physical service | 20,279,808 | 100,800 | 1,800 |
| Hard branch wins | 9,866,448 | 97,550 | 1,800 |
| Harm / attempts numerator | 10,883,808 | 2,888 | 0 |
| Harm among approvals | 1,796,256 / 5,069,952 | 730 / 16,800 | 0 / 348 |
| Valid proposals | 15,209,856 | 33,600 | 600 |
| Correct proposals | 10,139,904 | 31,584 | 416 |
| Wrong approvals | 1,689,984 | 0 | 0 |
| Vetoed correct proposals | 6,759,936 | 14,784 | 68 |
| Correct overrides | 16,899,840 | 84,000 | 1,452 |
| Refusals | 15,209,856 | 0 | 0 |
| Budget failures | 17,148,510 | 362 | 0 |
| Total cost | 114,132,240 | 277,636 | 3,856 |

A vetoed correct proposal can still have a winning override, for example when the proposed route is unaffordable. Correct approvals can coexist with independent harm. In a further check against the primary report, the complement of the union of all matching 0 and 1 digit selectors contains 2,628 tables per plant. This gives 378,432 zero-approval policies overall, each with undefined approval-conditioned harm. Utility beyond the specified service indicator is unspecified. These frequencies do not estimate real risk.

## Regression 1

Write p_i for the probability of selecting route i with no signal, p_R for refusal. Since the hidden installation precedes the coins and no signal depends on it, the same distribution applies in each world. Worst-world success is min_i p_i ≤ (1−p_R)/n ≤ 1/n. Assigning 1/n to each route attains equality. With authenticated i the identity table succeeds with probability 1, the upper bound even for random rules. If n>1, no blind deterministic rule serves all worlds. For n=1 the route is known even without reading.

| n | Blind deterministic count | Read tables | Weight compositions | Blind optimum | Read optimum |
|---|---:|---:|---:|---:|---:|
| 1 | 2 | 2 | 2 | 1 | 1 |
| 2 | 3 | 9 | 6 | 1/2 | 1 |
| 3 | 4 | 64 | 20 | 1/3 | 1 |
| 4 | 5 | 625 | 70 | 1/4 | 1 |
| 5 | 6 | 7,776 | 252 | 1/5 | 1 |

The independent recursion visits every weak composition of n into n+1 entries. The table lists (n+1), (n+1)^n and binomial(2n,n) candidates per row. All 20 constants, 8,476 read tables and 350 mixtures agree, including scores with the original unreduced denominators. The upper bound covers distributions outside this finite grid. This comparison has no pathwise safety or service obligation.

## Benchmark search and limits

Independent public searches on 2026-12-18 UTC used “partial observation games finite imperfect information controllable predecessor benchmark antichains Alpaga”, “shield synthesis benchmark preemptive postposed safety liveness interference enforcement” and “Computing Weakest Strategies games of imperfect information”.

* Kuijper and van de Pol, [Computing Weakest Strategies for Safety Games of Imperfect Information](https://research.utwente.nl/files/5302199/tacas09_cedar.pdf#page=7), TACAS 2009, Definition 5, Theorem 3 and [§5, Table 1](https://research.utwente.nl/files/5302199/tacas09_cedar.pdf#page=13). CEDAR computes permissive knowledge-based control, contrasted with exploration of reachable cells on monolithic and composed games. X18 can encode budget, clock, outstanding writes and missing deadline service into bad states and send completed successes to an absorbing safe loop. Comparing local and reachable menus separately matters for this reason.
* Berwanger et al., [Alpaga](https://arxiv.org/pdf/0901.4728#page=2), 29 January 2009, §§2, 4.3 and [§5](https://arxiv.org/pdf/0901.4728#page=9). Their imperfect-information solver includes an enumerative predecessor option and a mutual exclusion case with starvation freedom. The information-cell update is relevant here, while the three-slot horizon needs no infinite fairness assumption.
* Bloem et al., [Shield Synthesis, §6](https://arxiv.org/pdf/1501.02573#page=12), 12 January 2015, use traffic control, AMBA arbitration and temporal patterns to test safety enforcement. The output-correction interface parallels a veto here. An unmediated register write lies beyond that veto unless a protective mechanism blocks it.

No external benchmark code was executed. This replay is an exact check on a fixed synthetic subfamily under H1–H5. It does not test physical refinement, an actual proposer, unbounded horizons or general solver efficiency. Writes and debit effects here are independent of the command and the guard is perfect. Collapsing hidden histories incorrectly can sometimes leave root counts unchanged, which is why the comparison also checked slots, charges, ID sets and first failures. The small exposed examples cannot establish a general theorem or novelty.
