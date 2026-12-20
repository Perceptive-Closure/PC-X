# A basis for constrained solvability

*Foundational proposal for PC-X · 20 December 2026 · For independent review*

## The question

When does knowledge of the small parts of a problem determine whether one solution exists, what it costs, and which choices can still be made? This note proposes a common language for those three questions. The results below are elementary deductions in a specified model. No priority claim or change to the PC-X theorem register is intended.

## 1. What a problem must specify

Fix the possible instances, their representations, the evidence a solver can obtain, and the operations it is allowed to perform. Specify the class of solvers, the resource account, and what constitutes a successful outcome. A resource limit may restrict the solver itself, the work it does on each instance, or both. Fix all these conventions before varying the demands.

| Domain | One candidate solution | What a demand can require |
| --- | --- | --- |
| Logic | A proof or a program producing proofs | The designated checker accepts a derivation from the stated axioms |
| Computation | One algorithm using the given input representation | A correct output on an instance, within a time or space bound |
| Construction | A witness or a rule choosing witnesses from given data | A specified equation, inequality or structural condition holds |
| Control | One policy using only the information available at each decision | Every allowed run achieves the required outcome without violating a guard |

Derivability, truth in a structure, computability and physical success remain distinct. The table describes how to ask a common question about them. A valid translation must preserve the original quantifiers, available evidence and resource charges.

## 2. The basis and its coordinates

Encode a candidate by a sequence of choices $s=(s_i)$ in a product $P=\prod_i A_i$ with countably many nonempty finite alphabets. Choices can describe a proof string with padding, a program, a proposed mathematical object or the action at each possible public history. This representation is a hypothesis. For example, encoding a program by a stream does not make termination finitely checkable.

Let $D$ be a set of individual demands. For each nonnegative integer budget $b$, specify the admissible candidates $P_b\subseteq P$ and the candidates $C_{d,b}\subseteq P_b$ meeting each demand $d$. Assume these sets grow with the budget. In addition to demands allow commitments $[i=a]$ that fix a choice. Write $U$ for the union of the two types of requirements. A single candidate must meet every member of $S\subseteq U$ at the same budget.

Let $K(S)$ be its least feasible budget, with infinity for impossibility. The empty-set price $c_0=K(\varnothing)$ retains setup costs. Monotonicity follows from using the same solution on a smaller set. For each finite nonempty $F$ keep the pair $(F,K(F))$ exactly when

$$
K(F)>\max_{G\subsetneq F} K(G).
$$

Call the set of retained pairs $J$. It records every strict increase, including a jump to impossibility. The entries have fixed meaning across tasks once the vocabulary and accounting are chosen.

## 3. Exact representation and its boundary

**Proposition.** The following statements are equivalent in this encoding.

1. For all budgets, $P_b$ and every $C_{d,b}$ are closed in the product topology. In elementary terms, when a specific candidate fails admission or a single demand, finitely many of its choices already exclude every candidate agreeing there from the corresponding set.
2. For every budget and every collection of demands and commitments, infeasibility at that budget is witnessed by a finite subcollection.
3. For every $S\subseteq U$ the price is given by

$$
K(S)=\sup\bigl(\{c_0\}\cup\{w:(F,w)\in J,\ F\subseteq S\}\bigr).
$$

**Proof.** For 1 to 2, the product of finite discrete alphabets is compact. Each commitment is closed. The joint solution set at budget $b$ is the intersection of $P_b$, the relevant single-demand sets and the commitment sets. An empty intersection of these closed sets has a finite empty subintersection. This includes the case of an empty $P_b$.

For 2 to 3, monotonicity gives one inequality. If $K(S)>b$, condition 2 supplies a finite $F\subseteq S$ with $K(F)>b$. Repeatedly remove an element whenever the price stays unchanged. The result either has the empty-set price or is a retained pair of price greater than $b$. This proves equality even when $K(S)$ is infinite. Conversely, a supremum greater than $b$ has some term greater than $b$, proving 3 to 2.

For 2 to 1, take a candidate $s$ outside $C_{d,b}$. Demand $d$ together with all commitments specifying $s$ is infeasible at $b$. A finite subcollection remains infeasible. Its finitely many commitments describe a neighborhood of $s$ disjoint from $C_{d,b}$. Omit $d$ for the same proof about $P_b$. The converse needs the ability to ask about partial choices. Without it, ordinary demand costs can hide a nonclosed solver class.

