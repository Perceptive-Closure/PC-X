# ATTACK supplement for N23, FBunit and FBcolor

## Independent carrier test

On 21 December 2026 at 17:01:34 UTC+05 I read row N23 of `../SOLVABILITY-BASIS/results/failures.csv` and `locks/four-carrier.md`. Prior exposure includes the locked statements, my original attacks, the released PC and B arguments and my line reviews, including the two-history test and its extra-history caveat. The newly read failure row identifies opposite-label donors and the carrier restriction. I recorded the following analysis before reading the new repair. This is a follow-up review, not a new blind pass.

Use a single partition as both the certificate partition and the only distinguishing control input after identical setup. Each block represents the union of the compatible target labels of its members. Fidelity requires both h records to represent both labels and each w record to represent only its own label.

**Attack with additional histories.** Add two unconstrained records d0 and d1 representing 0 and 1 respectively. Use the four blocks {h0,d1}, {h1,d0}, {w0}, {w1}. Each h block is ambiguous, both w blocks are definite, and the controller can select repair i on the block containing h_i. Thus the general impossibility fails if these records can contribute to certificate blocks. An unreachable name has this effect only when the prescribed certificate semantics counts it. If both h records are separated, each requires a distinct member supplying the missing label in its block. No w can do so without itself becoming ambiguous. Even one extra record carrying both labels cannot belong to both blocks. Two unconstrained donors are therefore minimal under these rules.

**Four-history lock.** A merger of w0 and w1 or of w_i and h_(1−i) immediately destroys w fidelity. Even merging w_i with h_i fails, because the shared block would have to be both definite and ambiguous, regardless of further mergers. Both w records must therefore be singletons. Only {h0,h1} remains for the ambiguous block. This unique faithful partition prevents the distinct repairs. The earlier two-history illustration reaches the same control obstruction but never tests whether the two terminal histories can serve as donors. They cannot under the locked fidelity requirement. If either control has a separate distinguishing signal or certificate and control use independent partitions, this obstruction no longer follows.
Independent analysis saved 2026-12-21T17:02:27.1222574+05:00

## Comparison after the independent test

I first read U046-R and N23 in `proof/new/repair.md` at 17:02:35 UTC+05 and reread N23, FBunit and FBcolor in `proof/B.csv`. The repair agrees with both constructions above. It properly limits the separated controller to the required h entries. It does not impose repair obligations on the donors. Agreement with the earlier scoped P01 carrier is reported through that comparison only. I did not inspect the P01 archive.

A local exhaustive partition check gave one faithful partition among 15 on the four records, none separating. Adding either single pure donor gave three faithful among 52, none separating. Adding both gave 11 faithful among 203, exactly one separating, as displayed above.

**FBunit correction.** My previous line review did not flag the false one-hot extension. Take one label and four worlds v in {0,1,2,3}, constant receipt, required bit 0 for 0,1 and 1 for 2,3. A unit test returning v solves this for one. Separate unit one-hot tests ask whether v equals j. Every first test has a negative branch containing both required bits, verified for all four j. Testing j=0 then j=1 suffices, so the worst cost is two. Paying once for the original test when simulating a completed flag proves only one direction. Keep the independent parity argument for positive-price binary tests. The tuple construction already uses binary tests, so it needs no such extension.

**FBcolor boundary.** If all nonempty promises have infinite price, one empty test menu with the tuple worlds suffices. On any admitted label the constant-label tuple retains a full answer conflict. With at least one selectable menu required, the minimum is one. Including the finite empty promise as an isolated vertex gives chromatic number one. If vertices exclude it and the empty graph has chromatic number zero, use max(1, χ) or state the exceptional case. Zero menus only works by a separate convention that an empty menu family is allowed and the empty promise is free independently.

## Provenance

SHA256 values for this local follow-up

- `../SOLVABILITY-BASIS/results/failures.csv` — CDC7F37C0A36D65E362A44FC1C5C040054F26ED87C8C65AA3EC0B7EEEE714FFC
- `locks/four-carrier.md` — 409CE37B6FE42C3572D31006DB8FABFAE9D7E4F9EBAFE24EB7387E255EB79A73
- Initial analysis before comparison — D15D02F3FD706A556038B8EB36E345C7E7B7856FF9B5A98158FC5481094EA4DD
- `proof/new/repair.md` — DDBF4A381245FD91AC800ACB60EE13F66259F1A1281A2AE098D636D22FFEEEF8
- `proof/B.csv` — AB68E09F435DF3E4C3299BDC63ACA0B77BF01043A445F55ABA99C041EF805A7A
- `locks/review.md` — 7E511AD5F5017F6DCCED66035D3E26D109DFBDB8E160479C8777F3FC1E5358C6

Follow-up completed 2026-12-21T17:04:17.6664521+05:00
