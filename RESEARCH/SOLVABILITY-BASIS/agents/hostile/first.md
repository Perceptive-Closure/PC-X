# Hostile test v1

Scope is limited to the five specified public files. No sealed inputs used. All countermodels below are constructions.

## IA1, IA2 and C0

Write M for the equal-key pairs, I(t) for existence of an installed solution, S(t) for existence of a pair in M charged a+b within t. Fix X,U,V,p,q,a,b. Every expansion chooses a subset J of M and then any finite nonnegative value on each installed pair, with c undefined everywhere else. Truth possibilities follow. Columns list (A1,A2).

| Sorts and map images | TT | TF | FT | FF |
|---|---|---|---|---|
| U,V both empty | yes | no | no | no |
| U empty,V inhabited | yes | no | no | no |
| U inhabited,V empty | yes | no | no | no |
| Both inhabited, images disjoint (requires at least two keys) | yes | no | no | no |
| Exactly one equal-key pair | yes | yes | yes | no |
| At least two equal-key pairs | yes | yes | yes | yes |

X empty is outside B. Equivalently the possible assignments for each actual (u,v) are unequal keys with no installation or bill, equal keys omitted with no bill, equal keys installed with the sum, or equal keys installed at a strictly higher or lower bill (lower requires a positive sum). A1 fails precisely on the second case and A2 precisely on either incorrect bill. Absence of pairs forces the unique empty c. This covers infinite sorts too.

Use one key, U={u0,u1}, V={v}, both maps constant, a=(1,2), b=0 throughout the following table. A dash denotes absence. Entries are c(u0,v), c(u1,v).

| A1,A2 | bills | I implies S for all t | S implies I for all t |
|---|---|---|---|
| TT | 1,2 | yes | yes |
| TF | 0,2 | no at 0 | yes |
| TF | 2,2 | yes | no at 1 |
| TF | 1,3 | yes | yes |
| FT | –,2 | yes | no at 1 |
| FT | 1,– | yes | yes |
| FF | –,0 | no at 0 | yes |
| FF | –,3 | yes | no at 1 |
| FF | –,1 | yes | yes |

Thus IA1 fails even with A2, and IA2 fails even with A1, in the sense that neither follows from the other. Joint satisfiability is witnessed by TT. For a fixed model budget sets are upper sets on one chain, so they cannot both fail inclusion. A2 always proves I implies S using J contained in M. A1 with A2 proves S implies I by installing that same pair and charging the sum. The table disproves every further unconditional direction upon deletion. Neither axiom follows from full global budget agreement, even at a single key with attainment. Under additive billing every missing edge can be exposed if repricing is allowed by assigning zero to both endpoints and one elsewhere. Requiring agreement on every singleton pair restriction at all budgets is equivalent to both axioms. A missing equal-key pair fails at the sum and unequal finite prices separate at the smaller price.

Both axioms together give a unique definitional expansion. In the smaller language, defining installation and price by equality and addition simply builds in both assumptions. No statement of that reduct distinguishes the rows above. With J retained but c omitted, A2 fixes c uniquely. With both deleted, A2 alone permits every subset of M, A1 alone every assignment on M.

Let alpha,beta be fiber infima, empty infimum infinity. The summed optimum in the infimum sense is inf_x(alpha(x)+beta(x)) by the lower bound and independent epsilon approximants on each finite fiber. Under TT this is the installation infimum as well. For finite t above this infimum there is a witness, below it none. Equality needs a minimizing key and attainment of both fiber infima there, at the same key. Infinity gives no finite solution. Under A2 alone the installed infimum is at least the summed one. Exact threshold failures occur already with one key and a(u_n)=1/n, b=0 for n positive, and separately with keys n and one such pair per key, each fiber attained. In both cases the infimum is zero without a zero witness. Replacing 1/n by a positive constant gives an attained boundary. Even compact keys do not repair the second example if one assigns costs 1/n at 1/n and 1 at 0 with no lower semicontinuity.

## C1

Use P_f(h)=min(f+h) and F=E_L f. Compactness, lower semicontinuity and a finite point give attainment and F finite. F is L-Lipschitz by the triangle inequality. F≤f gives P_F≤P_f. For each x, a contributor y to F(x) satisfies f(y)+h(y)≤F(x)+h(x), proving the reverse. Equal envelopes therefore suffice. Conversely the permitted cone h(x)=L d(x,z) reads out F(z). Minimizing is nonexpansive in uniform distance on finite envelopes and a cone at a maximizing z attains the bound. Empty components have all prices infinite, distinguishable from nonempty ones, and ordinary infinity minus infinity is undefined.