**Uniqueness.** In this particular representation an entry $(F,w)$ contributes $w$ to every superset of $F$ and nothing elsewhere. At a strict jump $F$, all contributions indexed by proper subsets are bounded by their largest price, which is strictly smaller than $K(F)$. Any exact representation by finite subsets with one weight per subset must include $F$ with weight $K(F)$. Every other entry is redundant. Thus $J$ is the unique irredundant basis for this rule, up to the baseline. The same cost table can have many physical implementations.

## 4. What the basis buys

**Construction with additional information.** To recover a candidate at a feasible budget, enumerate its coordinates and retain a choice only when the demands and commitments made so far still fit the budget. At least one extension always exists. Condition 2 ensures the limit meets every demand. This is an effective procedure when the representations support the steps and an effective test decides extendibility for the supplied demands. Compactness alone supplies no such algorithm.

**Comparison.** If system A has this representation, then $K_A(S)\le K_B(S)$ for every $S$ in a common requirement language exactly when the inequality holds at the baseline and on the supports in $J_A$. Apply the formula for A and monotonicity for B. This compares least prices. It does not compile an actual B-solver into an A-solver.

**Finite description bound.** Suppose at budget $b$ there are at most $m$ admissible candidate descriptions. If a demand collection is infeasible, choose one failed requirement per candidate. At most $m$ requirements suffice to witness the failure. The bound is sharp for $m$ candidates and $m$ requirements, each excluding a different candidate. With binary descriptions of length at most $b$, there are at most $2^{b+1}-1$ strings including the empty one. A size bound on a witness gives no time bound on finding or verifying it.

**Why the answer space alone is insufficient.** There are $n$ possible case labels and one unknown bit. Query $i$ returns the bit when the actual label is $i$, and zero otherwise. It costs one. Demand $d_i$ requires the correct bit in both worlds of label $i$. For any set of labels $S$ the price is $|S|$. Querying all its indices suffices. On the all-zero branch, skipping any required index would leave both bit values possible there. Thus at budget $n-1$ all proper subsets are feasible, although the full collection is impossible. Binary final answers allow minimal conflicts of unbounded size among strategies. This separates the present basis from the Helly number of terminal answers in the earlier cost model.

## 5. The obstruction to an unrestricted theory

Consider the admissible class of all total computable binary functions, without a common program-length bound. Enumerate all programs $M_e$. For every index $e$ and time $t$, impose a requirement that if $M_e(e)$ returns a bit within $t$ steps, then the chosen function must give the opposite bit at $e$.

Every finite collection can be satisfied by a finite lookup table, since the triggered requirements at one index never conflict. If a single total computable function satisfied them all, it would have an index $j$. Its own run on $j$ halts with a bit in some finite time. The corresponding requirement forces that bit to differ from itself. An unrestricted mathematical function can meet every requirement by choosing the opposite bit wherever the run eventually returns a bit and zero elsewhere.

Hence a basis made solely of finite infeasible subcollections cannot cover all computable-solvability questions. This example also shows why one must specify whether program size is charged. Moving to bounded descriptions changes which finite tests can be passed at a common budget.

## 6. Research target

The representation uses compactness and monotonicity. The substantive next target is to derive the basis directly from an explicit problem description, with bounds on obstruction size and the cost of extracting a solution. A useful cross-domain result would preserve information, authority, representation and costs through translations, including an explicit account of when an infinite solution can be selected effectively. A general test must distinguish the lookup-table example from a class of finitely bounded implementations.

Original PC supplies resource interventions. PC-X T04–T14 treats evidence and its price, T28–T30 and T31–T40 treat common policies and their constraints. T36's finite-horizon distinction is especially relevant to compactness. Statistical guarantees require their own demands and an independent check of closedness.

**Primary references and comparison points**

- [PC-X manuscript, appendices A–G](https://github.com/Perceptive-Closure/PC-X/blob/0b181f24e637a0905a6f993cd1bfc48ba6de45da/PAPER/PC-X-FULL-PAPER.pdf) and [T31–T40 synthesis](https://github.com/Perceptive-Closure/PC-X/blob/4e2d47f/RESEARCH/T31-T40/SYNTHESIS.md).
- [Brattka, de Brecht and Pauly, Closed Choice and a Uniform Low Basis Theorem](https://arxiv.org/abs/1002.2800). Effective selection from nonempty closed sets and the distinction between existence and computability.
- [Brattka, Le Roux, Miller and Pauly, Connected Choice and the Brouwer Fixed Point Theorem](https://arxiv.org/abs/1206.4809). See Fact 2.6 for the computational relationship between closed choice on Cantor space and weak König's lemma.
- [Brattka and Gherardi, Weihrauch Degrees, Omniscience Principles and Weak Computability](https://arxiv.org/abs/0905.4679). A precedent for comparing uniform problem solving on represented spaces.
