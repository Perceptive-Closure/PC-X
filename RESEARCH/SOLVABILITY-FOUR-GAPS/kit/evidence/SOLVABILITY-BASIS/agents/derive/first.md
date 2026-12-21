# Derivation pass v1

Inputs are the two basis files, held/public.md and results/{statements,prediction}-v1.md. Here L denotes a tariff bound except where [L,U] denotes the native line.

## IA1, IA2 and C0

Let P be the pairs with equal settings. In B+A2 fix a member of P. B gives J ⊆ P, and the premise needed to invoke A2 is precisely the missing membership in J. In B+A1 the pair is installed, so c exists, is finite and nonnegative. Neither its domain nor equality of settings provides any equation relating its value to a+b.

Use one setting, two left plans of prices 1 and 3 and one right plan of price 0. Keep all those data fixed. In order of left plan, these expansions give all truth patterns for (A1,A2), where a dash means uninstalled.

| bills | pattern |
|---|---|
| 1,3 | T,T |
| –,3 | F,T |
| 0,3 | T,F |
| –,4 | F,F |

Thus the attempted deductions fail even for finite inhabited sorts. Deleting A1 keeps installed ⇒ summed at every budget by B and A2, but the converse fails at 1 in row two. Deleting A2 permits a discount (row three at 0), or an overcharge (2,3 at 1), breaking each direction separately. Both hypotheses are needed for the unrestricted theorem. Neither follows from existential C0 even at every setting and budget, as (1,–) and (1,4) show. At the same-pair level equivalence at every t forces A1 by testing t=a+b and then forces A2 by testing both t=c and t=a+b. Omitting J,c and defining installation and charges by the two formulas selects the unique good expansion. The reduct cannot distinguish the other expansions.

With both axioms an installed witness has equal settings by B and summed bill by A2. Conversely a matched affordable pair installs by A1 at its stated sum by A2. Write F,G for the infima by setting, with empty infimum infinite. At each x, every pair costs at least H(x)=F(x)+G(x). If H is finite, choose each local plan within ε/2 of its infimum and paste. Otherwise a fiber is empty. Hence the global infimum is w=inf H. A finite t below w fails, one above w succeeds by approximation, and t=w succeeds exactly if some x realizes w with both local infima attained. Equality forces both nonnegative slacks to vanish. The example of charges 1/n opposite 0 at a single setting shows why equality needs the qualification.

## C1

Write P_f(h)=min(f+h) and e=E_L f. Compactness and lower semicontinuity give minima. Triangle inequality makes e finite L-Lipschitz, and testing x=z gives e≤f. For each z choose x attaining the envelope. Then e(z)+h(z)≥f(x)+h(x)≥P_f(h), whereas e≤f gives the reverse comparison after minimization. Thus P_e=P_f. Identical envelopes imply identical prices. Conversely h(x)=L d(x,z) reads out e(z) for every z. The absolute difference between minima is at most the uniform envelope difference by pointwise comparison in both orders. A cone at a maximizer realizes this bound.

The exact optimal settings are argmin(e+h) intersected with {x:f(x)=e(x)} by equality of prices. Under equal envelopes, universal transfer of optimal settings from f to f' is therefore equivalent to inclusion of their contact sets in that order. Necessity uses a cone centered at each contact. Two-way transfer needs equality of contact sets. For L=0 the same proof applies. For example on [0,1], f(x)=(L+1)x and f'(x)=Lx agree after smoothing but differ in optimal settings for h=L(1−x). To reconstruct from any envelope optimum z, take a realizing x in the envelope and an attaining plan there. The inequality above is then equality. A component's private plan needs its own realization or a conversion map. Prices alone supply no such data. If all fibers are empty, all prices and envelopes are infinite, different from every proper case. Compare two such components by equality separately, without subtracting infinities.

## C2

Let k=g+h, s=M+L and D=diam X. For fixed k the maximal possible loss is

    A(k)=max_{x,z} [k(x)−k(z)−r d(x,z)] ≥ 0.

Indeed minimizing f(x)+r d(x,z)+k(z) gives P_{E_r f}(k) between P_f(k)−A(k) and P_f(k). Two profiles with the same summary therefore differ in price by at most A(k). At a maximizing pair take f zero at x and infinite elsewhere, and f'=r d(x,·). Both have summary f' by triangle inequality and testing on the diagonal. Their price gap and the substitution loss are exactly A(k). Both are realizable with single plans on finite fibers. Adding A(k)/2 to the summary price achieves the minimax absolute error, since any real output on that identical input incurs at least half the gap on one profile.

