# Held-out challenge

2026-12-21 10:28:54 UTC

## Native problem

For arbitrary n >= 1 and m >= 2, take m explicitly listed strict complete preference profiles on the same two labelled sides of n agents each. Both sides may vary. Each possible cross-side pair has a signed binary integer cost independent of the profile. Choose one perfect matching of minimum total cost among those stable in every profile, or report infeasibility. An unmatched pair blocks if both agents strictly prefer each other to their assigned partners in the same profile. Stability excludes every such blocker.

## Parameter and pass condition

For each profile i let E_i contain the pairs occurring in at least one stable matching of i considered alone. Set E equal to their intersection. Define k to be the minimum cardinality of D contained in E such that, for every agent, its orders induced on its incident partners from E minus D are identical across all m profiles. This is a parameter of the input. Neither D nor k nor the E_i are given. Removing pairs in this definition changes no actual preferences, assignments or blocking rights.

Give a uniform, deterministic exact algorithm with proof and worst-case time 2^k times a polynomial in the total input bit length, including preprocessing. Recover a minimizer whenever feasible. Demonstrate strict scope with an infinite feasible family at bounded k where unboundedly many agents on each side change rankings, and the number of jointly stable matchings grows exponentially in n. Identify which part of the result goes beyond the comparisons below. No claim of priority is implied.

## Falsification

One instance with an incorrect optimum, an invalid matching, or a false infeasibility report refutes correctness. Every blocker must be checked in the original lists, including pairs outside E and in D. Witnesses from different profiles cannot be mixed into a block. An exponent of the input length depending on k, another unbounded structural parameter in the exponential, a free preprocessing oracle, or pseudo-polynomial cost dependence fails the time target. Merely testing a supplied matching fails. Small-instance exhaustive comparisons against all bijections may falsify the result but cannot establish it.

## Comparisons frozen before release

- Chen, Niedermeier and Skowron, [Stable Marriage with Multi-Modal Preferences](https://arxiv.org/pdf/1801.02693), Theorem 4.2 and discussion after Proposition 5.1. Even deciding existence with two complete layers required simultaneously is NP-hard. This is the unrestricted decision baseline.
- Miyazaki and Okamoto, [Jointly Stable Matchings](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ISAAC.2017.56), ISAAC 2017. Linear-time solvability when one side has identical lists throughout. Their separate bounded-list hardness allows incomplete lists.
- Gangam, Mai, Raju and Vazirani, [Robust Stable Matchings](https://arxiv.org/pdf/2601.07959), Table 1 and Section 4.5, Algorithm 7. For two profiles they describe partner enumeration for changed agents with time O(n^(p+q+2)) for p and q changed agents on the two sides. Theorem 27's opening type label differs from the table and proof. The comparison here is to the algorithm itself. This paper also gives polynomial cases including one changed worker and arbitrary firm changes. The requested bound uses a different parameter and does not purport to dominate all these cases.
- Gusfield, [Three Fast Algorithms for Four Problems in Stable Marriage](https://epubs.siam.org/doi/abs/10.1137/0216010), 1987, gives quadratic-time extraction of all stable pairs in a single profile. Computing those sets alone is established work.

These are verified comparison points, not an exhaustive priority search. A prior theorem giving the same parameter, guarantee and scope would defeat a novelty claim even if the algorithm were correct.