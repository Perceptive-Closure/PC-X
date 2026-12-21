# External review after opening the proofs

[Blind analysis](first.md) preceded inspection of [matrix](../../basis/matrix.md), [main text](../../MAIN-THEOREM.md), [bands](../../results/C3-first.md), [extensions](../../results/extensions.md), [B](../../results/B.md), [dial](../../basis/native-v1.md) and the [prior-work report](../priority/prior.md). This review compares the supplied sources. It makes no independent search or claim to priority.

## Further consequence for a fixed tariff on bands

Let D=[A,B] have integer endpoints, m≥1 and F be a sum of distances to m integer-ended subintervals. For **any fixed continuous total tariff T** and r≥0 set k=min(m,ceil r). Write P(F,T)=min(F+T). The largest absolute difference of true prices over pairs with equal E_r summaries is exactly

$$
\max_{a\in D\cap\mathbb Z}\left(E_m T(a)-E_k T(a)\right).
$$

Only the test points a must be integral. Tariff minimizers may lie anywhere in D. The formula applies to all grid tariffs as well if both envelopes and prices use the grid.

**Upper bound.** Let F have the higher price and G the lower. Slope clipping and outward rounding from C3q give E_k F=E_k G≤G. Choose z minimizing E_k F+T and choose a attaining E_k F(z). If a=z the higher price is at most the compressed price and the spread vanishes. Otherwise choose an integer minimizer a, since F(x)+k|x−z| is affine between integer breakpoints and z, and z can be excluded when the spread is positive. Then

$$
P(F,T)\le F(a)+E_m T(a),\qquad
P(G,T)\ge F(a)+k|a-z|+T(z)\ge F(a)+E_k T(a).
$$

The first inequality uses the m-Lipschitz bound on F. On the grid the real r-envelope of a band sum at an integer is realized at an integer by the same breakpoint argument. Its clipped slopes are constant within each open unit cell. Thus grid equality also suffices for rounding.

**Sharpness.** At a maximizing integer a take m point bands at a versus k point bands there padded with m−k copies of D. Their r-envelopes coincide and their actual prices are exactly the two displayed tariff envelopes. The result includes k=0 and k=m. The same proof for direct substitution replaces k by min(m,r), using P(E_r F,T) as the lower price and m point bands as the witness. On a fixed tariff the optimal uniform absolute error with real estimates is half the spread, using the compressed E_k price plus half the displayed width. These extrema range across records. They need not hold within every particular record.

A nonlinear example shows why the integer restriction matters. With D=[0,1], m=2, k=1 and T(x)=2 min(x,1−x), the integer tests give zero, whereas at 1/2 the continuous E_2 and E_1 values are 1 and 1/2. A maximum over all real a would overstate the ambiguity.

**Cost.** If T is supplied by p consecutive affine pieces with rational data, the width can be found in O(p) arithmetic operations with rational comparisons and floors. For each rate t in {m,k}, keep prefix minima of T(y)−ty and suffix minima of T(y)+ty at knots. On a segment [u,v] the envelope is the minimum of T(x), the prefix value through u plus tx, and the suffix value from v minus tx. Within the segment the minimizing source need only be u, x or v. Split at the constantly many line intersections for both rates, skipping parallel lines. Test first and last integers of each resulting closed piece if any. The difference is affine on each piece. This avoids a scan of the entire coordinate span. Rational bit costs depend on actual input lengths. For a grid table two prefix/suffix scans per rate suffice. Continuity alone gives no finite evaluation procedure. For sensitivity sum s the descending tariff s(B−x) at anchor A gives back exactly the uniform C3q width.

As a finite check, I enumerated all triples of bands with endpoints in {0,1,2,3}, obtaining 170 distinct cost profiles on the four-point grid. With all 256 tariffs valued in {0,1,2,3} and r from 0 through 3.5 by halves, both the direct and common-summary formulas matched enumeration in all 2,048 tests. This checks the grid cases only.

## Independence audit

The four diagonal cases are valid. The empty off-diagonal bill graph matters. A2 is tested on a nonempty relation even for P. At cap zero P and Q each reject a match that the separated bound accepts. A one-row discount with a=b=1 and c=0 supplies the missing opposite failure under deletion of A2. Under deletion of A1 the installed-to-local implication survives by B and A2 alone. Fully native interpretations of P and Q are a hidden veto of row 0 and a compulsory unit installation surcharge respectively.