We have A(k)≤(s−r)₊ D. Equality follows with g,h cones of slopes M,L centered at z on a diameter pair x,z if s>r, including on an interval. Otherwise A(k)=0, so evaluating at every h=L d(·,z) gives the asserted E_L identity. Conversely the identity implies price equality by C1, which the example defeats for r<s and D>0. For D=0 every resolution works. With g fixed only, maximize A(g+h) over h by substituting L d(x,z) for h(x)−h(z), attainable by a cone.

## C3

Sort the 2m tagged endpoints t₁≤…≤t₂ₘ, breaking ties with starts before ends. For [a,b] the cost is (|x−a|+|x−b|−(b−a))/2 by projection. Pair tᵢ with t_{m+i} for i=1,…,m in the absolute-value sum. Each term pair is at least its span and equality holds exactly between those two endpoints. Their intersection is [tₘ,t_{m+1}], giving all and only minimizers, including integer tₘ.

Split the tagged list into halves. Exactly as many intervals lie wholly in the lower half as wholly in the upper, because split intervals consume one slot on each side. Match those two groups bijectively. At a median each matched pair costs exactly the gap from its left interval's end to its right interval's start, and split intervals cost zero. Drop zero gaps. Conversely for any disjoint matching, projections of x onto each pair and triangle inequality bound the pair's gap by its two costs. Summing proves a lower bound for every matching, attained by the constructed matching. Hence feasibility implies every matching fits, and if all fit then the constructed one does and its median works. A disjoint list of indices with gaps summing above budget certifies failure, and infeasibility always provides one. Zero total requires membership in every interval, and a common point conversely achieves zero. With floor(m/2) point intervals at L and the rest at U, each pair contributes at most U−L and the minimum is floor(m/2)(U−L), proving the sharp pair count.

Sorting takes O(m log(m+1)) comparisons, then linear work. Verify distinct indices by marking, recompute gaps, and compare the integer sum times the denominator to the numerator. If endpoints have ≤b bits, sums have O(b+log(m+1)) bits. One median takes O(b) bits, projections can be regenerated by clamping or written in O(mb) bits, and pair indices use O(m log(m+1)) bits. Verification uses linear arithmetic operations after reading the records, with one exact rational comparison.

## C3q

On [L,U] each native f is convex piecewise linear with integer slopes in [−m,m]. For such an f, E_r f clips the slopes to [−r,r] and retains the minimum and its value at each original minimizer. To see this, integrate the clipped slopes anchored at a minimizer to get w. On each side, w≤f by integration and w is r-Lipschitz, so w(z)≤E_r f(z). In the central region w=f and testing x=z suffices. On either clipped tail take x at its inner boundary where w=f. Then w(z)=f(x)+r|z−x|, proving the other inequality. This includes a boundary minimizer, flat segments and r=0.

Put j=ceil(r). If r is integral the summary already gives E_j. Otherwise every clipped slope strictly inside (−r,r) is unchanged at j, and ±r becomes ±j since the underlying slope is integral. For r>0 the minimizer set is unchanged by clipping, so these slopes and the minimum recover E_j uniquely. At r=0 we simply have j=0. Conversely equality at j implies equality at r by clipping again, or E_r E_j=E_r by triangle inequality.

Consequently equal summaries give price gap at most (s−j)₊ N by C2, N=U−L. For j≥m the profiles themselves coincide. For j<m each profile lies between the common E_j and E_j+(m−j)N by m-Lipschitz continuity and an envelope realizer. Combining bounds gives N[min(m,s)−j]₊. Equivalently, replace k by E_m k without changing native prices by C1 applied to k with tariff f, then use C2 at j with this min(m,s)-Lipschitz tariff.

For j<m take j point intervals at L and m−j whole-domain intervals versus m points at L. Their costs j(x−L) and m(x−L) have identical E_r. Use g,h of the two allowed slopes times (U−x). Their two prices are N min(j,s) and N min(m,s), attaining the bound whenever positive. Thus exact recovery holds precisely for ceil(r)≥min(m,s), i.e. r>ceil(min(m,s))−1 for positive min(m,s), and always for s=0. For a given summary and tariffs the possible native lists are finite. The midpoint of their extreme prices gives worst error at most half the bound, forced by the example. This is a price rule without any efficiency claim.

