# The cost of a common answer

*PC-X research note · 20 December 2026 · Proposed result for independent review*

When can the price of solving a problem under partial information be inferred from the prices on smaller sets of possibilities? A sharp distinction appears even for one hidden linear equation.

## Three possible equations

A hidden case is numbered 1, 2 or 3. There is a bit b and a string of m bits, with m ≥ 1. Each bit costs one read. Odd parity of the string means case 1. Even parity permits either case 2 or case 3. Every consistent combination is possible. Return a point satisfying the actual equation.

$$ 1:\ x=b \qquad 2:\ y=b \qquad 3:\ x+y=2b+1. $$

| Cases still possible | A valid point after reading b | Optimal cost |
| --- | --- | --- |
| 1 and 2 | (b, b) | 1 |
| 1 and 3 | (b, b + 1) | 1 |
| 2 and 3 | (b + 1, b) | 1 |
| All three | Use parity to choose between two points | m + 1 |

**Why the gap is exact.** For a fixed case, the two values of b give disjoint parallel lines. A correct procedure must read b. Under the full promise, leaving any string bit unread keeps both parities possible. The three lines have no common point. Reading all bits suffices by returning (b, b) on odd parity and (b + 1, b) on even parity. There is no delayed information in this example.

In one real variable, each nontrivial linear equation defines a point. If every pair of possible cases can be handled for one read, three reads always suffice under the rules in Theorem 1. The analogous bound in two variables fails by an arbitrarily large amount.

## The research question

Which entire tables of optimal costs can occur as the set of possible cases varies? The proposed theorem characterizes every such table for a finite model. The controlling parameter is the largest number of worlds that can be needed to witness the absence of a common answer. The proof gives both a restriction on every problem and a construction realizing every table that satisfies it.

This is a mathematical proposal. Priority and independent proof review remain open. The scope is exact information acquisition with reusable observations.

---

# A representation theorem

## Model

**Cases and worlds.** Let X be a nonempty finite set of case labels. A task specifies finitely many worlds, each with one label in X. Each label occurs and may describe multiple worlds. The initial promise B is a subset of X. Every world with a label in B is possible. The same world table, tests and goal apply to every promise.

**Evidence.** A deterministic procedure may adaptively request any of finitely many tests. A test returns a fixed function of the world and has a nonnegative integer price. Tests leave the world, rights, other tests and eventual receipt unchanged. There is no separate time limit. After irrevocably ending the test phase, the procedure observes one free receipt, also a fixed function of the world. The receipt may be constant. There are no later tests.

**Response.** Each world allows a set of answers belonging to a fixed family H of nonempty subsets of a common answer space. One answer must work for every world consistent with the promise, paid transcript and receipt. Computation is free. Write f(B) for the least worst-case total test cost, with zero for the empty promise and infinity for impossibility. Repeated tests can be removed, so a finite optimum is attained.

**Helly number.** Assume k ≥ 2 is the largest size of an inclusion-minimal finite subfamily of H with empty intersection. Every finite conflict thus has a witness of size at most k, and some conflict needs k. Only finite subfamilies enter the argument.

## Theorem 1 · Exact characterization

Fix X and H. As the finite task varies, a nonnegative integer or infinite table f with f(∅) = 0 occurs exactly when it satisfies the following inequalities for every promise B and every finite list of subsets A₁, …, Aₘ of X.

$$ B^k \subseteq \bigcup_{i=1}^m A_i^k \quad\Longrightarrow\quad f(B)\leq \sum_{i=1}^m f(A_i). $$

Here Bᵏ contains all ordered k-tuples with repetitions. Equivalently, each nonempty subset of B of size at most k must lie wholly in at least one listed set. Repetition accounts for conflicts involving fewer than k distinct labels.

The converse uses the very same answer family H for every table. Binary tests of unit price suffice, and for each promise the constructed task admits an optimal test list chosen in advance whenever it is solvable.

---

# Why the theorem holds

## Necessity · combine local solutions

