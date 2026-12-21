# How much information about a shared choice survives composition?

Two suppliers quote their cheapest service. One needs the dial set to zero and the other needs it set to one. Their separate quotes cannot price a joint installation. Even preserving every quote a customer can obtain under a fixed bound on tariff variation can fail when a second customer arrives. What resolution is enough?

## 1. From operations to an interface (C0)

Let U,V be local plans with public settings p(u), q(v) in X and nonnegative bills a(u), b(v). On an installed pair the settings must agree. Suppose every agreeing pair can be installed (A1), and its bill is exactly the sum (A2). For setting x define f(x) as the infimum of a over plans at x, and similarly g. Missing fibers have price +∞.

The infimum joint bill is inf_x (f(x)+g(x)). Indeed restriction of any installation gives a lower bound. At a setting with finite sum choose each plan within ε/2 of its infimum and paste them. Then approximate the outer infimum. These are finite choices. If all fibers are absent on at least one side at every x, no pair exists. At a finite budget strictly above the infimum there is an installation, below it there is none. At equality one needs a minimizing setting and actual minimizers in both fibers. Equality in the sum forces all three attainments, which conversely suffice. An open fiber with charges 1/n, n≥1, against a zero bill defeats a closed test at zero. Budget levels restricted to a grid require intersecting the true feasible set with that grid. With several resources use the union over x of upward closures of pairwise sums of attainable vectors, not sums of separate coordinate minima. E.g. one choice of (1,0) or (0,1) does not provide (0,0).

This is a derivation from installation and billing rules. It does not assume that computing a fiber is easy. Below we derive fibers in two classes from ordinary data.

## 2. Price observations (C1)

Fix a nonempty compact metric space (X,d), diameter D. The local infima are attained wherever finite, and f is lower semicontinuous, nonnegative and finite somewhere. A context is a nonnegative finite tariff h with |h(x)−h(y)|≤L d(x,y). It adds its bill and uses exactly the same setting. Write K(f,h)=min_x(f(x)+h(x)). These minima exist by compactness and lower semicontinuity. An everywhere-impossible component gives only infinite prices and can be handled by one extra flag. No finite discrepancy formula uses ∞−∞.
 
For r≥0 retain only the function
$$ E_r f(z)=\min_x\{ f(x)+r d(x,z)\}. $$
On the dial this is computed directly from posted actions and adverse bills. On the line the clipped slopes below suffice. Thus the invariant requires no list of verdicts across all tariffs.

**Theorem.** The largest price difference between f and f' in an L-context equals
$$ \max_z |E_L f(z)-E_L f'(z)|. $$
In particular equality of the two functions is necessary and sufficient for contextual price equality.

**Proof.** The triangle inequality gives the L-Lipschitz bound for both envelopes, and choosing x=z gives E_L f≤f. For every x,z, f(x)+L d(x,z)+h(z)≥f(x)+h(x). Minimize over both arguments. Diagonal choices give the reverse inequality. Thus K(f,h)=K(E_L f,h). Replacing the envelope by another within uniform distance δ can change a minimum by at most δ in either direction. Conversely take a point z attaining the maximum and charge h(x)=L d(x,z). Its two prices are the very two envelope values. This separating context uses one point and one slope. On an arbitrary compactum this is a mathematical parameter, potentially with no computable name. On an explicit N+1 dial it uses one index and the declared rate, or N+1 entries when written out. □

An optimal z under the compressed price need not be feasible for the original supplier. Store a minimizing x for the envelope at that z and a local plan there. The displayed inequality then certifies that x achieves the true joint minimum; move the external tariff to x as well. An oracle giving prices alone need not supply that plan. At L=0 two suppliers restricted respectively to distinct singleton settings both charging zero give identical observations and no common witness. Retaining the fiber plans permits fresh decoding. A commitment already made to z need not survive the decoding.

## 3. Exact loss under composition (C2)

Let a second additive nonnegative M-Lipschitz tariff g enter before observation by h. Write s=L+M. Then
$$ E_L(f+g)=E_L(E_r f+g)\qquad(r\ge s). $$
For any r the worst loss from this substitution is exactly D(s−r)₊ over all components and both tariffs. This is also the largest discrepancy between two possible true prices given the *same* summary E_r f. With real-valued guesses the optimal worst absolute error of any estimator using only E_r f,g,h is half that quantity.

**Proof.** For x,z in X the compressed objective f(x)+r d(x,z)+g(z)+h(z) is at least f(x)+g(x)+h(x)−D(s−r)₊. The diagonal gives the opposite bound with zero slack. Taking h to be a distance cone proves the displayed rule. True prices consistent with the same summary therefore lie in one interval of length at most D(s−r)₊, starting at the compressed optimum. Use its midpoint. For r<s choose endpoints a,b realizing the diameter. Let f be zero only at a and infinite elsewhere. Compare it with f'(x)=r d(a,x). Both summaries equal f', by the triangle inequality. Charge g(x)=M d(b,x), h(x)=L d(b,x). Prices are sD and rD by substitution and triangle inequality. No common guess can be closer than half their separation to both. The edge cases D=0 or s≤r are immediate. □

