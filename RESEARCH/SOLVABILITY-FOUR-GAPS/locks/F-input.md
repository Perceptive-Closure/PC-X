# Statement lock 1
Use basis/language-v1.md, basis/native-v1.md, held/public.md and held/scope.md. Split both directions of each equivalence. These are proposed propositions, not assumed.
 
C0, IA1, IA2 as in language-v1. C1–C4 are flagship candidates. X is a nonempty compact metric space, f the cost by setting from a component with attained finite minima on nonempty fibers, +∞ otherwise, lower semicontinuous, finite somewhere (handle empty separately). Interface tariff contexts add any finite nonnegative L-Lipschitz h, L≥0, and then optimize the shared setting. Charge the full sum; no sharing or leakage. Put E_r f(z)=min_x [ f(x)+r d(x,z) ]. 
* C1. Equality of E_L exactly captures price equality in all those contexts, and sup norm distance equals the maximum absolute observable price discrepancy. Characterize when this also transfers witnesses.
* C2. Append an M-Lipschitz tariff g before such contexts. For every r≥L+M, E_L(f+g)=E_L(E_r f+g). For 0≤r<L+M the maximum possible price underestimate for these contexts from using E_r f in place of f is exactly (L+M−r) diam X. Also determine maximum possible discrepancy among components agreeing at resolution r and best worst absolute error of **any** real price estimator based on that summary, given g,h. Show sharpness even on intervals. No construction of a general optimization algorithm is requested.
* C3. For a line component of m≥1 closed integer-ended intervals in [L,U], native cost for a shared point is the sum of distances. Predict minimum = sum of positive gaps between disjointly paired intervals for an optimal partial matching. Every median of the 2m endpoints minimizes and the entire optimal set is the middle closed interval. A finite budget is feasible iff every such sum fits. Predict a checkable pairing attaining equality, simultaneous separate minima iff common intersection, integer witness and O(m log m) comparisons. Determine sharp resolution threshold in C2 on this class with m fixed and real slopes (check rounding; formulate sharp restriction separately). 
* C4. For the dial service in basis/native-v1.md with independent bill choices and nonnegative integer costs including setup, prove both native maps, exact contextual composition, obstruction and costs. Attack arbitrary couplings and hidden compatibility. Translate unit interval deviations to dial records and delimit reverse translation. Include a worked distinguishing context.
 
A1a–A1c (distinct from the axioms), AU, AE. Test every direction and boundary of kit prompt §5A including uniqueness, price comparisons, finite description size and diagonal obstruction, representation, choice, and failure of marginal composition. 
B1N, B1S, Bunit, Bearly, Bsignal, Bproduct, Bperm, Bcolor, BRamsey, Bstrategy. Test §5B and the kit’s signal, hierarchy, menu and product propositions separately. No new algorithms for general hard problems. Use known elementary facts and small finite illustrations.
D1–D4. For logic, computable selection, original PC and finite service in held/scope.md attempt exact representation of the respective native judgments by choices indexed by permitted observations and per-case demands. Claim compactness only for closed classes in the stated compact space, and gluing only in the exact image of A1,A2. Test all converses and economic overheads. No effective universality is presumed.


# Additional frozen consequences, scrutinize separately

AE2. A finite effective specification may generate a countable family of uniformly decidable clopen requirements on bit streams indexed by naturals. Each finite list with literals has computable price and the full list has promised optimum in {0,1}. In this class there is no general computable upper bound from the code on the least cardinality of a failing sublist at budget zero when one exists, and no general method returning even the optimal first bit (any bit extendible to an optimum). The sublist must be drawn from the specified collection itself. 

C2f. For fixed tariff sum T=g+h the largest price spread over C2 components with the same summary equals max_{x,z}(T(x)−T(z)−r d(x,z)). For arbitrary nonnegative integer bills on the finite dial with real tariff contexts, replace the distance penalty by its ceiling. This is a statement about ambiguity from shared summaries. Distinguish from substituting the summary itself.
 
Bstop. With three represented labels and only the two singleton answer sets {0},{1}, no receipt after purchases, arbitrary reusable free observations permitted earlier, if each singleton promise costs zero and each pair costs at most 1, then the triple costs at most 2. Recheck separately from the original lead.


# Locked prediction · C3 and C3q
Test held/public.md under the explicit predictions C3 in statements-v1. At most floor(m/2) disjoint pairs suffice to certify the exact cost by summing their distances, with no reused interval. This number is sharp for separated point masses. Overlapping all at any x gives zero cost.
 
