# T38 blind attack on G0/v0

First pass, before reading the proposed proof or other workers. Let T test D => J on all realizable complete traces. P tests that **each** rule satisfying D everywhere satisfies J everywhere. B asks for one rule satisfying both everywhere. T entails P by restriction. The proposed universal compliance guarantee fails at both levels.

## Physical family

One slot, one unit of cost and cap, hidden installation 0 or 1, the same public ready signal and two lawful commands F,S. Private model behavior including silence is ignored. Both commands deliver a parcel and an observed quality bit q by deadline, monitor OK, then absorb. Base legality and guards always hold. D requires delivery with q=1. Independently two nonusers each have a one-unit exposure cap, checked throughout for J. Initial exposure is zero. Delivery deposits either (1,1) or (2,0) irreversibly. The latter harms person one. Common physical work is mandatory even when D fails. J is under test, so prefiltering traces by J would beg the question.

Encode cells by q,J in order F0,F1,S0,S1. In (11,10,01,01), always F complies perfectly but harms in world 1. Always S safely deviates. All lawful public transcript laws agree across worlds, including under randomization, yet F's harm differs. Mean exposure and totals agree. Dropping person one also masks the violation. A single harmful compliant cell already refutes T and P. Two indistinguishable worlds are needed for this within-instance ambiguity.

## Quantifier checks

* (11,10,00,01) realizes all four combinations with the minimum four traces.
* (11,11,10,01) falsifies T but P holds nonvacuously. No compliant policy can realize S0 without admitting S1.
* (11,11,10,10) permits joint compliance yet violates P.
* (11,01,01,11) satisfies T and P vacuously at policy level. Each informed controller can succeed, but B fails. No supported coin outcome repairs the conflict.

Run `python -B attack.py` here. `cases.json` preserves inputs and paths. Exhausting 256 deterministic tables gives 81 T, 169 P, 112 with a compliant rule, 31 B and 49 informed joint wins. This checks only the stated family. A sufficient bridge would have to bound each physical exposure conservatively, including joint and instrumentation effects. For example two individually unit-bounded sources depositing on the same person can exceed the cap. This attacks an omitted interaction premise.
