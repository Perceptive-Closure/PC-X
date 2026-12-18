# Finite arithmetic check for R4.4

Run from this directory with Lean 4.21.0.

~~~text
lean +leanprover/lean4:v4.21.0 Rounds.lean
~~~

The finite counting alternative to Jensen makes the exact lower bound particularly short. Let N be the number of complete assignments. Each deterministic strategy partitions the assignments at a batch into transcript classes of sizes n. Keep an empty batch after an early stop. At a class, discard repeated vertices for purposes of hits. Conditional on previously read coordinates, other coordinates are uniform independent. The proof of the cylinder statement is in [R4.4](../theorems/T40/ROUND-PROOF.md). For distinct new queries at residual depth j, let h count input and on-path query pairs, and c count all input and charged query pairs at that depth. Each possible vertex is on-path for n / q^j of these inputs. Distinct vertices at that residual depth cannot both be on the path. Thus h ≤ n and $h q^j\le c$. Repeats and impossible queries can add cost with no hits.

Set $Q=q^a$. For $j\ge a$ one has $hQ\le c$. For $j<a$ use $h(Q-q^j)\le n(Q-q^j)$ as well. This credits a premium at each of the a early levels, inserting zero-count layers for any missing level. Sum within a transcript to obtain
\[
 Q\cdot\mathrm{hits}+S_q(a)n\le\mathrm{cost}+aQn .
\]
In the Lean encoding, Row.deep adds arbitrary layers satisfying the first bound and Row.upper charges the consecutive early layers from zero. Ledger.add concatenates transcript classes. Over r batches the class sizes sum to rN. Exact delivery at every possible receipt forces $(ra+b)N$ actual first hits by R4.3. Subtracting the common term leaves total charge at least $(r S_q(a)+b q^a)N$. Dividing by N gives the expected bound. A larger worst charge is unavoidable as well.

The kernel checks the inequality from the supplied incidence premises for unbounded natural parameters. It does not mechanize the passage from a physical service to a tree, conditional uniformity, the required-hit count or the upper-bound strategy. The logs report the axioms. No additional axioms or proof holes are used.