A shared setting is optimal for f exactly when it minimizes F+h and contacts f=F. The contact sets coincide iff all original optimal setting sets agree across the contexts. Necessity follows by testing the cone based at each contact. A one-way transfer of every setting needs the corresponding contact inclusion. A relaxed optimizer lifts via any envelope contributor and a realizing plan, with no general effective extraction or certificate conversion guaranteed. On [0,1] at L=1, f=2x and f'=x have envelope x. For h=1−x only 0 minimizes the first and every point minimizes the second. For even stronger failure at L=0, x and 1−x share minimum zero with disjoint minimizers. Identical costs with different private certificate labels also defeat verbatim plan reuse.

## C2

Let H=g+h, s=M+L, D=diam X. The exact largest underestimate for **fixed** H over all components equals

    delta(H,r) = max_{x,y} [H(x)−H(y)−r d(x,y)].

Indeed E_r f≤f and evaluating f+H at a contributor x to E_r f(y) proves the upper bound. Take f finite only at a maximizing x with value zero, or a steep enough finite cone there. The summary itself is a legal second component and unchanged by E_r, so the same number is the maximum spread for equal summaries. Adding half this bound to the summary price is minimax over summaries for known H, since any one estimate must cover the two indistinguishable endpoints. For a fixed summary the midpoint of its actual attainable price range is the appropriate conditional rule. Constant H refutes a positive uniform lower bound for every particular tariff.

Maximizing over admissible H gives (s−r)_+ D by the slope bound and opposite diameter endpoints with g,h cones of slopes M,L based at y. This proves literal substitution and indistinguishable-component bounds as well as the half-error rule. For r≥s use h=L d(.,z) at each z to obtain the E_L identity. Conversely that identity implies price agreement by C1, and for r<s with D>0 the same cone construction violates it at y. On a singleton every r works, and a constant f makes every r work individually. Thus necessity concerns uniform validity on a nontrivial space. These tests work on a closed interval.

## C3 and C3q

Each occurrence contributes (|x−a|+|x−b|−(b−a))/2. The slope on an endpoint-free open segment is the count of endpoints to its left minus m. It is strictly negative before the m-th endpoint and strictly positive after the (m+1)-st, with zero slope between. This also handles a collapsed median interval. Sort occurrences of endpoints with lower endpoints first at ties, split into halves. Equal numbers of intervals lie wholly in the low and wholly in the high half by counting endpoints. Pair them bijectively. Every remaining interval straddles the median segment. On that segment the paired costs sum exactly to each gap and remaining costs vanish. Delete zero gaps. Conversely any disjoint pairing gives a lower bound at every point by the triangle inequality. Therefore one violating pairing certifies failure and conversely infeasibility produces one. Arbitrary pairings need not attain equality, and reusing intervals is unsound, e.g. point occurrences 0,1,1 would claim 2 instead of 1. With p=floor(m/2) points at the lower boundary and m−p at the upper, p positive pairs are necessary. Zero total is equivalent to simultaneous separate minima and to a nonempty intersection by nonnegativity and attainment.

A median endpoint gives an integer witness. Check a pairing by distinct indices and exact summed positive gaps against the rational via cross multiplication. With w maximum signed endpoint bit length, sums require O(w+log(m+1)) bits, then include budget numerator and denominator lengths for the comparison. Sorting costs O(m log(m+1)) comparisons of endpoints with occurrence indices. The point needs O(w) bits and the pairing O(m log(m+1)) bits, verifiable with a linear scan and marks. Endpoint order alone does not decide the size of a positive gap.

For convex piecewise linear f, the slopes of E_r f are those of f clipped to [−r,r]. To see this, as y runs left to right toward x the slope of f(y)+r|y−x| is f'−r, and beyond x it is f'+r. Thus on portions with f'<−r the minimizing contributor is to the right at the transition or right boundary, giving slope −r in x. The left case similarly gives +r, and elsewhere x itself works. Continuity fills breakpoints. All envelopes have the same minimum as f. For r>0, integer slopes with the same clipping at r have the same clipping at k=ceil(r). Hence equal E_r implies equal E_k by integrating and fixing the minimum. For r=0 this last claim is tautological. No recovery of minimizers from E_0 is needed.