Take a cover in Theorem 1 with finite right side. Run the optimal test phase for each promise Aᵢ on the same actual world, deferring the common receipt. A simulated procedure may see answers that are impossible under its own promise. Abandon that simulation as soon as this happens. The last test was chosen at a still feasible prefix, so its price is included in the local worst-case budget. The total cost is at most the sum.

After receiving the receipt, consider all surviving worlds in B. If their acceptable answers have empty intersection, at most k of them already conflict. Some Aᵢ contains all their labels. Its simulation could never have been abandoned, since all these worlds explain its answers. They also share the receipt. Its correct local answer contradicts the conflict. Thus a common answer exists. There are only finitely many transcripts, so a witness can be selected in advance for each reachable one.

## Sufficiency · one construction for all promises

Choose k sets H₁, …, Hₖ in H with empty intersection such that deleting any one restores an answer. For each r fix an answer aᵣ in every set except Hᵣ. A world consists of a tuple t of k labels and a hidden position j between 1 and k. Its label is tⱼ, its acceptable set is Hⱼ and its late receipt is t. Allow every tuple and position, including repeated labels.

Let each menu entry specify a subset A and price c. Its binary test is

$$ q_A(t,j)=1\quad\Longleftrightarrow\quad t\in A^k\ \mathrm{and}\ j=1. $$

**Exact menu price.** Under promise B the optimum equals the cheapest collection of entries covering Bᵏ by their Aᵏ. To attain it, buy that collection. If some tᵣ lies outside B, then r cannot be j, so return aᵣ. Otherwise a purchased entry covers t. Its bit tells whether j is 1. Return a₂ on a one and a₁ on a zero.

For the lower bound, follow the all-zero answers. This path is possible for nonempty B by repeating any one label in B and taking j = 2. If a tuple t in Bᵏ remains uncovered at stopping, then for that tuple all k hidden positions produce the zero transcript and reveal t. No common answer exists. Thus even an adaptive winner pays for a cover on this path.

Offer one entry at price f(A) for each nonempty A of finite price. The theorem's inequalities rule out a cheaper cover of any B. The entry for B attains its finite price. An infinite entry cannot have a finite cover. This proves simultaneous realization, with the unit-price refinement below.

---

# How much information is necessary?

## Unit prices and timing

**Unit reads.** For each positive integer price c, provide c separate bit coordinates whose parity is the entry's answer. Allow all strings of that parity, independently across entries conditional on the original world. Every proper partial block is consistent with either answer. On the all-zero path only fully read blocks can exclude a hidden position. Put the values of zero-price entries in the free receipt. A tuple missed by all completed blocks and all zero-price entries still permits every position with identical zero data. The cover upper bound reads complete blocks. This proves the unit-price assertion.

**Moving the receipt.** In the realizing construction, reveal the tuple before any reads. For tuples entirely in B, it now suffices to buy one cheapest entry containing their set of labels. On the all-zero path one such entry must be resolved, including any free bits. For other tuples, a missing position already supplies an answer. Monotonicity follows by a one-set cover. Hence the early price in this particular construction is

$$ f_{\rm early}(B)=\max_{\varnothing\ne S\subseteq B,\ |S|\leq k} f(S) \qquad (B\ne\varnothing). $$

For n labels with n ≥ k, the late price on the full set is at most the sum of the prices on all k-element promises. The resulting factor of n choose k over the largest such price is sharp. Offer one unit-price test for each k-element set and no others. Every such set must be bought, while a known tuple needs only one. The timing statement concerns this construction. An unrestricted receipt can encode much more information.

## A hierarchy from linear algebra

For individual nontrivial affine equations in d variables, d ≥ 1, the Helly number is d + 1. In an inconsistent system, retain a basis of the coefficient rows. Those at most d equations are consistent. Some further row has a right-hand side different from what the basis implies, witnessing inconsistency. Sharpness follows from the d coordinate equations setting each variable to zero together with the equation setting their sum to one.

Thus the family of affine hyperplanes in real d-space and the family of all nonempty convex sets there allow exactly the same collection of price tables, by the finite form of Helly's theorem [1]. The actual tasks may have entirely different prices. On k labels, zero cost on every proper subset and positive cost on the full set separates level k from level k − 1 for k ≥ 3. At k at least the number of labels, the only restrictions left are monotonicity and the empty-set convention.

