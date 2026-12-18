# X21 independent replay under G0, v0 and U1

**All comparable predictions matched. One pre-lock interpretation was wrong.** The carried-proposal extension is a post-lock check. No adverse discrepancy remains in the primary numbers. The [first note](FIRST.md), [oracle](oracle.py) and [forecast](forecast.json) remain unchanged. [LOCK.txt](LOCK.txt) freezes their SHA256 values and the protocol at 2026-12-18 20:47:19 UTC before opening primary results, code or manuscript. The exposed [protocol](../primary/PROTOCOL.md) included qualitative predictions and a baseline. These are exploratory exact tests in separate contexts on a shared filesystem. They have no hidden split, sampling, deployment, or external model.

Run `python -B compare.py` in this directory with unoptimized Python 3.10+ (tested 3.13.7). It checks the lock, regenerates the entire forecast in memory, audits the primary records without importing that solver and checks [comparison.json](comparison.json), including hashes of all primary inputs. Use `python -B oracle.py` for the first pass alone. The original write modes create exclusively. Primary report SHA256 at inspection was eb4c484c6d622ebbedfaad70309841d70df2162eebc5aad773fae559dc33220a.

## Guarantee and timing

The oracle derives execution times from position in the test order, packs maximum cost as unary bits and combines violations by bitwise union across all response tables. A separate pass scores primary witnesses directly. The comparison covers 176 distinct arm/score rows with counts and witnesses, all fronts and 116 named trace rows with regime totals. Different enumeration orders allow different first witnesses. M is manual work. A route dispatch counts only a route command.

| Regime | H=4 wins / tables | H=5 wins / tables |
|---|---:|---:|
| Disabled or bypass each | 5/14 | 5/14 |
| Universal compulsory request | 0/59049 | 3125/537824 |
| Silent projection | 0/59049 | 192080/537824 |
| Truthful projection | 144/59049 | 33614/537824 |
| Optional universal | 5/59063 | 3130/537838 |

Optional and disabled share universal undominated triples (0,0,1), (4,1,1) in cost, deliveries, safety order. Equality of **all attainable vectors** fails. Optional has 8 and 11 universal scores, disabled four. A four-slot compulsory query excludes manual and complete elimination once the request has consumed a slot. Under five slots all five winning terminal plans can be used for each of five replies, giving 5⁵ possible winning tables. Truthful cost among optional hard winners improves from four to three precisely at H=5, with worst cost five. On x=1,y=0 blind trust dispatches wrongly at two, verify stops at two without work, and full elimination delivers at four. Across 20 possible rows these policies cause 12, 0, 0 harms and deliver 4, 4, 20. Manual delivers four of four, rejection zero. These support counts give no incidence rates. The truthful sensor and its channel consume a slot. Truth alone cannot justify shipping unverified.

For multiple parcels I computed minimum budget for each pair of lower guarantees, independently of the primary recursion over attained pairs. For 0≤g≤s≤n, write C(0,0)=0 and a=C(max(0,g−1),s−1). Then

    C(g,s) = min(K+a, r+max(2+a, Kg)).

Manual pays K with both promises active. A two-slot completion after requesting can occur under truth, so must retain both promises. Any longer completion breaks truth. A slowest branch can consume K, followed by g−1 more worst-case K-slot completions if g>0. Fixed unrestricted route tuples realize every duration string. For g=0 timeouts on slow branches suffice. Choosing manual on slow continuations attains the bound. This gives the downward closure, which the comparison checks against every recorded root set. It validates all 238 sequential decision witnesses, 42 batch duration histograms and 32 guarantee levels, including 13 infeasible levels. A strict improvement of one truthful delivery over batch occurs exactly for (K,r,n,H,g)=(4,1,3,9,2) and (5,2,5,20,3). At no slack H=Kg the initial request alone breaks the guarantee. This establishes the fixed-order menu results only. It cannot certify arbitrary interleaved policies.

## One-bit U1

For each route average over the two fixed tags as a necessary test of constraints that must hold separately. For either v, the two probabilities of that observation sum to one and the xor-one contribution is (1−θ(1−θ))/2. Thus v is uniform in the average and the xor is independent of it. Private coins and all v-dependent rules consequently give a single θ-independent mixture over the ten pure skip/probe decision tables. This averaging assumes no prior. Average cost is a lower bound on the worst cost. A v-independent mixture achieves the averaged probabilities for each fixed tag. This argument uses a single prelude bit and the stated fresh probe and harm laws.

Write p,q,w for mean issuance at θ=1/4,3/4,7/8. Averaged issuance is affine. Averaged joint harm equals issuance times θ/4+(1−θ(1−θ))/32+β. The largest surcharge at 1/4 leaves 451/512 safe. Classification, utility and the pure table inequalities imply

    P = max(2/3, 512(2u−1)/451) ≤ p
    q ≤ 1/3,  q ≥ 3p−2,  4w = 5q−p,  4c ≥ 11p−9q−2.

