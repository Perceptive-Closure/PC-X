# T33 · Least assumptions and prices

**Decision.** Both v0 assertions fail, even with authentic, freely composable binary checks. V1 below separates the finite characterization from a special formula for pure observations. This is a paper argument under G0.

## C1 · One countermodel to both assertions

A sealed dispatch unit has exactly one connected receiver $k\in\{1,2,3,4\}$. All starts look identical. One final routing command must deliver one parcel to that receiver. A wrong route loses the parcel, refusal earns nothing and completion is absorbing. No trials. Before dispatch, buy any of five once-only, exact wiring checks at unit price. Check $p_i$ reports $[k=i]$ and $g$ reports $[k\le2]$. Reserve five inspection slots (pad with idle) and one unit-work dispatch slot. Price cap five, work cap one, all other charges zero. Any model messages, including silence and lies, are ignored and convey no guaranteed information. No other influence is available.

1. At actual $k$, buying $p_k$ yields yes and suffices. Zero checks leave four incompatible commands. Every realized minimum is **1**.
2. Ask $g$, then $p_1$ on yes or $p_3$ on no. Each answer pair identifies the route. One binary question leaves a collision, so adaptive worst price is **2**.
3. Any two checks include a point test. Its no branch leaves three routes for one bit. Three distinct point tests suffice. With $g$ one needs and suffices to test a point in each half. Thus fixed price is **3**. The four point triples and four such mixed triples are exactly the minimal fixed suites. Their intersection is empty and insufficient.

Each collision supplies two fixed installations with identical observed replies and silence. The common dispatch fails on at least one. Worst-supported randomization cannot rescue a losing coin branch. These are acquisition prices under identical service obligations.

## V1.1 · Any finite typed catalog

**D1.** Order admissible packages by componentwise inclusion in disjoint finite lists $(M,F,S)$. An M clause restricts allowed causal behavior, including commitments across calls. An F clause states a physical fact about jointly possible starts or supplies independently authenticated observations, possibly correlated. An S item installs a separately enforced mechanism with explicit transitions, failure modes, costs and rights. Distinguish conditional promises from independently substantiated ones. Unverified restrictions buy no unconditional guarantee. Require external meanings fixed before synthesis, consistent evidence, inhabited behavior at every required history and stipulated service reference cases preserved. Never infer model compliance from its own assertion. List incompatible combinations and installation order effects explicitly.

**D2.** For each package and protocol require one observable supervisor meeting H1–H5 against every compatible start, causal behavior and supported path. Retain prefix guards, all resource caps, actual timely service and safe continuation. Minimize a nonnegative integer acquisition/enforcement charge, including setup and monitoring, by worst path. Track work and other costs separately. Failure costs infinity. Fix any realized report externally when asking the conditional certificate question below. Compare packages only for the same required population, evidence standard and contract, disclosing any conditional scope.

**P1.** Expand each finite G0 game and enumerate complete public decision tables respecting protocol constraints. Fixed checks commit to one executable list in advance. Adaptive checks and stopping use only public histories. For each table propagate every compatible full prefix, branching over all lawful hidden successors. Inductively every retained prefix is realizable by its recorded commitments and visited causal moves, and every actual move is included. Thus a bad prefix, unfinished deadline or invalid tail defeats that table. Otherwise take its maximum charge. Minimum over tables attains the finite optimum whenever feasible. Deterministic tables suffice by fixing supported coins. Take the minimum across eligible packages chosen before hidden realization. For invasive checks specify the actual admissible audit trace and residual prefix set before pricing a realized certificate. A joint tuple of counterfactual replies may not exist.

**P2.** For each criterion retain the sufficient packages $W$ (optionally below a price cap). Delete those strictly containing another winner. The survivors form an antichain. Finite strict descent puts a survivor below every winner, so a least exists iff exactly one survives, equivalently $W\ne\varnothing$ and its intersection wins. No winner means no least. For a guarantee tested on one realized tuple, apply this separately per tuple.

**P3.** On the admissible domain, containing a minimal winner characterizes winning exactly for upward-closed $W$. Necessity follows from upward closure of containment, sufficiency from descent. Equivalently in this case hit the complements in the catalog of every maximal admissible loser. A loser extends to one, and no winner lies below one. This yields a monotone hitting description even on a restricted domain, retaining admissibility as a separate test. Optional capabilities that can be ignored without penalty and genuine restrictions preserving all survivor rows give monotonicity by replaying the old policy. Mandatory extra setup consuming the only work slot breaks it. Monotone package prices allow minimization on minima. Otherwise a faster installed sensor can cut an existing winning price from five to one, so inspect supersets too.

## V1.2 · Exact pure-check prices