The result iterates by adding sensitivities. Keeping only E_L too early is unsafe even when a second tariff is itself observable in isolation. On {0,1} at r=L=M=1 compare (0,∞) with (0,1). The single-customer observations are identical. Two copies of (1,0) give prices 2 and 1. Arbitrary hard setting restrictions require the uncompressed fiber prices because a singleton restriction reads any selected value. Marginal feasibility and optimal bills of an unconnected pair cannot recover these prices.

## 4. Tolerance bands (C3, C3q)

A technician must choose one real setting in [a,b] for m closed integer-ended intervals, paying each distance to its band. The inverse maps, exact disjoint-pair certificate and proof are in the [pre-opening proof](results/C3-first.md). In short, choose the middle interval between the mth and (m+1)st endpoints. Intervals wholly in the lower half of the sorted endpoints can be matched one-to-one with those wholly in the upper half, breaking ties by putting left ends first. Each pair contributes its gap as a lower bound. At any middle setting those bounds are tight and all singly split intervals cost zero. A sorted witness uses O(m log(m+1)) comparisons. A rejection needs at most floor(m/2) disjoint index pairs.

There is an extra sharp consequence of this input language. For F the sum of m distances and N=b−a, the largest discrepancy under two tariffs with identical input summaries E_r F is
$$N\big[\min(m,s)-\lceil r\rceil\big]_+.$$
Here the two **components** share a summary and the same two tariffs are applied to each. Indeed the slopes of F are monotone integers in [−m,m]. For each supporting slope in [−r,r] the supporting-line bound gives E_r F=F. On a steeper increasing flank the cheapest source is its inner boundary, so E_r F continues at slope r. Reverse this on the decreasing flank. Thus E_r clips slopes, preserving the minimum. For noninteger r rounding the saturated slopes outwards to ±ceil r recovers E_{ceil r} F. This reasoning includes endpoint minima. At integer r leave the slopes alone. The representation is by breakpoints, slopes and one minimum value. For rational r this is finite. The zero case retains the constant minimum.

Set k=ceil r. If k≥m, F is recovered. Otherwise C2 gives the bound for s≤m. For s>m use F−E_k F≤(m−k)N since F is m-Lipschitz. Prices sharing the record again lie in the one-sided interval starting at the rounded-summary optimum. For sharpness take k point bands at a and m−k full bands versus m point bands at a. Their r-summaries coincide. Split s(b−x) proportionally into the two tariffs. The prices differ by exactly the asserted amount when s>k. Together with zero discrepancy when s≤k this proves the formula and half-error rule. Real-function input access is not free. This is an information bound, without an algorithmic claim about arbitrary tariffs.

Example with m=3, [0,4], r=1.2, s=3. Two point bands at zero plus one full band and three point bands at zero both have summary 1.2x. With total tariff 3(4−x) the optima are 8 and 12. Direct summary substitution gives 4.8. Rounding to slope 2 before pricing raises the lower bound to 8. A guess of 10 has the smallest worst absolute error 2 on that record.

## 5. An independent native source (C4)

One dial setting i∈{0,…,N} is selected jointly before uncertainty. At each setting each operator chooses one listed lawful action. Every action has a finite nonempty list of nonnegative integer possible bills. A blocked action is absent. Charge local setup once per operator. Every pair of local outcomes can occur. A local plan is (i,action), billed its own setup plus the largest possible local bill. A pair with matching setting installs by simultaneous execution. Two individually maximizing outcomes can occur together, proving A2 for the actual worst joint payment. Projecting the native plan and installing a matching pair are inverse, with exactly the same cap and no hidden observations. Therefore f(i) is setup plus the lowest of the listed action maxima. Use ∞ for an empty menu. This reads O(S+N+1) words for S total listed bills and actions. A minimizing action index at each setting enables decoding. To reject a cap exhibit a maximizing bill per action, then verify at each setting absence or that even the two least such lower bounds exceed the cap. Storage and checking are linear in the explicit input. To compute summaries on a listed grid it suffices to compare each source to each setting, O((N+1)²) arithmetic operations after local pricing. Rational bit costs include addition and comparison on the actual numerator and denominator lengths. No claim of optimal preprocessing.

On a common hidden coin, the bills (0,1) and (1,0) have joint maximum 1; replacing the second by (0,1) gives 2 with the same local data. A2 fails in the first. Joint restrictions on the action pair can likewise break A1. A shared setup fee paid only once is another A2 failure unless split off before joining.

Encode m bands by m operators each with one action per dial position, paying its distance to that band. For the plain alignment problem and tariffs affine on each unit segment there is always an integral minimizing setting, since the sum is affine on each segment. An arbitrary feasible real witness rounds to the cheaper adjacent endpoint without exceeding its budget. A grid witness is already real. This preserves budget feasibility, minima and lower certificates, at O(m(N+1)) entries, potentially exponential in endpoint bit length. The reverse map covers these distance tables by reading their zero blocks and checking all entries; the general dial can have a nonconvex profile such as (0,1,0). Nonlinear tariffs can favor a nonintegral point even for one full band. The integer version of C3q restricts sensitivities to integers: use C2 on the grid and the same two extremal lists. Real estimator output is still allowed.

## Boundaries
A1 and A2 are falsifiable properties of the native system. With hidden couplings, powers to deny actions or a tariff that changes feasibility, repeating the argument can give the wrong verdict. Neither the two laws nor compactness create a computable uniform selector. The results above characterize specified interfaces. They do not decide arbitrary mathematics or establish priority for the component lemmas.