---

# The price of replacing a signal

## Corollary 2 · Exact worst-case comparison

Consider two information sources F and G on X. Each is a cover by nonempty subsets. Before buying tests the solver is told a member of the cover containing the true label. Every such member is possible for every world with that label. The solver must succeed in the worst case. Thus the task's price with F is the largest f(A) over its members.

For a possible message B from G, let N(B) be the fewest members of F whose k-th powers cover Bᵏ, or infinity if this cannot be done. Write Γ for the largest N(B) over G. For every task with a positive finite F-price, Theorem 1 bounds the G-price by Γ times the F-price when Γ is finite. In fact, over tasks T in this model the bound is exact.

$$ \sup_{T:\ 0<C_F(T)<\infty}\frac{C_G(T)}{C_F(T)}=\max_{B\in G}N(B)=\Gamma. $$

**Sharpness.** Use the tuple construction with a unit test for every member of F. Every F-message costs exactly one and every G-message costs exactly N(B). This one task attains the comparison against all G simultaneously. If Γ is infinite, adding one test covering X at arbitrarily large integer cost gives unbounded finite ratios.

For three labels, let F report a pair containing the truth and let G give no information. With k = 2 all three pairs are needed, so Γ = 3. With k = 3 no pair covers the triple, so Γ is infinite. The same signal change can have bounded or unbounded cost depending on the answer family.

## Repeated coordinates

Form n-coordinate sources with rectangular messages, holding k fixed. Let Γ* use fractional covers, with nonnegative weights giving each tuple total weight at least one. When Γ is finite, the exact worst-case factors Γₙ on these product sources satisfy

$$ (\Gamma^*)^n \leq \Gamma_n \leq (1+kn\ln |X|)(\Gamma^*)^n. $$

Transpose an array of k tuples of length n. The cover instance becomes a product of the coordinate cover instances. Fractional covering costs multiply by taking products of primal covers and dual packings [2]. On N demand points, greedy covering costs at most 1 + ln N times the fractional optimum. Indeed, with r points left and fractional cost p, some set covers at least r/p points. Charging each of these at most p/r pays for the step, and the harmonic sum gives the bound. Here N is at most the kn-th power of |X|. Consequently the n-th root tends to Γ*. Tasks may couple all coordinates. This is a consequence of classical cover theory, with no claim about independent repetitions of one fixed task.

---

# Resources and the limits of composition

## Corollary 3 · Several budgets and permissions

Retain the model but give each test an additive vector of nonnegative integer charges and a fixed set of required permissions from a finite list. Permissions enable tests without other effects. A budget consists of componentwise caps and a set of available permissions. Write V(B) for all budgets admitting a winner on B. Combine budgets by adding their caps and taking the union of permissions.

A table of such sets is realizable exactly when each V(B) is upward closed, V(∅) contains every budget, and for every cover in Theorem 1 one can combine any one feasible budget from each V(Aᵢ) to obtain a member of V(B).

**Proof.** The same simulations prove necessity component by component. For the converse install a copy of the binary test for A for every minimal budget in V(A), using exactly its vector and permission requirements. There are only finitely many such budgets. For fixed permissions, an infinite sequence of integer vectors has an infinite coordinatewise nondecreasing subsequence by successive extraction in each coordinate. Distinct minimal budgets form an antichain. Each feasible budget dominates a minimal one by finite descent. The all-zero branch forces a cover, and its combined budget is below the actual caps and permissions. Closure gives membership. A single test for B attains each minimal budget there.

This recovers simultaneous tradeoffs for fixed passive permissions. Freezing a resource in the original PC can delete an entire operation based on its possible effects. When those effects depend on history, this corollary alone does not represent the operation.

## Two ways to break the theorem's scope

**Irreversible tests.** Take three labels and an independent secret bit. There is one button per pair. A button reports the bit inside its pair and zero outside it, then disables the other buttons. Reporting the bit costs one on every pair. On all three labels, any first press can leave both bits possible and no remaining test. The price is infinite despite a two-answer conflict bound. The simulation proof required the next test to remain available.

