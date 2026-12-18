# T36 R · exact universal reset cutoff

Parent supplement. The T36 search worker observed that the outer iteration in P3 need only range over possible post-reset states. The matching bounded-alphabet example below is a separate parent construction. Credit and prior connections are recorded below. The original coarser bound stands.

## Theorem R

Fix the total n-state arena, perfect public recall, hard safety, hidden pulses and move structure of [the question](RESET-QUESTION.md) and P2–P3. A reset closes the current obligation to produce **at least one pulse on every still compatible path** since its start. A policy passes the finite test k if it keeps every prefix safe through its kth reset and forces that reset after a finite number of transitions on every path. Passing zero resets requires a safe initial state only. For a class with at most n physical states, arbitrary finite actions and public observations, the least nonnegative k that implies existence of a policy for safety and perpetual repeated work is
\[
                         D=2^n-1.
\]
Already n actions, one fixed observed symbol and no failures of safety force this cutoff. This is not a claim that merely observing D pulses on actual episodes suffices, or that the successful finite policy itself must work forever.

## R.a · upper bound

Let $\Delta$ be the legal safe reset states $(B,B)$, with nonempty B, so $|\Delta|\le D$. Include all genuine state and time monitors in the count n. Set $Z_0=\Delta$. From $Z_j$ compute the one-reset attractor on the **full** set of live pairs $(B,O)$ with $\varnothing\ne O\subseteq B$. Start from empty. Add a pair if one safe command has total support, every reset successor belongs to $Z_j$, and every nonreset successor is already in the attractor. Set $Z_{j+1}$ to its intersection with $\Delta$. When a reset can coincide with a violation, reject the command before testing membership.

Each entry rank forces a reset into $Z_j$ by decreasing rank on nonreset edges. Conversely, the finitely branching tree avoiding this first reset under a successful rule must have finite height. Otherwise some infinite path avoids it. Induction from its bottom proves inclusion. A strategy after reset depends only on public history and a sufficient pair. Restricting an existing suffix or pasting a new one is sound because the complete finite Markov state, possible prefixes and reset obligations suffice. Thus $Z_j$ is exactly the set of diagonal states forcing j resets. Monotonicity gives a decreasing chain, either stable before D or empty at D. In both cases $Z_D=Z_{D+1}$. Repeat the resulting rank strategy after each reset. The inner ranks may still range over $3^n-2^n$ pairs and that larger bound still controls the time to the next reset. Perpetual safety and progress follow. Conversely a pathwise recurring winner produces infinitely many resets on every public history by P3's finite-branching argument. Hence it passes every finite test. Recompute the iterations on the supplied finite rows to verify either answer.

## R.b · matching lower bound on all words

Let the actual state be $s\in\{0,\dots,n-1\}$, initially 0. At each slot issue $i\in\{0,\dots,n-1\}$. All actions are legal. The fixed installation has the following total table, no observation except the constant letter, and an adversarial choice within each row.

* If $s=i$, emit no pulse and permit any next state.
* If $s\ne i$, complete one real unit and go to i, with the additional option of staying at s when $s>i$.

Backlog is permanent. There are no other charges or effects. At a diagonal pair, if i belongs to B then B and the propagated non-delivery set both become the whole state space. There is **no** reset on that edge. From this whole-space pair every future action repeats the obstruction. Equivalently, against a fixed public word, a compatible state can equal every subsequent command, producing no further pulse. The adversary can be completed causally for the fixed policy by choosing one such path in advance. No lookahead channel is being granted.

If i is absent from B, every transition delivers and the new pair is diagonal with belief
\[
             \{i\}\ \cup\ \{s\in B:s>i\}.
\]
Its binary value $\sum_{s\in B}2^s$ increases by $2^i-\sum_{s<i,s\in B}2^s\ge1$. The initial value is one and the largest value is D. Thus **every** rule can force at most $D-1$ resets. Always choosing the least absent i makes the increment precisely one, achieving this bound before stalling. The case n=1 has no possible reset. At n=3 the commands 1,0,2,0,1,0 take the masks through 1,2,3,4,5,6,7, with every dispatch delivering and the following attempt losing guaranteed progress. Randomization with correctness on every supported path cannot improve this construction. This is a sharp decision threshold, not a lower bound on all memory representations.

## R.c · attribution and limits

The upper bound restricts the standard breakpoint/Büchi calculation to its reset endpoints. Andrew Ryzhikov's [On shortest products for nonnegative matrix mortality, Theorem 4, PDF p. 4](https://arxiv.org/pdf/2405.19622#page=4), preprint 30 May 2024, v4 15 June 2025, constructs a binary subset countdown on n letters. Complement the masks and reverse the state indices to recover our unit increments along the optimizing path after its first move. His lower bound excludes **fast** emptying and allows moves that restart the counter. The present requirement excludes **all** infinite successful words. A restart could instead help the controller. Here a previously occupied index irreversibly loses the ability to force progress, all other choices advance the counter, and every physical row stays total and safe. A different objective and off-path analysis are needed. This is close prior work. Priority for the sharp reset test is unresolved. See [search dossier](prior/NOVELTY.md).

The counter uses repeated uncertain transitions of one fixed installation. It does not reselect a fixed hidden type on each row. It applies to the finite fully expanded arena, with no fixed bound on the number of bits used to describe that arena. In particular it does not transfer to the narrower class of deterministic stationary hidden types by implication.

**Closer reduction (before the independent check).** The novelty search identified the exact underlying word problem in Guy Even and Shakhar Smorodinsky, [Hitting sets online and unique-max coloring, Discrete Applied Mathematics 178 (2014), p. 74, Definition 4 and Proposition 5](https://www.cs.bgu.ac.il/~shakhar/my_papers/discrete-appl-math-final.pdf#page=4). Prepend a zero to a string of successful commands. Until the first failure, B consists of precisely the letters not followed by a larger letter anywhere to their right. Appending i is legal for another guaranteed round exactly when every prior occurrence of i has a larger intervening letter. This is path vertex ranking. The highest label occurs at most once and splits into two smaller ranked paths, giving the familiar maximum length D. A recursive maximum path starts with zero. Subtract that initial symbol to obtain the extremal finite success count. Consequently the word bound itself is established combinatorics, and the remaining claim concerns its realization in the reset game. Treat this as an application pending evidence for a stronger novelty claim.