A reviewer can defeat any unqualified claim of necessity by preserving a free installed pair and changing only a dominated pair at its setting. The matrix already limits its conclusion appropriately. For a stronger local equivalence, quantify over each individual pair and every nonnegative cap. A matching pair at cap a+b must install with c≤a+b. At cap c it must satisfy a+b≤c. This recovers exactly A1 and A2. Holding the graph of c fixed while varying its domain would invalidate an independence argument. The matrix correctly holds only the local reduct fixed, or uses an explicitly totalized extension. Eliminating J and c under both axioms gives a definitional expansion, without validating the two physical claims in arbitrary applications.

## Reverse translation and costs

* A finite additive separator table yields plans from its finite entries. Recovering a table from plans requires private row identifiers if witnesses matter. A minimum for each public setting discards alternatives and provenance. Materializing the matching relation can be quadratic, while reducing per row can be linear for indexed data. A missing veto or correlated maximum cannot be reconstructed from those minima.
* For bands the median and disjoint-pair proofs survive ties and duplicate occurrences. The pairing-size sharpness example requires B>A and a nonzero number of pairs. A positive lower certificate needs distinct indices and checked gaps, using O(m log(m+1)) bits for the indices and O(w+log(m+1)) bits for accumulated w-bit integer distances. Sorting time is an upper bound. Reading the input and verifying a supplied pairing are linear in records. A small precision point in C3-first is that arbitrary y_i inside a band can overpay relative to the native distance at x. Specify nearest projections for equality of bills. Otherwise forgetting y_i only decreases the cost and gives a budget-preserving reverse map.
* A band gives one zero-setup distance entry per dial position. Recover one band from a row by checking its contiguous zero block and all distances. Aggregated profiles need not identify original rows. For example [0,2],[1,3] and [0,3],[1,2] have identical endpoint multisets and identical sums. Expanding explicitly costs m(N+1) entries for N=B−A. Projection back from any grid solution is immediate. Rounding a feasible real x to a cheaper adjacent endpoint needs an affine objective there, or another proof of endpoint dominance. For a full band on [0,1], T(x)=|x−1/2| makes grid rounding fail at cap zero.
* The product support hypothesis suffices in C4. For fixed additive payoffs on finite support it suffices that some joint outcome realizes both individual maxima. Necessity follows because any positive shortfall on either side makes that sum strictly smaller. For arbitrary payoffs a missing pair can be detected with one unit indicator on each missing coordinate. A table of integer costs can itself be encoded by one action with one possible bill per finite row. This reverse translation omits any original uncertainty and action structure. The quadratic transform estimate is valid but loose. Two running minima compute each rate in linear time.
* The extensions pass. AE2 uses a total computable bound on promised descriptions including feasible-at-zero ones. The designated family excludes extra challenge literals. C2f rounds the distance charge, while C3q rounds the slope, a stronger restriction. Contact sets suffice exactly for transferring all optimal settings under equal summaries. Bstop uses deterministic reusable tests on a fixed world, resolving the conditional issue in the blind pass. Its bound is tight on three worlds A,B,C of bits 0,1,1 with two reusable unit tests asking whether the world is B or C. A single test leaves a conflicting pair.

## Significance and strongest objection

The [priority report](../priority/prior.md) supplies reductions to additive elimination, Pasch–Hausdorff envelopes, interval medians, tree-message slope clipping, scalar minimax recovery and linear grid distance transforms. Only the cited report was assessed here. It would be difficult to defend the unqualified novelty of any of these mechanisms. The essential objection is that the unrestricted tariff result follows by swapping two minima and testing a distance cone. The band result then requires rounding integer slopes and exhibiting two allowable inputs. The matrix tests the exact installation assumptions by elementary countermodels. Neither the number of application domains nor formal verification turns those reductions into a new general theory.

The strongest specific contribution to test for priority is the exact loss for a native restricted class, especially the fixed-tariff band formula above. It gives an actionable decision rule. Pricing from the summary is uniformly exact for the given tariff precisely when E_m T and E_k T coincide at all integer anchors. At a failing anchor two explicit lists of m bands certify the discrepancy. This can justify a cheaper record for a known customer and exposes exactly how direct substitution loses more. It gives no unconditional information about a supplier with hidden restrictions, or about recovering individual service certificates.