C3q. On the whole interval family with m fixed, N=U−L>0, any nonnegative real sensitivities r,Lip1,Lip2 and s=Lip1+Lip2, the largest price difference in a common pair of Lipschitz tariff contexts among two profiles having identical E_r is
N [ min(m,s) − ceil(r) ]_+ .
Thus even if substituting the summary directly yields a loss, knowing the native quantization may give exact prices. Predict worst absolute estimation error half this quantity, attained with a midpoint rule. The same law with integer tariffs is asserted only for integer sensitivities on the dial grid with real estimators. No lower bound on discovering a general solution is asserted. Check this against the unquantized C2.


# C5 v2 · fixed external bill on bands
This extension by the external reviewer followed the original test. It cannot count as a held-out prediction. For the continuous interval problem C3q with integer endpoints in D=[A,B] and m≥1, fix any single continuous nonnegative external bill T on D. Let r≥0 be real and k=min(m,ceil r). Test whether the largest price difference for two m-band components sharing E_r equals
$$\max_{a\in D\cap\mathbb Z}\left(E_m T(a)-E_k T(a)\right).$$
Ask separately whether the maximum direct substitution loss for replacing F by E_r F is the analogous expression with min(m,r) instead of k. Preserve all attaining examples or smallest attacks. No computability of arbitrary real inputs is intended. No post hoc changes to C3q tests.


# Native judgments v1

These questions fix the meaning of success before any proposed axioms. A claim of recovery must say which judgment it covers. The input to each question consists of the ordinary data described below. An optimal price, a solution table or a verdict cannot be included in the input. The independent analysis question is in public.md.

## Logic and proof

Fix a finite first-order signature with equality, a finite theory T, a finite nonempty structure M presented by its tables and a closed sentence p. Fix a sound classical first-order proof calculus with a decidable proof checker, a finite alphabet and an explicit encoding of proofs. Vary T, M, p and the natural number k. Distinguish the following questions even when M models T.

- Does M satisfy p under the usual semantics?
- Is there a finite checked derivation of p from T? Is there one whose encoded length is at most k?
- For a specified uniform enumeration of proof strings, does the search return a checked derivation? Does it return within t computation steps? Does a proposed decision method halt with the correct yes or no answer on every instance in its stated class?

A proof witnesses derivability. For the bounded question one can ask for the least accepted length, using infinity for no proof. The time to find or rule out a proof is a separate measurement. A countermodel to consequence must satisfy T and refute p. Failure of a timed search alone certifies only the search outcome.

## Computable selection

Fix finite alphabets, sets of mathematical inputs X and outputs Y with partial surjective decoding maps from finite strings, and a specified relation R contained in X times Y. The relation describes validity mathematically. A program has only the named input and its fixed instructions, with no membership oracle unless explicitly included in a separate variant. Include the case of natural numbers with canonical binary names and arithmetically specified R.

- For each x in X does some y satisfy R(x,y)?
- Is there one deterministic Turing machine which halts on every valid name of every x and prints a valid name of an allowed y? No behavior is prescribed on invalid names. When a single function on X is required, demand additionally that names of the same x produce the same decoded y.
- Given a bound t on input name length and a step allowance h, does the specified machine meet that allowance on every valid name of length at most t, including output writing? For a global bound require one machine for every input length. Charge conversions between representations explicitly.

A separate program for each input witnesses no uniformity. A finite trace can show a returned answer, with validity checked separately where possible. A general failure of computable selection need not have a finite decidable test.

## Dynamic control

Supply finite sets of states, controls, observations and modes, a nonempty set of initial state and mode pairs, an observation map, a set of permitted controls at each observation, and a nonempty successor set for each state, mode and permitted control. Supply a safe set S, target G, nonnegative integer transition costs, a horizon H and a budget b. The controller sees its observations and past controls, including the initial observation. Costs and the hidden state are not extra signals. A deterministic policy chooses a permitted control from each reachable observable history where a control is required. An empty permission set at such a history causes failure.

- In the fixed case the adversary chooses an allowed initial pair once. The mode persists. In the changing case it may also replace the mode under a given serial mode relation after each transition and before the next observation. In both cases the adversary chooses any allowed successor. The controller acts before that successor is chosen.
- Does one policy keep every run safe through H and pay at most b in total on each run? Does one policy additionally visit G by H on every run, including possible visits at time zero? Continue checking safety and spending through H after a visit.
- With the horizon removed, can one policy keep every run safe forever? Can it also visit G infinitely often on every run? These last two questions have no spending cap unless a prefix bound is explicitly imposed. Distinguish one infinite policy from separately chosen finite policies.

Vary H and the finite descriptions. For finite obligations ask for the least feasible worst-case spending or infinity. If memory is bounded, specify the number of controller states and the update rule separately. An unsafe trace refutes its policy. Refuting all policies needs a further argument.

## Perceptive Closure and interventions

