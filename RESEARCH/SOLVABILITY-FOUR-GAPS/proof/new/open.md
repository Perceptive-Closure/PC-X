# O | Independent receipt derivation v1

Input read 2026-12-21T10:44:25.2067042Z. locks/open.md SHA-256 4EF06B10170C755CEBF7244FAA9BA47187535B7494542E911710C17D858B2C7A.

## O1a | Construction

For t=min(R,n-1), take an edge ij for each 1<=i<=t and i<j<=n. Its witness worlds use receipt i. Give label i the bit 1 there, label j the bit 0. More precisely use a single positive world (i,i,1) per center i, and negative worlds (j,i,0) for every edge. No free observation. At unit cost each edge e=(i,j) tests whether the world is exactly its negative world. Singleton promises cost zero. A pair ij with i<j can conflict only on receipt i and only when i<=t. Its edge test resolves that conflict, so all pairs cost at most one.

## O1b | Lower proof and transcript validity

All tests return zero in any fixed positive world. Along this actual path every omitted edge retains both its positive and negative witness possibilities, with equal receipts and unequal bits. Thus all edges must be tested, and testing all suffices. Count = sum_{i=1}^t (n-i). This lower bound uses a fixed hidden world throughout. Conditional on matching upper bounds it proves strict increases through n-1 symbols.

## O3a | Simulation of a restricted policy under a bigger promise

Let f(A) be the promised table. At any stage, pay at most f(A) for an independently simulated finite-cost A policy from scratch, replaying free observations and tests using the same world. Delay its stopping action. Instead, output a vector v of the final bits the policy would give for each possible receipt, defaulting impossible entries arbitrarily. On histories impossible under A abort the simulation immediately, emitting defaults. Any paid query made was prescribed at a history still possible under A, whence its cumulative cost including that query is within the bound. Stopping uses no actual receipt. This works with cost zero, with free observations, and when the true label is outside A. Finite worlds and terminating policies give finite trees on feasible histories. If the label is in A and actual receipt r then v_r is its true bit. The simulation is deterministic with the same vector on replay.

## O3b | Decision procedure and necessity

Use nonnegative integer or infinity entries, f(empty)=0 when supplied. A game datum is (i,r,b) in [n] x [R] x {0,1}. Start with all possible data. An action A with finite f(A) costs f(A), and has outcomes all R-bit vectors v. Keep exactly the current data satisfying i outside A or b=v_r. Discard empty branches. Never repeat an action on a path. A state permits stopping iff for each receipt all surviving bits agree, ignoring absent receipts. Evaluate by backward induction, minimizing over unused actions and taking the maximum over surviving outcomes, adding the action cost. A dead nonterminal costs infinity. To evaluate promise S restrict initial labels to S, and denote the resulting value by g(S). This is finite computation even for zero-cost actions or infinite optimum.

Any realizing instance can run this game strategy using O3a, so f(S)<=g(S) by optimality. Conversely g(S)<=f(S) by taking action S directly when finite, with the infinite case vacuous. Equality everywhere is necessary.

## O3c | Sufficiency and encoding

Make one world per datum and simultaneous choice of one legal answer vector for *each* finite action. Legal means the implication in O3b. Give that world its datum's label, receipt and bit. Each action reads its own coordinate and no other. No extra observations. For every distinct-action transcript, precisely the surviving data have a world witnessing it, since unused coordinates can be filled independently. Every action is passive and repeated queries convey nothing new. Any decision tree for this instance can omit repeats and is therefore covered by the recurrence. Even if all free observations are pooled initially, an optimal game strategy may read all zero-cost actions first and cache them at no disadvantage. Thus g is exactly the optimum on all promises at once and equality suffices. With q finite actions, at most 2nR * 2^(Rq) worlds and q tests suffice. Tabulate the qR answer bits per world plus the label, receipt, bit, and a separate test-cost list. This is a decidability bound, with no polynomial encoding promised.

## O3d | Least alphabet, both directions