**Removing the receipt.** With two singleton answer sets, unit-cost tests and no free observations, zero cost on each single label fixes a binary answer per label. Among three labels, two must agree, giving a zero-cost pair. Yet zero on singletons, one on pairs and three on the triple satisfies the k = 2 inequalities. The terminal receipt matters to the full converse.

One controlled extension is possible. Allow an initial, irreversible choice of which tests may be used. The next result computes exactly how many such choices are needed. Fully history-dependent access remains open here.

---

# How many exclusive menus are needed?

## Theorem 4 · An exact coloring criterion

Allow one initial choice among r menus after learning the promise B and before seeing any evidence. That choice is free and irrevocable. Within each menu the rules of Theorem 1 apply. Menus share the worlds, answer sets and receipt. A solver may choose a different menu for each B.

Take a monotone price table f with f(∅) = 0. Make a hypergraph whose vertices are the nonempty sets A of finite price. A collection of such vertices is a forbidden edge if, for some B, it covers all of Bᵏ but costs strictly less than f(B). As before, A covers the tuples in Aᵏ. In symbols, an edge E satisfies

$$ B^k\subseteq\bigcup_{A\in E} A^k \qquad\mathrm{and}\qquad \sum_{A\in E} f(A)<f(B). $$

Then f is realizable with at most r menus if and only if these vertices can be colored with r colors so that no forbidden edge has a single color. Equivalently, the minimum menu count is the hypergraph's chromatic number, with at least one menu by convention.

**Necessity.** Color each finite-price promise by a menu attaining that price. A single-colored forbidden edge would let the solver combine all its local procedures within the same menu using Theorem 1. That would beat the claimed optimum on B.

**Sufficiency.** Use the same tuple worlds and receipt for all colors. Install the test for A at price f(A) only in its assigned menu. The entry for B gives the claimed upper bound whenever f(B) is finite. Any strictly cheaper success, including finite success where f(B) is infinite, would force a single-colored cover on its all-zero path. That is a forbidden edge. For strictly positive finite entries, replace each price by its unit-bit block. If prices can be zero, keep those free tests local to their menus. Revealing them across all menus would change the problem.

## Why the menu count matters

Monotonicity prevents a forbidden edge of size one. With no bound on menus, every monotone table is therefore possible by using one color per vertex. With one menu, the full cover inequalities return. An initial choice of access rights can change which global cost laws hold, even when every subsequent read is passive.

The theorem determines the minimum over all realizing tasks in this model. Reconstructing the menus of a particular installed system from its costs is a different inverse problem.

---

# A Ramsey threshold for acquisition

## Corollary 5 · A family of exact thresholds

Let n be the number of labels. Fix k ≥ 2 and r ≥ 1. Ask whether there exists one task with at most r exclusive test menus whose cost is one on each nonempty promise of size at most k, and k + 2 on every larger promise. Let R denote the least n for which every r-coloring of the k-element subsets of n labels contains a (k + 1)-element set whose k-element subsets all have one color [5].

$$ \mathrm{The\ price\ table\ is\ realizable}\quad\Longleftrightarrow\quad n<R. $$

**From prices to a coloring.** Color each k-element set by a menu where its price is one. In a single-colored (k + 1)-element set, the k + 1 smaller sets of size k cover every k-tuple, including repetitions. The solver could pay at most k + 1 in that menu. The specified price is k + 2.

**From a coloring to prices.** Give the k-element sets their colors and assign all other vertices arbitrarily. A cover beating price k + 2 can only use sets of size at most k. To cover a larger B, it must include each k-element subset of B, since no other cheap set contains its k distinct labels. A single-colored cover would yield a forbidden (k + 1)-element set. Apply Theorem 4. All prices are positive on nonempty promises, so unit binary reads suffice.

## Five labels work, six cannot

For k = 2 and two menus the threshold is the classical R(3,3) = 6. On five labels, color a five-cycle one color and its complementary cycle another. Neither contains a triangle. On six labels, some vertex has three neighbors of one color. An edge of that color among those neighbors completes a triangle. Otherwise the neighbors form a triangle in the other color.

