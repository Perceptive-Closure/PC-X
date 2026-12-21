# H | Independent proof, v1

Inputs read at 2026-12-21T10:44:25.2067042Z, SHA-256

- locks/held.md CF33C4D264F308B58F6C9E70B686708EDBADC70323D0555372344E671F1AA5A9
- held/selector/secret.md DB38EB21D59980AD3AA230136C4135102A0D17D2F5090DAA8E9007F601D1367E

No prior derivations consulted. Complete strict lists throughout, with n on each side.

## H1a | Stable-pair extraction, both directions

For profile i use variables x_ab >= 0, sum one at every vertex. For all a,b impose

    x_ab + sum_{c preferred to b by a in i} x_ac
         + sum_{d preferred to a by b in i} x_db >= 1.       (i,a,b)

At a bijection the inequality holds exactly when the pair is matched or at least one party prefers its partner. H4 below applies with one profile and no further constraints. Maximize x_ab separately over this polytope by polynomial-time rational LP. The maximum is one iff a stable bijection contains ab, since the decomposition in H4 has integral terms. Empty polytope gives no stable pairs. Thus obtain all E_i and their intersection E without an oracle. Equivalently Gusfield's quadratic single-profile extraction, cited in the challenge, suffices.

## H1b | Parameter, both directions and complexity

Make a graph on E. Join two incident pairs when some profile reverses the relative order of their partners at the common endpoint compared with the first profile. Every valid deletion hits each edge. Conversely a vertex cover leaves all two-element comparisons at every endpoint agreeing, which for total orders gives identical induced lists. Isolated vertices cause no constraint. Compute the minimum cover by trying budgets j=0,1,... and fixing a deterministic uncovered edge, branching on deleting either endpoint with budget decreased by one. An edgeless residual succeeds, a nonempty graph at zero budget fails. Any cover follows a successful branch if it fits, and a successful branch gives a cover. First success yields k and a witnessing D. The sum through j=k of tree sizes is O(2^k), each node polynomial. All input parsing, graph formation and stable-pair LPs are polynomial.

## H2a | Branch soundness and completeness

For each S subset D take all original inequalities for every profile together, x outside E zero, x on S one and x on D minus S zero. Any jointly stable matching uses only E, belongs to the branch S given by its intersection with D, and satisfies these constraints. Every integral feasible point in any branch is a jointly stable matching by the inequality test. Repeated endpoints among chosen pairs make the branch empty. In a feasible branch, an endpoint of a chosen pair has just one possible positive assignment. Other endpoints have possible positive assignments among E minus D. Thus all profiles agree on the local order of positive assignments. The comparison with a possible blocker need not agree across profiles. No blocking inequality has been removed.

## H4a | Support equality

Fix any feasible fractional x, and for the moment fix profile i. Multiply each left side by x_ab and sum. Self-terms give sum x_ab^2. The row comparisons count each unordered pair of entries in one row once as a product, totalling (n - sum x_ab^2)/2. Columns give the same. The total n equals the weighted right sides. Slacks are nonnegative, so equality holds on every positive edge in every profile.

## H4b | Common decomposition and integrality

At a left vertex partition the unit interval into intervals of lengths x_ab on the positive entries from best to worst. At a right vertex do the same from worst to best. These partitions are independent of i under the local support-order hypothesis. At a positive edge let A be the mass strictly better on the left and B that strictly better on the right. The left interval starts at A, the right at 1-B-x_ab. Equality from H4a makes the intervals identical. Every parameter u strictly between consecutive distinct breakpoints selects a bijection, since both endpoints select each other.

If ab blocks in profile i, the left partner is strictly worse so u>A+x_ab, whereas the right partner is strictly worse so u<1-B. This violates that particular (i,a,b), even if ab has mass zero or is forbidden. Hence each bijection is stable in every profile and respects fixed zeros and ones. Weight each by the corresponding subinterval length to recover x coordinatewise. This proves integrality of the whole branch polytope, and applies pointwise even if agreement is known only on the support of the point being decomposed. No cross-profile comparison entered a blocking test.

## H2b | Optimization, recovery, infeasibility and bit cost

Use the standard polynomial bit-complexity theorem for rational LP. A rational system with rational linear objective can be tested for feasibility and, on a nonempty bounded feasible set, an exact rational optimum produced in time polynomial in its binary description length. All polytopes here lie in the unit cube and have polynomial descriptions. Minimize the given signed cost in each feasible branch. Decompose an optimal solution as in H4b, using rational midpoints between breakpoints. Every positive-length term attains the same optimum since all terms are feasible and their average is optimal. This recovers a matching with polynomially many rational operations on polynomial bit lengths. Return the best branch matching with deterministic tie resolution, or infeasible if none. There are 2^k branches. Together with H1b this is 2^k times a polynomial in total input bits, even with variable m. The argument covers k=0, n=1 and arbitrary signed costs.

## H3a | Many changes with zero parameter

Use h>=2 blocks of two on each side, n=2h. Everyone ranks their own block first. Within a block the left orders are A>B and B>A, the right orders are 2>1 and 1>2 for A and B respectively. Both internal bijections are stable, one giving every left vertex its top partner and one every right vertex. A noninternal perfect matching leaves some block with a displaced left and displaced right vertex who block. Thus the stable matchings are exactly all 2^h internal products. Reverse every outside tail in a second profile and repeat either profile for further layers. All 2n lists change between the first two profiles, while E is precisely the union of internal complete blocks and k=0. Costs can all be zero.

## H3b | Constant changed lists need not give bounded k

Let n=2h+1 with a left L, right W and h gadgets of left a_j,c_j and right b_j,d_j. The fixed initial lists, with unmentioned partners in fixed arbitrary tails, are

    a_j: b_j, W, d_j          b_j: c_j, L, a_j
    c_j: d_j, b_j             d_j: a_j, c_j.

L lists all b_j in order pi first, W all a_j in reverse pi first. For any chosen j, give L partner b_j, W partner a_j and c_j partner d_j. For h' earlier than j in pi use internal pairs a-d, c-b there. For h' later use a-b, c-d there. The earlier gadgets give both right agents first choices. Their a agents would like W but W prefers a_j. Later gadgets give both left agents first choices. Their b agents would like L but L prefers b_j. In gadget j, a_j would like b_j who prefers L, c_j has first choice and d_j cannot attract a_j. All remaining listed and tail comparisons are harmless. Hence this is stable. Take pi and its reverse as the two profiles. Every Lb_j lies in E yet they form an h-clique in the inversion graph, forcing k>=h-1 while only two whole lists changed.

## H5 | Scope and comparison

The direct ingredients are vertex cover, simultaneous rational LP and interval rounding. A general representation theorem is unnecessary. This gives the requested guarantee for the specific intersection-based k with preprocessing, weighted recovery and arbitrary m. The frozen comparisons do not by themselves yield this guarantee. The examples separate k and whole-list counts in both directions, without implying a priority claim or domination of other tractable regimes.