For a target S let c(S) be the minimum sum of finite f(A) over collections of actions covering every singleton and every unordered pair in S, a set U being covered when U subset A. Infinite if impossible. Running a cover and retaining receipt-wise answer vectors suffices because conflicting possibilities would have either one label or two and would contradict some covering vector. Hence every realizable table has f(S)<=c(S), and c(S)<=f(S) by the single action S when available.

At R*=n(n+1)/2 allocate one receipt to each singleton and pair. For a lower bound on universal game value on S, put two opposite bits on that singleton's label for singleton receipts, and one bit per endpoint for each pair receipt, opposite across endpoints. When answering A keep at each still-uncovered receipt both possibilities if its label set is not covered by A. This is possible as at most one of its two possibilities is constrained by A. At newly covered receipts retain one witness, and keep each such witness forever by consistent answers later. Since coordinates of the vector are independent the path stays feasible. Every stopping path so obtained needs a full cover, or can never stop if none exists. Thus g(S)>=c(S) at R*, also when c(S)=infinity. Empty promises are trivial. Consequently any realizable f can already be realized with at most R* receipts. Check increasing R through that cap by O3b-c and take the first success, or declare no such finite alphabet. Extra symbols can always be unused.

## O2a | Partial-word game

Simulate each singleton freely by O3a. Each label now has a partial binary word indexed by receipts, agreeing with the simulated vector on still possible coordinates. An edge between labels differing at an active coordinate can be queried by simulating the corresponding pair for cost at most one. This erases from either word any entries inconsistent with the common answer vector. Other coordinates may be retained conservatively. Each conflict coordinate loses at least one endpoint entry. Edges never reappear. With no edges one may stop because each receipt gives a single bit among all possible labels. The conservative game is enough for upper bounds and fixed-product worlds in O3c explain why off-promise answers cannot be assumed informative.

## O2b | Disjoint cuts

A receipt with both signs still present defines a complete bipartite cut, omitting blank labels. Ignore inactive receipts. Each queried edge erases at least one incidence of each cut witnessing it, so cost is at most sum over active cuts of (size minus one), the last deletion of a cut leaving at least one incidence or allowing at least a unit decrease in this potential.

If no edge lies in two cuts, this sum is at most B(n,R)=binom(n,2)-binom(n-min(R,n-1),2). Indeed for n<=R+1 each size minus one is bounded by the number of edges of the cut and all such edges are distinct. For larger n omit a label which is never a singleton side facing two or more labels. At most R labels are forbidden. Each cut loses at most one from the sum, including a two-element cut becoming inactive. Induction and B(n,R)=B(n-1,R)+R prove the claim.

## O2c | General partial upper bound

Always test multi-cut edges first while available. If q such tests were made, the initial potential <=R(n-1) has dropped by at least 2q. The residual is disjoint, hence for R<=n-1 total cost <= min(B(n,R)+q,R(n-1)-q), in particular <= B(n,R)+floor(binom(R,2)/2). Also testing each edge once gives binom(n,2). Together these solve R=1,2 and R>=n-1. At (6,3) the bounds at this stage are 12 through 13. No general equality follows just from these two potentials.

## O4a | Earlier receipt

If the receipt is free initially or available before arbitrary further testing, fix its value and discard all other columns. Unit pair tests eliminate one label in each conflict, so n-1 suffice. O1 with one used symbol attains n-1. Late stopping permits ignoring any extra symbols but in general cannot simulate this early information.

## O4b | One paid batch

For R=1 after free singleton observations the conflict graph is bipartite with at most floor(n^2/4) edges. For arbitrary R the graph is a subgraph of a complete multipartite graph with at most 2^R parts by filling each blank arbitrarily and grouping equal words. The largest such edge count uses balanced part sizes by moving one element from a part at least two larger to the smaller. Querying all cross-pairs nonadaptively suffices. Attain the bound by giving each label a distinct-part code as appropriate and one world per label and receipt with that code bit. Each unit pair test returns the label's entire code on either endpoint, and an independently arbitrary vector outside those endpoints, enumerating all simultaneous choices as separate worlds. On any omitted unequal-code pair the answer vectors of the selected tests can be chosen jointly consistent with *either* endpoint, since no test contains both. The two data with a differing receipt then survive. This gives the exact one-batch answer, assuming free observations can precede the batch. With early receipt it specializes to the binary cut bound.

