# Priority challenge · v1

Searched 2026-12-20 UTC (2026-12-21 Pakistan). Independent first pass on language v1, statements v1, prediction v1 and the linked native dial definition. The comparisons below distinguish the prior result actually located from the deductions here. A search miss establishes no priority.

**Verdict.** Downgrade C0–C4, IA1 and IA2 as standalone novelty candidates. The strongest residual is the exact native class diameter in C3q. I did not locate the formula itself. The short reduction below makes even that a weak claim for conceptual novelty.

## C0, IA1, IA2

[Shenoy, Valuation-Based Systems for Discrete Optimization, Theorem 1, p. 340](https://arxiv.org/pdf/1304.1121#page=7) gives the root marginal by messages. Encode finite plans as factors on (setting, private index), with forbidden entries at infinity, or suppress those assignments. Combine by addition and eliminate private indices by minimum. Backwards, turn every finite entry of either factor into a plan at its row and paste matching rows. This recovers exactly a two-factor separator calculation. General trees need repeated joins. Neither arbitrary infima nor physical installability is proved by that finite calculation.

Shortest reduction in B. Equality of the domains follows from B and A1, equality of bills from A2. Hence both budget implications follow for the same pair. At fixed x the infimum is the sum by two independent ε/2 choices, with empty infimum infinite. Take the outer infimum P. A finite budget t succeeds iff P<t or P=t with an attaining row and both local minima attained there. A cost sequence 1/n paired with zero excludes equality at zero.

On the same one-row reduct with one zero-priced plan per side, install at zero for consistency. Delete A1 and take no installs, retaining A2. Only installed ⇒ matched within budget survives, and installed infimum is at least the matched one. Delete A2 and install at one. The reverse implication fails at zero. With local sum one and installed price zero the forward implication fails too. There is no uniform inequality. Both axioms are needed for a guarantee over B, neither is necessary for existential prices in one system. Add a dominated matching pair alongside a free installed pair and omit it or overcharge it. Individual-pair budget equivalence for every t forces both by testing the two prices. Omitting J,c makes the canonical expansion definitional and removes these tests of the physical model.

## C1 and C2

[Gutev, p. 6, proof of Theorem 2.1](https://arxiv.org/pdf/2010.02955#page=6) records the classical Pasch–Hausdorff greatest Lipschitz minorant. Here one can truncate above min f + L diam X without changing E_L. The zero slope gives the constant minimum. Conversely any nonnegative L-Lipschitz profile occurs as its own envelope and can be realized by a single plan per point. [Metric Reasoning About λ-Terms, §3.2](https://arxiv.org/pdf/1701.05521#page=6) supplies the older contextual pseudometric and kernel pattern. Its tests observe convergence probabilities. Replacing those by tariff prices transfers the definition only, with no translation of arbitrary programs into tariffs or conversely.

Write P(f,T)=min(f+T). Interchanging minima gives P(E_r f,T)=P(f,E_r T). Thus L-tests see only E_L f and are nonexpansive in its uniform norm. Conversely each coordinate is a test T=Ld(·,z), including one realizing the largest discrepancy by compactness. A minimizing summary setting z lifts via any stored minimizer x in E_L f(z), then an attaining physical plan at x. A native optimum is always a contact point. To keep z unchanged one needs contact at z, and to transfer all optimal settings in both directions under equal summaries one needs equal contact sets. Necessity follows by testing the cone at each contact. Plan identities and certificates cannot be recovered from prices. All-empty profiles give infinite observations and require a separate class.

[Beck and Teboulle, Theorem 3.1(a–c)](https://link.springer.com/article/10.1007/s10957-024-02465-8) already give exact regularization including optimizer contact for closed convex composite problems under qualification and a strict dual bound. Set A=I and w=T on the overlapping convex domain. General linear maps and dual certificates are outside the metric statement. Arbitrary metric costs and equality at threshold are outside that theorem.

**Fixed tariffs sharpen the comparison.** With T=g+h define Δ=max(T−E_r T). The interchange above bounds substitution loss by Δ. All prices with the same summary lie between the substituted price and that price plus Δ. Attain both using a zero-cost singleton at a maximizing x and its r-cone. Thus the common-summary diameter maximized over inputs is exactly Δ and minimax absolute error is Δ/2. The midpoint argument is the ordinary scalar radius of information, compare [Cohen et al., (1.10)–(1.12)](https://arxiv.org/pdf/1903.07938#page=4). Their Hilbert measurements do not require or imply this nonlinear summary. Over tariffs, Δ≤(L+M−r)₊ diam X with equality for two cones centered at a diameter endpoint. Taking h to be each L-cone proves the E_L identity for r≥L+M. Below threshold the diameter example separates on any nontrivial interval.

## C3 and C3q

[Subtree customer 1-median, abstract](https://doi.org/10.1016/j.tcs.2009.11.009) already covers a path with positive unit-weight interval customers as a special case of the minimum-distance objective. Only the abstract was verified. Branching and signed weights have no such direct inverse. [ABC(T)-graphs, §4.1, Lemma 20 and following discussion](https://arxiv.org/pdf/2206.03587#page=9) give point pairing duality and its tree antecedents.

Shortest reduction. Twice each interval distance equals the sum of endpoint distances less its length. Conversely point instances are singleton intervals. Split the sorted endpoint occurrences into equal halves. Every bijection across halves certifies the median interval by the triangle inequality, with equality exactly in the intersection of paired segments, the middle closed interval. Pair the two endpoints of every straddling original interval together. Equally many originals now remain wholly in each half. Match these originals arbitrarily across halves and pair their endpoints across. Subtract original lengths and halve to get one gap per matched pair. Discard zeros. Conversely each disjoint partial matching gives a lower bound by triangle inequality. This supplies both budget directions, integer median and O(m log m) comparisons. Balanced point piles at the two extremes require floor(m/2) pairs when the span is positive. Zero requires a common point. An arbitrary point matching need not respect the original groups. The structured pairing above closes this small gap.

[Kolmogorov, Pock and Rolinek, §4, Algorithm 2 lines 2–3](https://arxiv.org/pdf/1502.07770#page=9) already compute the outgoing derivative by clipping. Take one symmetric edge of weight r and the sum of interval losses as unary term. Extend losses to the line since projection back into the domain cannot increase the objective. Arbitrary convex messages need not have integer slopes or the interval normalization.

Let k=ceil r. On integer slopes clipping at r determines clipping at k, including r=0. The minimum fixes the integration constant since envelopes preserve minima. The same proof works on integer nodes because the piecewise-linear minimizations at those nodes attain at integer breakpoints. Equal E_r thus imply equal E_k. At s=Lip1+Lip2, C1 reduces the comparison to E_s, and E_s=E_min(m,s) by the slope bound. For t=min(m,s)>k, E_t lies between E_k and E_k+(t−k)N. For t≤k the summaries agree at t. Attain the positive width using slopes k and m from k or m left endpoint singletons padded by whole intervals, tested by descending tariffs of total slope s. Integer sensitivities give integer tests on the grid. Midpoint of compatible price extremes halves the diameter. Direct substitution still loses N(t−r)₊ in the worst case by the slope m example and E_r≤f with f m-Lipschitz. This is a short corollary of clipping plus scalar recovery, though clipping alone does not assert the extremal native pair.

## C4

[Felzenszwalb and Huttenlocher, Algorithm 2 and Theorem 3.1](https://cs.brown.edu/people/pfelzens/papers/dt-final.pdf#page=9) give the exact linear-time grid transform after scaling by positive sensitivity. Reverse by setting sensitivity one. Zero uses a minimum scan. Arbitrary real input tables exceed integer dial records.

For each admissible action take setup plus maximum listed bill. A native decision gives two records with equal dial. Conversely install the selected two actions there before demand. Joint worst cost equals the sum exactly when both maxima can occur together. Product support suffices. This is static support pasting, unlike [Epstein and Schneider, §3.1](https://pages.stern.nyu.edu/~dbackus/Exotic/1Ambiguity/EpsteinSchneider%20priors%20JET%2003.pdf#page=7) on conditional probability pasting. No probabilities follow from this dial. Supports {(1,0),(0,1)} and the full binary square have identical projections but worst sums one and two. A hidden action veto can eliminate the only pair. For unrestricted payoffs a missing supported combination is detected by two indicator rewards.

Row minima plus C0 and C1 give exact composition. Scan explicit bills, retain maximizing bills and minimizing actions, then scan rows for a witness or certify every row missing or over budget. Linear work in records plus grid length suffices in arithmetic operations. Encode each interval by singleton bill d(i,I) per setting with zero setup and aggregate independently. Arbitrary dial profiles need not be convex, e.g. (0,2,0). With the other operator free, (0,1) and (0,2) agree at resolution one. Two tariffs (1,0) each separate them at prices one and two.

## Public search log

Actual generic web searches, grouped here as individual strings. PDF opens and within-paper lookups followed the results. No exhaustive database or citation-chain coverage is asserted.

- `Pasch Hausdorff envelope greatest Lipschitz minorant metric space Theorem Gutev`
- `metric space min-plus duality Lipschitz functions isometry tight span conjugacy price transforms Moreau conjugacy range`
- `total variation tree messages slope clipping derivative convex piecewise linear Kolmogorov Pock Rolinek`
- `sum of distances intervals line median endpoints matching gaps maximum distance pairing intervals Fermat Weber`
- `contextual equivalence full abstraction order separation metric program distance tests nonexpansive contextual distance theorem`
- `valuation algebra combination marginalization optimization min sum theorem Shenoy Shafer local computation`
- `rectangular robust optimization separable uncertainty constraints worst case additive decomposition`
- `median sets subtrees tree facility location sum distances subtrees path customers median network obnoxious subtrees`
- `median graphs pairing complementary maximum matching distance sum minimum median pairing property intersecting balls`
- `site:arxiv.org contextual distance full abstraction nonexpansive metric operational higher-order linear`
- `site:arxiv.org "exact Lipschitz regularization of convex optimization problems" envelope`
- `site:arxiv.org optimal recovery Chebyshev center radius information worst case error observation`
- `"median" "pairing" graphs ABC median graph perfect pairing property Bandelt Chepoi distance sums arxiv`
- `"subtree-shaped customers" 1-median customer subtrees pdf location`
- `"context distance" metric full abstraction probabilistic lambda calculus Dal Lago arxiv`
- `"sum of distances" "intervals" median sum distances intervals line AtCoder maximum distance`
- `quantized slope clipping inverse Lipschitz regularization integer slopes convex functions disjoint envelopes`
- `Felzenszwalb Huttenlocher distance transforms of sampled functions 1D L1 theorem`
- `rectangularity uncertainty robust dynamic programming Epstein Schneider pasting rectangular priors pdf`
