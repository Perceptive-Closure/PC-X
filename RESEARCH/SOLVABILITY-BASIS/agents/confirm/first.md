# Independent first test of C5 v2

I used only the three requested statement files. Write P(F) = min(F + T) on D. If A and B are integers, both assertions hold. If only the band endpoints are integers, the first needs a qualification. The second still holds on any closed nonempty bounded D containing an integer.

## Direct loss

Each band cost F is convex, piecewise affine with integer slopes in [−m,m], breakpoints at integer band endpoints, and Lipschitz constant at most m. For q = min(r,m), E_r F = E_q F. By minimizing on the compact square,

    P(E_q F) = min_{x,y} T(x) + q|x−y| + F(y).

If the loss is positive then no optimal pair has y = x. Fix an optimal x. The function of y is piecewise affine with breakpoints among x and the band endpoints. Some minimizer is a band endpoint or x, since both summands in y weakly decrease when moving towards the hull of these points from outside. Hence we can use an integer a among the band endpoints. Then P(E_q F) = F(a) + E_q T(a), while P(F) ≤ F(a) + E_m T(a) by Lipschitz continuity. This proves the upper bound even if the loss is zero, since E_m ≥ E_q. For each integer a use m copies of [a,a]. F = m|·−a| and E_r F = q|·−a| give the stated difference. No condition on the location of a minimizer of T is needed.

## Pair loss

For convex F the slopes of E_r F are the slopes of F clipped to [−r,r]. Indeed at x with any supporting slope in this range the diagonal is optimal. On the left tail of slopes below −r use the first point with supporting slope −r, and on the right tail use the last point supporting r. These yield the two affine tails by the supporting inequalities, with endpoints interpreted relative to D. At r = 0 the envelope is constant. Consequently equal E_r gives equal E_k with k = min(m, ceil r). Each clipped integer slope at r determines its value clipped at k, including r = 0. The additive constant is fixed by the common minimum, preserved by every envelope.

So both prices dominate the same P(E_k F), and their difference is at most the direct loss bound for k. If D has integer endpoints, take F as above and G consisting of k copies of [a,a] and m−k copies of D. For r ≤ m both envelopes at r are r|·−a|. For r ≥ m the two components coincide. Thus every maximizing a gives an attaining pair. This includes k = 0 and singleton D.

## Domain attack

If D = [0,1/2] is allowed, take m = 1, r = 0 and T(x) = 1/2−x. The sole band is [0,0], so the pair discrepancy is 0, yet the proposed expression is 1/2. The direct loss is indeed 1/2. Even D = [0,3/2], m = 1, r = 0, T(x) = 3/2−x fails, with pair discrepancy 1 and proposed value 3/2.

For arbitrary such D use I = [ceil A, floor B] and S = (E_m^D T)|_I. Then P(F) = min_I(F + S), because F is m-Lipschitz and outside I grows at slope magnitude m from the nearest endpoint of I. Equal E_r on D implies equal envelopes on I by projection. Conversely for r ≤ m, E_r outside I equals its nearest I-endpoint value plus r times the distance to I, by the same growth. For r > m equal envelopes mean equal components. Thus the pair answer is max over integer a in I of S(a) − E_k^I S(a), by applying the integer-domain result to I and the m-Lipschitz S. For I empty there are no components. This refinement concerns domain wording only.