Take a nonempty finite set W of possible completions, a passive observation map o, a fact f on W, and a finite menu of named interventions with specified outcome maps on W, nonnegative integer charges and permission rules on transcripts. In this finite diagnostic case the completion persists and interventions reveal their recorded outcomes. The input also specifies the terminal actions valid in each completion and the actions authorized at each transcript. For interventions that change the system, require the native post-intervention state and fact explicitly and analyze that case separately.

- Passive identification at an observation means f agrees on every pair of completions giving that observation. For a specified lawful intervention sequence, replace the observation by its full transcript. Compare the same initial fact across the surviving completions.
- A transcript certifies a reported fact value when it is lawfully generated, compatible with at least one completion, and every compatible completion has that value. A documentary certificate additionally requires the specified verifier to accept the supplied evidence. Check the verifier's soundness separately.
- A common action at a reachable transcript must be authorized there and valid for every compatible completion. Identification and permission are distinct judgments.
- Is there one deterministic observation-based policy that, for every initial completion, terminates with the required correct report, certificate or valid authorized action within budget b? Specify which terminal obligation is required. The policy may branch only on the passive observation and prior visible interventions and outcomes. Charge every intervention along its branch. Compare the least feasible worst-case total with the cost of a prescribed sequence, using infinity when no such method exists.

Vary the number of completions, interventions and budgets. This diagnostic scope fixes questions for a finite class. A historical claim still requires correspondence to the original hypotheses, intervention semantics, resource bounds and certificates of the specific result.


# Native targets locked before axioms
Use the problem in ../held/public.md. The external selector chose the data and grading rule, with the parent prescribing the field and a scalar distance interface. Its digest in ../held/lock.txt arrived first. No access to sealed instances. This is a test on undisclosed cases within a known field.
 
Second family. Two independent operators must set one common integer dial 0..N before uncertain demand. Each has a listed finite collection of permissible actions per setting and a nonempty list of possible bills per action. They each pay the actual bill and their own setup. In the basic contract the environment can realize every pair of listed bills, actions are simultaneous and both operators know the model. Minimize worst aggregate payment with hard all-path service. Competing external service can impose any nonnegative tariff whose successive differences are bounded by a named constant. Determine indistinguishability to such customers, threshold for a second tariff, negative certificate and witness costs. Test persistent shared demand separately.
 
Other judgments per the original assignment §4. All languages are fixed before instance data. Proofs use a syntactic checker, computations an input representation, PC an actual permitted intervention on a planted model, and recurrent service a single public policy against supported paths. Do not substitute arbitrary tuple choices for a shared program.


# B and Σ v1 · exact shared decisions
Background B is classical many-sorted set theory with ordinary equality (ZFC suffices). A public setting space X is nonempty. Two local sorts U,V contain all locally well-formed plans including any private certificates, with total public maps p,q to X. Sorts may be empty. Costs a,b are total maps on these sorts to finite nonnegative reals. A relation J on U×V names physically installable pairs. B requires J(u,v) ⇒ p(u)=q(v). c is the nonnegative finite bill on J only (a function with exactly that domain). A solution at t≥0 is an installed pair with c≤t. It is possible to give a table model, but in applications **generate** U,V,prices and installation tests from native moves, local checks and histories. Do not supply an optimized interface profile or decision oracle. A certificate-producing translation must include any required provenance. 

* A1 (pasting). For every u,v, p(u)=q(v) implies J(u,v).
* A2 (accounting). For every u,v in J, c(u,v)=a(u)+b(v).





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



Other claims in the finite reusable test model. Bunit means simulate every integer test by independent unit bits with its parity. Bearly is the maximum over subsets of size at most k for the tuple construction. Bsignal compares the sup ratio of costs under two initial compatible-message families with the max min number of sets of the denominator family covering a numerator message's kth power by powers. Bproduct claims the asymptotic per-copy cost ratio for rectangular powers is the max fractional cover value. Bperm tests the cover condition on upward budget sets and static permission sets with Minkowski sums and permission unions. Bcolor minimum menus selecting by promise = chromatic number of hypergraph of finite entries joined with any strictly cheaper violating covering list; BRamsey apply to k=2 unit pairs, triples costing 4. Bstrategy: arbitrarily large conflicts of strategies despite pairwise output conflict parameter. A: all clopen partial commitments over a countable product finite discrete compact space. Is a closed admissible set equivalent to finite character of impossibility after arbitrary commitments? integer budgets and closed sublevels. AU unique strict-jump finite supports for monotone price equal supremum over finite subsets. AE negative closed choice vs diagonal. C5p input p ordered continuous rational affine pieces with integer ambient/band endpoints, rational rates. Ask O(p) rational ops incl floors to compute extrema. Failure rows test proposals from column 2.