The checker found 12 valid labeled colorings among 1,024 on five labels and none among 32,768 on six. For each valid coloring it solved all 31 nonempty promises, giving 372 prices in each of two implementations, weighted tests and unit bits. Of 719 monotone tables on three labels with k = 2 and prices 0, 1, 2 or infinity, 134 needed exactly two menus and 585 needed one.

The Ramsey number is classical. The proposed contribution is an equivalence between the acquisition model and the coloring condition. It produces no new numerical Ramsey bound.

---

# Evidence and prior work

## What the calculation checks

The companion program pcx_cost_check.py uses only the Python standard library. Run it with Python 3.10 or later. One routine solves the adaptive minimax problem by splitting the remaining physical worlds on each useful test. It allows stopping only if each possible receipt has a common answer. A separate routine enumerates covers without using the decision recursion.

| Finite check | Scope | Result |
| --- | --- | --- |
| Tuple test menus | 3 labels, k = 2 and 3, prices 0, 1, 2 or absent | 229,376 prices matched |
| Tables unchanged by optimization | 16,384 menus per k | 585 and 719 respectively |
| Other decision tables | 4 worlds, 3 receipt schemes, 128 menus | 37,248 tasks passed |
| Unit-bit expansions | 4 menus, 7 promises apiece | 28 prices matched |
| Three lines | m from 1 through 8, 7 promises apiece | 56 prices matched |

These are internal finite checks. They do not certify the general proof, priority, or any deployed system. The construction uses artificial finite world tables and may require exponentially many tests.

## Relationship to PC-X

The original PC separates evidence, representation and authority. T04–T14 price distinctions, T28–T29 ask for a common feasible continuation, T30.P gives small obstructions under convexity, T33 and T39 isolate passive checks, and T40 studies what can be purchased before a receipt. Here the object being classified is the entire function of the initial promise. A later controller can count as an answer when its admissible set is fixed per world and earlier tests leave its resources and opportunities intact. No automatic reduction covers noisy observations, adversarial feedback or T36's infinite obligations.

[PC-X manuscript, Appendices A–G](https://github.com/Perceptive-Closure/PC-X/blob/0b181f24e637a0905a6f993cd1bfc48ba6de45da/PAPER/PC-X-FULL-PAPER.pdf) · [T31–T40 synthesis](https://github.com/Perceptive-Closure/PC-X/blob/4e2d47f/RESEARCH/T31-T40/SYNTHESIS.md) · [Claim register](https://github.com/Perceptive-Closure/PC-X/blob/4e2d47f/RESEARCH/T31-T40/CLAIMS.csv) · [Project priority audit](https://github.com/Perceptive-Closure/PC-X/blob/4e2d47f/RESEARCH/T31-T40/PRIOR-WORK.md)

## Closest results to compare

[1] [Holmsen and Wenger, Helly-Type Theorems and Geometric Transversals, Theorem 4.1.1](https://www.csun.edu/~ctoth/Handbook/chap4.pdf). Finite convex intersection witnesses supply the geometric parameter.

[2] [Scheinerman and Ullman, Fractional Graph Theory, §1.6](https://www.ams.jhu.edu/ers/wp-content/uploads/2015/12/fgt.pdf). The product rate follows from established fractional covering theory.

[3] [Javdani et al., Near Optimal Bayesian Active Learning for Decision Making, Theorem 1](https://proceedings.mlr.press/v33/javdani14.pdf). Their hyperedges encode failure to share a decision region. This is a close precedent for the necessity argument.

[4] [Drucker, Multitask Efficiencies in the Decision Tree Model](https://arxiv.org/abs/0808.2662). His scaled approximation concerns subsets of functions computed together on common inputs. Here subsets restrict possible cases of a single task, with auxiliary worlds and a late receipt. Whether the exact characterization already follows from prior constructions remains open.

[5] [Conlon, Fox and Sudakov, Hypergraph Ramsey Numbers](https://www.its.caltech.edu/~dconlon/offdiagonal-hypergraph.pdf). See the complete uniform hypergraph formulation. The triangle threshold is proved directly above.