Direct substitution instead has sharp loss N[min(m,s)−r]₊ by C2 and the m-Lipschitz bound, attained by m points at L and the same tariffs. Thus direct exactness requires r≥min(m,s). On the unit grid clipping holds for successive differences by summation, or by linear interpolation since an envelope at a grid point has a grid minimizer. The same proof and examples work with integer sensitivities and integer tariffs on that grid, allowing real outputs.

## C4

For each operator and setting i, retain permissible actions meeting every required service test, and charge setup plus maximum listed bill per action. A native hard policy gives a common dial and such an action on each side. Conversely a matched pair specifies simultaneous choices before demand. Independent support realizes a pair of worst bills and no outcome exceeds their sum. Thus A1 and A2 hold, including setup exactly once per operator. Taking minima by dial yields F,G (infinite for missing actions) and value minᵢ(Fᵢ+Gᵢ). A budget witness gives that inequality by bounding both minima, and an affordable dial yields the two attaining actions. Empty overlap means failure. Arbitrary nonnegative integer tables with holes are realizable by one singleton bill per finite entry and zero setup, omitting actions for holes.

A negative certificate verifies the two maxima and local minima from the records and checks every dial is missing a side or exceeds budget. A maximizer index per action and minimizing action per nonempty fiber suffice with a scan, or regenerate them directly. A positive witness consists of dial and two action indices, verified by scanning their records. For R explicit records including actions and bills, preprocessing takes O(R+N+1) comparisons and additions with O(N+1) table entries plus input, and the witness takes O(log(N+2)+log(R+2)) bits. Bill sums add only a constant number of bits. If N is binary and the list sparse, sort present settings and intersect them in O(R log(R+1)) comparisons without expanding the dial. A full tariff table still costs N+1 entries.

Finite contexts use C1 and C2 with d(i,j)=|i−j|. E_r is computed by a forward minimum with the preceding value plus r and a backward minimum with the following value plus r, because each sweep covers the candidates on its side. Retain source indices for reconstruction. For arbitrary real tariffs these are arithmetic counts, with bit costs dependent on representation. An arbitrary second operator need not be Lipschitz or even finite everywhere. Equality against all such operators forces the full table by probing a single allowed dial, and identical tables suffice. For a worked example F=(0,3), F'=(0,1) agree at resolution 1. Adding g=h=(1,0) gives prices 2 and 1.

For integer tables with holes, real tariffs and total slope s, direct substitution still loses exactly (s−r)₊ N in the worst case by the one-finite-entry example. But the sharp gap among equal summaries is

    max_{d=0,…,N} [s d−ceil(r d)].

Indeed orient two such tables F,G so P_F(k)≤P_G(k). At an optimal i for F+k, choose j realizing E_r G(i)≤F(i). Then F(i)−G(j)≥ceil(r|i−j|) by integrality. Comparing G(j)+k(j) to F(i)+k(i) proves the bound. For any positive maximizing distance d take G finite only at 0 with value 0, add to F a second setting d with cost ceil(r d), and otherwise copy G. The extra cone cannot lower E_r G by triangle inequality. Tariffs summing to s|x−d| attain the gap. Therefore for N>0 summary recovery is exact iff s≤min_{1≤d≤N} ceil(r d)/d. At N=0 it is always exact. This differs from C3q because arbitrary tables need not be convex.

With shared demand, two equally possible states and bills (0,2) opposite (2,0) have actual worst total 2, whereas aligned (0,2) opposite (0,2) gives 4 with the same margins. In any finite nonempty joint support exact addition holds for a fixed pair iff some joint state attains both individual maxima, by vanishing slacks. Hidden action incompatibility can exclude the only matched pair even with two zero bills, breaking A1 independently.

Translate x=L+i, issuing singleton bills dist(L+i,I) at zero setup, adding by occurrence or partitioning the list between the two operators. Explicit expansion costs O(m(N+1)) arithmetic operations, possibly exponential in binary input length. The integer median preserves the uncontextualized optimum and every budget answer. Arbitrary between-grid tariffs need not preserve grid optimality. Reverse translation fails in general because interval tables are finite and discretely convex, whereas (0,1,0) is realizable by dial actions. Even a strictly positive constant on a two-point grid cannot arise from one interval. 
