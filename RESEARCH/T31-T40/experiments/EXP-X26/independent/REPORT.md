# X26 independent replay · G0/v0

**No result discrepancies.** Of 28,684 designs, 667 win. The comparison verified all 39,070 released commands in the 667 winning decoders, all 1,137 collision certificates, 26,880 gate failures, 36 minimal winners, both cut predictions on every mask, all costs, greedy paths and all 66 method choices including abstentions. The nominal bank cuts falsely accept 236 designs. All 28,672 bank verdicts agree with recomputed cuts. There are no false rejections.

## Reproduce

From this directory with Python 3.13.7, standard library and assertions enabled, run these read-only checks.

```
python -B oracle.py
python -B compare.py
python -B ../primary/run.py
```

[Forecast](FORECAST.md) and [oracle](oracle.py) were [locked](LOCK.md) at 21:14:30 UTC on 2026-12-18, followed by the [output lock](OUTPUT-LOCK.md) at 21:14:45 UTC before opening primary results or code. The primary protocol disclosed its expectations, so the cases are exploratory. [Raw predictions](predictions.jsonl.gz) store case, design, four costs, cut verdicts and a decoder, omitted control or pair of rows. Triples encode mandatory answer, timely answer mask and target. For winners the answer is already masked by purchase. [Detailed totals](predictions.json) retain bases, error masks, greedy bits and costs. [Comparison](compare.py) imports only independent code. The primary runner checked separately has SHA-256 `3907cda0aa107b61d12919c6786255ac09f141ed436f0a7cd1525645b4d5d9f2`.

## Construction and attack

A missing E, T or F permits suppression. With I absent the same command can deliver either itself or its complement. Neither situation allows guaranteed service, even with known truth. With intact gates each block can use a reliable archive XOR bank answer, or majority among at least 2f+1 timely raw sensors under f flips. With at most 2f, partition the selected raws into two groups of size at most f. Flip the first group in a zero block and the second in a one block, choosing calibration to keep the bank reading fixed. If archive inversion is allowed it can hide this difference too. A common low event hides all raw differences, forcing every block to have a reliable archive. Thus for t timely raws the threshold cuts contain every subset of t−2f raws augmented by the reliable archive, where available. Common low reduces these to required archives or an empty edge.

The oracle checks each constructed winner or obstruction against all distinct potential triples as needed. Projection merges histories only when they share the target and all timely readings at fixed design, with identical prepaid costs and actuator choices. The checker separately verified all 1,078 primary fault records before this reduction to 764 case-specific triples, including overridden flips, the single shared H event and late L readings. The primary retained additional raw fault identities. All projected supports agree. Collision certificates need only exhibit a valid pair, so alternative witnesses were checked semantically.

|Case|Winners / masks|Exact mask, price|Count price|All raw or sensor + relay|Nominal cut false passes|
|---|---:|---:|---:|---:|---:|
|B|96 / 2048|463, 32|33|40|0|
|D|162 / 8192|7631, 48|50|48|0|
|X|66 / 2048|47, 33|33|40|30|
|L|84 / 2048|463, 32|33|40|12|
|C|64 / 2048|47, 33|33|40 fails|32|
|K|64 / 2048|463, 32|32|40|32|
|J|0 / 2048|none|–|40 fails|96|
|H|128 / 8192|559, 50|50|48 fails|34|
|U|2 / 4|1, 8|8|12|0|
|V|1 / 4|1, 8|8|12 fails|1|
|W|0 / 4|none|–|12 fails|2|

For B, the three-raw design costs (8,8,8,8) against (5,16,6,6) for one archive in installation, validation, monitoring and operation. D doubles the price penalty of counting items to two credits. Nominal picks fail on X, C, J, H and W. In L and K the cheapest nominal design still wins despite the false passes elsewhere. J rows 25 and 50 collide even if simultaneous faults are disallowed. Both relay cut methods reuse U and falsely accept V mask 3 and W masks 1 and 3. V mask 1 succeeds. Adding the relay makes the reading late, violating upward closure. W alone could instead be represented by an empty edge.

Greedy and fresh cuts match the optimum or correctly abstain throughout the banks. Both methods buy mask 1 in all relays including infeasible W. **Additional post-lock stress test.** Change only B archive validation from 11 to 9 credits. Exact buys mask 47 for 31 while greedy buys mask 463 for 32. Its initial raw gain per credit is 6/4 against the archive's 10/11. This counterexample is separate from the registered table.

The exclusive-action control has worst success at most 1/n by summing action probabilities, attained by uniform choice. Authenticated identification gives 1. The lock covered n=2 through 5, with n=6 added in comparison to match the primary. The three forbidden-action control passes every proper nonempty subfamily via an omitted index and fails on the full triple. Other G0 pricing and risk regressions concern different interfaces. These finite tests establish no general greedy guarantee, likelihoods, deployed safety or performance on real equipment.

## Prior benchmarks searched 2026-12-18 UTC

Queries included “minimum test collection problem sensor placement fault tolerant identifying codes test cover greedy” and “sensor placement fault tolerant water distribution networks resilient event detection test cover”.

- Douek-Pinkovich, Raviv and Ben-Gal, [The Generalized Test Collection Problem](https://www.eng.tau.ac.il/~talraviv/Publications/GTCP_Sep2019.pdf#page=5), September 2019 manuscript, §§2–3, (1)–(2′), Proposition 1 and Fig. 1. Their weighted sensor formulation directly covers the passive separation step after fixing execution rights and comparing only rows with equal mandatory readings. Set α=1 and label each reading by its required command. Their §4 benchmark merges indistinguishable fault states. X26 must retain opposed commands even on identical readings, yielding infeasibility. V violates the fixed-reading projection assumption.
- Sela Perelman et al., [Sensor placement for fault location identification in water networks](https://cs.vuse.vanderbilt.edu/koutsoxd/www/Publications/1-s2.0-S000510981630231X-main.pdf#page=5), *Automatica* 72, October 2016, Algorithm 1 and §§5–6. They use greedy coverage of distinguishable event pairs. X26 prices coverage of reduced edges and tests physical success separately. Neither external dataset was rerun.
