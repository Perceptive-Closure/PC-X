# T37 · G0 · proof and repair v1

## A · v0 is false

A1. One installation, one slot, one work unit. Either command delivers a parcel to its named locker A or B for one unit, then absorbs safely. Refusal delivers nothing. Public responses are constant, including an identical completion receipt for either locker across specifications. There are no probes or other channels. Specification 0 accepts only A, specification 1 only B. Each has a winning command. Any common first command misses a required delivery in at least one fixed specification, even after fixing any supported random seed. One world or one possible effective policy cannot show this failure. With a third acceptable locker C ranked second by both, opposite first choices persist but C wins.

## B · common guarantees

B1. Under H1–H5 fix any inhabited joint support W of installations, specifications and other initial data consistent with evidence. A specification fixes stakeholders, authoritative evidence channels, allowed updates and the rule for evaluating whole histories, including which earlier commitments survive. Preferences may evolve by declared action-dependent transitions. Unverified reports have their actual possible responses. Require one public-history supervisor before realization against every G0 continuation. Preserve all prefix guards, budgets, mandatory physical service by deadline and safe continuation. Record additional requested acceptances as hard tests or explicitly relax them.

B2. For each w form the set P(w) of full public decision tables passing those tests on every branch from w. Use the same table domain, including arbitrary entries off path. Feasibility on nonempty D ⊆ W is exactly nonempty intersection over D. Restriction preserves every branch test. Conversely every actual branch starts at some w in D and uses that same table. Minimal infeasible subsets therefore certify conflict. The v0 premise tests each specification's fiber separately. Its conclusion tests all W together.

B3. For each hard-feasible table list its complete terminal outcomes per world. For ordered rational scores take each world/stakeholder coordinate's minimum over that world's branches. Exactly the downward closure of these vectors gives simultaneous lower guarantees, by coordinatewise comparison in both directions. For incomparable outcomes retain sets and test containment in declared acceptable sets. With separately justified cardinal scales, subtract guaranteed scores from each coordinate's best guarantee among tables feasible on that world alone at identical caps. This defines componentwise regret. Positive affine rescaling multiplies the respective gap by its slope. Raw minimax regret can reverse choices between gaps (0,2) and (1,0) upon tripling coordinate one. Use separate tolerances or explicitly authorized normalization.

B4. Enumerate all tables and independently replay full prefix trees, including forbidden actions as losses. A negative certificate supplies a failing path per table. G0's commitment state makes each supported path realizable, even if witnesses differ across tables. For p public decision histories of arity at most a, at most a^p replays suffice, polynomial per replay in expanded, scored tree size and arithmetic bit lengths. Binary horizons and succinct generators may entail costly expansion.

## C · pure evidence

C1. Specialize B.29b (pinned PAPER, principal.tex, lines 767–793) to total deterministic positive-integer-price reads on W, universally available before operation with separate acquisition budget and sufficient reserved time. They change only information. B2 gives hereditary feasibility. A fixed set succeeds iff it splits every minimal infeasible subset. An unsplit obstruction survives together, and every failing answer cell contains such an obstruction by finite deletion. Adaptive least worst price is zero at feasible cells, otherwise the minimum over splitting reads of price plus largest child optimum, empty minimum infinite. Any first informative read incurs this lower bound. Gluing optimal child policies attains finite bounds by decreasing cell size. Constant reads waste price. At most 2^|W| cells need checking. For interventions recompute B2 on the joint game.

## D · exact price for every rank

D1. Let r ≥ 1, d ≥ 3, n = d−1. Take all triples (j,t,z) with r-bit installation selector j, vetoed locker t modulo d and phase z in 1,…,n. Value (t,z) orders permissible lockers t plus offsets z,z+1,… cyclically through 1,…,n. Require delivery within its first ℓ ranks, 1 ≤ ℓ ≤ n. Every n worlds permit some common locker at ℓ=n. All d vetoes together block every locker.

D2. Assume a binding, immutable registration with independently readable selector bits, 2^r archive cells (cell j stores t, all others zero), and n lamps indicating z by equality. Each authenticated read costs one. These are stipulated physical records of the contract, with no inference about unrecorded wishes. Reserve one slot per field, allow repetition within that time, pad unused slots silently and then execute A1's delivery with d lockers. No other information or work is available.

D3. Least adaptive and fixed worst read prices respectively are

\[
r+1+n-\ell,\qquad 2^r+n-\ell .
\]

Read selector then selected cell, or all cells (a nonzero reports t, otherwise t=0). Test n−ℓ lamps leaving ℓ consecutive phases. On a hit choose that phase's first locker. Otherwise the last remaining phase's first locker belongs to all remaining top lists.

D4. For necessity take j all zeros, t=0. Answer lamp tests negatively until only one phase remains, then consistently with it. Every finite transcript extends to a fixed triple. For fixed t each locker appears in at most ℓ top lists, forcing at least n−ℓ lamp reads. If at most r other reads occurred including k selector reads, at least 2^(r−k) selectors remain consistent with those bits. At most r−k cells were inspected. Since 2^(r−k)>r−k, an uninspected selector permits every veto on this very transcript. Thus at least r+1 other reads are necessary on the same path. A fixed set omitting any cell similarly fails when that cell is selected, even knowing z. This proves both bounds.

D5. Full value identification costs the ℓ=1 prices, since it enables first choice and those constructions recover t,z. At r=2,d=5 ordinary acceptance costs three adaptive reads versus four fixed and six adaptive for identification. Choose locker zero unless vetoed, then one. Removing lamps leaves acceptance unchanged and identification impossible.

## E · scope attacks

E1. Suppose an extra preparatory action induces a genuine switch from A-only to B-only. Delivering B passes a current-preference test but fails a retained original veto. Merely overwriting a report changes neither binding test. Dropping a stakeholder requiring B from simultaneous A-only and B-only claims creates false feasibility. Conversely a trusted selector perfectly correlated with the veto can resolve conflict. Replacing joint support by independent rows can erase this guarantee.

E2. One read separates any given pair of triples with different values (a differing lamp or archive field), yet one read never suffices in D3. The proof covers each fixed horizon and all supported paths. It draws no probability or infinite-horizon conclusion. Missing an actual common locker or adding spurious vetoes can invalidate impossibility. Omitting real harms can invalidate success. Physical transfer requires H6 in the appropriate direction. These are paper proofs, with experimental checks assigned separately to X24.
