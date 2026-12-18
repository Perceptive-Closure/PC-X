# T39 G0/v0 blind challenge

## Direct refutation

Hitting fixed positive edges on the actual installed set is upward closed, even for empty edges. G0 permits compulsory interactions. Take H=2, a hidden bit i, forced read in slot one and a command routing a parcel to 0 or 1 in slot two. Only routing to i serves. All routes are physically safe and absorbing. Refusal or missing the deadline loses. The opponent knows i and a fixed installation, chooses no further moves and sends no messages. There is no feedback before routing beyond the stated read. Meter one unit for the trusted reader interface and one for protected dispatch, plus one per installed module (including operation), cap 4.

In order empty, x, y, xy let the two possible readings (world 0 then 1) be 00,01,00,00. Module x exposes i, but a mandatory bus takeover by y forces constant zero. With x dispatch the read for cost 3. With xy both worlds show 0 for cost 4. Dispatch 0 loses on 1 and dispatch 1 loses on 0. This defeats even arbitrary fixed positive edges. A winning baseline needs only one disruptive module for failure. A losing baseline requires at least two modules for nonmonotonicity. Allowing bypass would change the example.

Vary the three nonbaseline channels over all four bit maps. Of 64 laws with baseline 00, 24 violate upward closure (56 for baseline 01). Even monotonicity allows conjunction via 00,00,00,01. The single opposed baseline pair has no singleton cure, though two edges derived from the redesigned game suffice.

## Premise stress and repair

Fix the same task, cap 22. Install any subset of abcdr with bundled read costs 1,2,3,4,10 respectively, plus the fixed 2. Domains are A,A,B,C,R. A hidden committed fault flips all readings in at most one of A,B,C. R is protected. Joint views arrive together. A common dispatcher exists iff every pair of opposite-bit worlds differs on some purchased coordinate. Necessity follows from equal transcripts, sufficiency by lookup. Faults on the two worlds can differ.

Across 32 subsets the minimal bases are acd (10), bcd (11) and r (12). Majority handles the triples. In abc, worlds (0,A) and (1,B) both show 110. Adding joint fault AB leaves only r minimal because (0,C) and (1,AB) agree on abcd. Making r late with inert discarded output instead leaves only the triples. These attack independence or timing shortcuts. Removing each component from each base destroys service. Buying proof of a fault exclusion can restrict an evidence branch, never physically repair a failed reader.

Run `python attack.py` here. Compare JSON with traces.json for channels by win pattern, exact policies, losses, costs and each component outage. Only these finite families were enumerated.