## O4c | More paid rounds

For any fixed number d of adaptive batches, a finite exact extremal procedure under the singleton and pair hypotheses takes the universal product instance with singleton values zero and pair values one, only those actions present. Every allowed problem simulates a free singleton or unit pair by O3a within the same batch structure because there is at most one positive-cost test on a simulated path and free observations are pooled. Conversely the product instance itself satisfies the hypotheses. Use O3b with one action replaced by a batch of unused pair actions, paying cardinality, choosing their vectors jointly and decrementing d. At no remaining rounds permit only stopping. This gives a finite exact algorithm and monotone interpolation through d=binom(n,2), though not an explicit formula for all d. It does not presume that a multi-test general f(A) simulation fits one batch.

## O5 | Native tools

Only a common-answer-vector simulation, passive independent tables, finite adversarial search and combinatorial counting enter these arguments. No representation framework is required for the results proved here.

## O2d | Ordered cuts and exact three-symbol bound

After the independent partial proof above the coordinator proposed processing columns in sequence and counting forests. For each receipt process its current cut until one sign vanishes. Each comparison discards one or both of the endpoints from that column permanently. Thus that stage's edge graph is a forest (the earliest edge in any alleged cycle would already discard a necessary endpoint). At the start of each stage there are no earlier queried edges across the current opposite sets A and B. These facts are hereditary under restricting the graph to induced vertex subsets, as are the bounds that follow.

The first two forests have at most 2s-3 edges on s>=2 labels. Two trees spanning these labels would make the second cut cover them all and forbid the first tree from being connected. For a third active cut let a,b be the two sizes, c=n-a-b. Take n>=4. If c>=2 the third forest costs at most n-3, as required. If c=1 all previous edges lie inside A+C or B+C, so there are at most 2(a+1)-3+2(b+1)-3=2n-4, and the third forest adds at most n-2. If c=0 the first two forests have at most 2n-5 edges because each side of size s>=2 contributes at most 2s-3 and at most one side can be a singleton. Add n-1. An inactive cut contributes nothing. Thus D(n,3)=3n-6 for n>=4, including D(6,3)=12, with smaller n covered by the edge bound.

## O2e | Conditional rank approach, gap for general ordered forests

A further elementary linear algebra calculation identifies a sufficient condition. Attach points p_v in dimension r to n>=r+1 vertices and an edge row for uv with blocks p_u-p_v and p_v-p_u at its endpoints. When the points affinely span, the kernel contains r translations and binom(r,2) independent skew-symmetric infinitesimal rotations. Their independence follows by taking affine differences, so the row rank is at most B(n,r). Full row independence for one placement implies it for generic placements by a nonzero minor, allowing general affine position as well.

Suppose the previous edges admit independent rows in dimension r-1 and at most r-1 labels C are missing from the new cut. Choose previous generic positions x_v. An affine form h vanishes on C and is nonzero on A+B (general position and avoidance of finitely many proper subspaces). Lift A+C to height 0 and B to height h(x). Old rows stay independent on the first coordinates. At each vertex in A or B independently choose a velocity normal to its own hyperplane, keeping C fixed. Old rows vanish on all these motions because no old edge crosses A to B and C lies in both hyperplanes. Each new edge evaluates with nonzero coefficients on both endpoints. Forest leaf elimination proves independence of the new rows modulo the old. This proves the target by induction whenever each active stage r omits at most r-1 labels, with a forest as base case. For larger omissions the stage itself is inexpensive but this lift need not apply, and later stages may still need the independence conclusion. This is a gap in the general argument.