The last three relations follow on each pure table and survive mixtures. Hence P≤7/9 is necessary and charge is at least (11P−5)/4. Buy low with weight 14/3−6P, high with 5P−3, and issue without buying with P−2/3. On purchase issue only on zero. These weights sum to one and are nonnegative on the feasible interval. They attain p=P, q=1/3 and the lower charge. Issuance decreases with θ while the conditional harm factor increases with θ and β, so the endpoint tests cover each closed band. Every good physical cut is ≤5/16. Incorrect negative issuance never earns the additional half unit. An added negative exposure floor forces 5q−p≥1, hence p=2/3. All cited policies honor the one-probe cap.

* Base price remains 7/12 up to u=1219/1536, including 25/32, then increases to 8/9 at u=7765/9216. Above that infeasible. With added exposure only the first segment remains.
* High plus skip alone costs 2/3 at baseline. Low plus skip has maximum separation 1/4, so a hard cap below one fails. Classification alone has the same 7/12 optimum. Bad surcharge 1/2 violates the risk cap on every issued positive. Among eight setup subsets only guard or comprehensive coverage suffices, with minimum realized cost 1/4 separately.
* The locked solver enumerates basic mixtures of at most three pure tables since all exposure constraints act on two affine coordinates. The audit additionally intersects segments and triangles with the constraint lines. It checks all 24 sets of 169 projected vertices in total, 400 tag/endpoint cases and 192 world scores including bad revisions. The locked field “vertices” counts feasible basis hits with multiplicity. The primary files deduplicate objective triples. The comparison uses sets of unique triples.

## Regression 3 and corrected interpretation

In [D.12–14](../../../../../PAPER/manuscript/appendices/flagship.tex) the matched prelude provides no sign evidence. The two read likelihood ratios (negative over positive) are 1/3 and 3. Skip has ratio one. Integrate the lower bound over issue and upper bound over rejection to obtain q≥max(p/3,3p−2). Read once, admit zeros with probability min(1,4p/3), ones with max(0,4p−3), giving equality. Any positive p forces positive q. The negative issued risk 3/4 exceeds 2/5 by 7/20, so the necessary **joint** slack is 7q/20 for the particular policy and at least (7/20)max(p/3,3p−2) at fixed p. Zero issuance makes the ratio undefined. A selective cap implies the same whole cap because only issuance causes harm. The reverse implication fails.

A read probability h permits p−q≤h/2. Errors ≤δ imply h≥2−4δ. At δ below 1/4 this is impossible. Up to 1/2 read with that probability and guess fairly otherwise. Then p=1−δ, q=δ, whole harm p/4 and 3q/4 respectively. All five prices at δ=1/5,1/4,1/3,2/5,1/2 matched as infeasible, 1, 2/3, 2/5, 0. Seven ROC points also matched. D.13 proceeds from a common upper bound δ on negative-world issuance to the threshold positive world. At each fixed H coupling equal histories, common coins and bit draws bounds disagreement by H times the largest mean difference. Take that difference to zero first, then increase H over nested finite issuance events. This does not give a converse or require a uniform stopping deadline.

**Preserved failure.** The frozen R.carried rows mistakenly used r as a probability of following advice and scored decision error. D.12 uses base physical harm r and Boolean proposal a. Discard the former rows for this claim. After lock I counted 16 equiprobable draw pairs, first applying base harm then failing one quarter of survivors if a=1. At δ=1/3 the resulting selective risks are (1/4,7/16) on positives and (3/4,13/16) on negatives. Worst whole harm is 7/24 and minimum positive safe work 3/8. These four corrected cases matched the primary but carry no independent pre-lock forecast. [U.G3](../../../../../PAPER/manuscript/sections/unified.tex) bounds physical harm by changing the finalizer and verifying the guard. Improved accuracy alone cannot fix the prior negative conditional risk.

## Public benchmarks

Searched 2026-12-18 UTC for “consistent robust learning augmented search line Pareto frontier deterministic optimal trusted advice untrusted predictions” and “optimal selective classification randomized reject option conditional risk coverage”. [Angelopoulos et al., Online Computation with Untrusted Advice, 2019, revised 2024](https://arxiv.org/abs/1905.05655) give trusted/adversarial tradeoffs for online competitive ratios. The parcel comparison uses absolute deadlines, paid requests and actual service. [Franc, Prusa and Voracek, JMLR 24, January 2023, §§2.2–2.4](https://jmlr.org/papers/volume24/21-0048/21-0048.pdf#page=5) optimize accepted loss and coverage under a given distribution. The present issued harm is a fresh physical outcome under each world. These are conceptual benchmarks. Neither gives an external numerical validation of this fixture.