Each native f is m-Lipschitz. For equal E_r the spread is at most N(s−k)_+ by C2 and at most N(m−k)_+ by f−E_k f≤N(m−k)_+. For k<m take f=m(x−L) and f'=k(x−L) using left singleton occurrences padded by full intervals. Their E_r agree. Splitting H=s(U−x) as prescribed gives prices N min(m,s) and N min(k,s), attaining the claimed spread. When k≥m the components agree exactly. Taking the midpoint over consistent native lists is possible by finite enumeration for supplied exact summaries with equality tests, or abstractly as a set function. Half the spread is sharp uniformly. The ambiguity vanishes iff ceil(r)≥min(m,s). In contrast direct substitution has sharp loss N[min(m,s)−r]_+ by the same estimates and first example. For m=s=1,r=1/2 this gives positive substitution loss despite zero ambiguity. On the integer grid with integer sensitivities, linear interpolation of the native profile gives the same envelope values at the grid since the linear pieces break at integers. With integer r the clipped slopes break only at integer keys. The same bounds and construction work with integer tariffs. Arbitrary real tariff limits on integer-valued grid tariffs require flooring each allowed increment.

## C4

Generate an action plan with its key and setup, retaining it iff it passes service for every listed outcome. Its charge is setup plus maximum listed bill. A native robust choice gives a matched pair with that summed worst cost because the maximizing outcomes can occur together. Conversely install both named actions at their common dial, with all outcomes bounded by that sum and all service checks inherited. These maps require that equal-key actions are jointly legal and choices are fixed collectively before demand. In particular one cannot minimize separately over actions after learning demand. With actions costing (0,2) and (2,0) against two states, such recourse would report 0 instead of 2.

Minimize local charges by key, infinity for no survivors, then add by key and minimize, retaining both action indices. Infeasibility is checked by scanning service failures, showing a maximizing or sufficiently expensive outcome per remaining action for lower bounds, and checking the keywise summed lower bounds exceed budget or a side is empty. A positive pair still needs all listed bills checked. With sorted or indexed keys a full scan costs linear operations in the records plus N+1 for dense tables. Sparse unsorted keys can be sorted in O(A log(A+1)) comparisons for A actions in addition to the scan. A positive witness uses two action indices and optionally the key, O(log(A+1)+log(N+1)) bits. A negative table can use one pointer per action plus grouped keys, or the verifier can recompute everything. Integer setup and bill sums add only constant bits to maximal input field lengths. For dense tariffs use two passes propagating each neighboring minimum plus the slope in either direction to compute envelopes with contributor indices. Explicit dense output may be exponential in binary key length. Arbitrary real tariffs need a declared arithmetic model.

C1 and C2 apply on this finite metric. At N=1 and L=1 take one action per key with deterministic charges (0,2) versus (0,1). Both summaries are (0,1), but an extra g=(1,0) followed by h=(1,0) gives 2 versus 1, sharp at M=1. For direct distinction at L=1 alone, (0,2) versus (0,0) are separated by h=(1,0), yielding 1 versus 0. For integer dial charges and real tariffs the sharp equal-summary price spread for fixed H is max over i,j of H(i)−H(j)−ceil(r|i−j|). At a cheaper component's optimizing j take a contributor i from the other component at j. The difference in raw charges is integral and at least ceil(r|i−j|). Attain by a zero charge solely at i versus adding a charge ceil(r|i−j|) at j, which leaves the envelope unchanged. Large integer alternatives fill other keys if needed. Maximizing over real tariffs gives max over d=0..N of sd−ceil(rd), so uniform recovery is exact iff this maximum is zero. This qualification does not apply to unrestricted C2.

Shared persistent demand with two joint bills (0,1),(1,0) gives worst 1 despite summed maxima 2. The coupling (0,0),(1,1) has the same marginals and worst 2. Rectangular support suffices, and exact addition for a fixed pair requires only one jointly maximizing outcome, e.g. the latter diagonal. Even under arbitrary coupling the sum is an upper bound if local outcome lists cover every actual bill. Hidden incompatible action tags can exclude the sole zero-cost pair, leaving no service despite both local zeroes. If both directions of the native maps are required, a hidden condition needs its own compatibility test.

Translate each interval occurrence to deterministic unit-distance charges at each shifted dial key, setup zero, by summing per assigned operator and padding an empty side with zeros. Integer medians preserve the optimum and every rational budget decision, and an integer witness maps back. This explicit expansion may cost O(m(N+1)) operations. Fractional settings need not map back pointwise, and contexts with fractional interior optima need separate treatment. Reverse translation fails for missing keys and nonconvex data such as (0,1,0). Even constant (1,1,1) fails for N=2. Exactly, for finite integer profile F on 0..N and specified m, write d_i=F(i+1)−F(i). Endpoint multiplicities must be m+d_0 at 0, d_i−d_{i−1} at internal i, and m−d_{N−1} at N. These must be nonnegative and the resulting 2m endpoints must admit pairing with sum of smaller endpoints equal F(0). Necessity follows from forward slopes and the cost at zero. Conversely such a pairing gives identical initial value and every forward difference. For the constant example only boundary endpoints occur, so the initial sum must be even.