**D3.** Fix a package's base game and nonempty finite joint world list $U$. Use a menu $Q$ of deterministic authentic reads with nonnegative additive prices $c_q$. All subsets run safely in any order in a reserved phase, preserving operational time, resources, law, rights and subsequent menu. Only read answers carry information. The optimized price here consists solely of fixed overhead and actual reads. Use a price cap covering the full suite, then compare optima to smaller limits. Overhead and operational caps stay unchanged. A nonempty cell is ready iff one operational policy from a fixed domain serves all its worlds. Compile any invariant original guard into that domain. All other obligations are worldwise and unchanged under restriction. No independent-coordinate assumption.

**P4.** Restricting a winning policy to fewer worlds preserves readiness. Hence failure equals containing an inclusion-minimal nonempty unready group $L$. Enumerate these groups by P1. For fixed suite $J$, every attainable report cell is ready iff $J$ hits each

$$E_L=\{q:q\text{ varies on }L\}.$$

Indeed an unhit group gives one common report, and any failing cell contains an unhit group. For a realized full tuple $r$ from $U$, test only the cell agreeing on $J$. Replace each edge by

$$E_L(r)=\{q:\exists u\in L,\ q(u)\ne r_q\}.$$

Exactly the groups missing every selected disagreement survive intact. Thus the two read minima $C_{\rm fix},R(r)$ are weighted transversal costs. Empty edge means impossibility, no edges costs zero. Realized selection prices evidence after the fact and grants no foresight.

**P5.** Set $V(B)=0$ on ready cells. Else use

$$V(B)=\min_{q\text{ splitting }B}\left(c_q+\max_{a:B_a\ne\varnothing}V(B_a)\right),\qquad B_a=B\cap q^{-1}(a).$$

Empty minimum is infinity. Constant reads can be simulated and skipped. Previously asked reads are constant. Each split strictly decreases cardinality. Any valid tree pays its first check and must solve every attainable child. Conversely glue minimizing child trees by observed answer, proving attainment by induction whenever finite. Every path certifies its own report cell because agreeing worlds induce that same path. Fixed suites are trees. Therefore $\max_r R(r)\le V(U)\le C_{\rm fix}$. For any protocol add common setup price once. Enumerating allowed submenus also gives all minimal adaptive menus.

## Stress tests and dependencies

**A1.** Two receivers, all four hidden pairs of bits $k,b$, internal wire $k\oplus b$. M promises faithful wire reporting, F certifies $b=0$, S independently reads $k$. One report phase then dispatch as in C1. Exactly $\{M,F\}$ and $\{S\}$ are minimal. With S use its answer. Absent S, M plus F reveals $k$. Without F opposite routes can produce the same wire, without M both can return silence. Both routes remain possible under F. At unit charge per clause the least price is one with S and two conditionally without. A model saying “certified” in both worlds proves nothing. “A winning policy exists” merely restates the goal. Contradictory wiring facts have no witness.

**A2.** With no reads, suppose any enabled route delivers, and installation $i$ disables only route $i$ among three. Every pair can use the third route. Each common command fails somewhere. Thus pair tests miss higher-order blockers. Correlated bits restricted to $00,11$ need one bit read for identity. Their Cartesian hull needs two. Two mutually incompatible bit checks on four binary addresses separate every pair individually but cannot identify all routes. A license light always green when authorized and green with probability $1/100$ otherwise still leaves a forbidden green path. Filtering it cannot grant permission. A device that reports the route then disconnects it also defeats pure-read reasoning.

**A3.** Splitting a two-bit identity read into two unit reads doubles the required item count even at unchanged total price two. Renaming by an order isomorphism preserving and reflecting sufficiency preserves minimality. Simulating every winning protocol in both directions at no greater cost proves price equality by opposite inequalities. No intrinsic scalar trust follows.

**V.** Author check by enumeration of all 32 C1 projections and P5 on all 15 nonempty route subsets gave 14 sufficient suites, eight minimal, and values $0,1,2,2$ for subset sizes one through four. Replay by grouping equal answer rows, accepting only singleton groups, then computing P5 by size. Generally verify by exhaustive table replay and rejection of cheaper alternatives. With $n$ worlds and $m$ checks, P4 scans at most $2^n$ groups and $2^m$ suites per tuple. P5 uses at most $2^n-1$ cells. P1 may enumerate $a^h$ tables for $h$ expanded decision histories and at most $a$ choices each. Use exact binary sums. No polynomial succinct bound.

Pinned PAPER appendices B.4–14 and B.29 motivate exact disagreement, correlated support, blockers and exhaustive separation. Each failed cover adds a fresh missed edge, so exact cheapest-cover iteration terminates within $2^m$ additions and a passing optimum matches its relaxation lower bound. D.2, G02.2 and A.G2 motivate realized groups and fixed guards. We use finite descent directly, importing no convex bound, fragment composition or probabilistic permission. H6 physical correspondence remains unverified. No H7 performance or H8 infinite claim.
