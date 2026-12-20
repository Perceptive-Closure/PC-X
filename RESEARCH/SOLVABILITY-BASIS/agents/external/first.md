# External review, blind pass

Inputs restricted to results/extra-v1.md, basis/language-v1.md and results/statements-v1.md. No proof or prior-work files consulted in this pass.

## AE2

Under the ordinary interpretation of a total bound on promised specifications, both obstructions hold even with price equal to the first bit. Given a machine, number time steps from 1. Requirement i simulates i steps. Unless it detects the first halt at t with t ≤ i ≤ 2t, return true. Otherwise, conditional on first bit zero, the t+1 requirements in order demand

    y1=1, y1⇒y2, ..., y(t−1)⇒yt, yt=0

on the next t bits. Each test uses a finite prefix computed on demand. A finite list with literals is priced by finite enumeration, assigning infinity to inconsistent literals. At a halt, all t+1 active requirements together force first bit 1. Deleting the kth demand permits a zero-price solution with the first k−1 y bits one and the remainder zero. Thus the minimum failing size is exactly t+1 at a halt. With no halt there is no failure and the unique optimal bit is zero. A bound computed even on nonhalting instances would bound the simulation needed to decide halting. Returning the optimal bit would decide halting directly.

Qualification. A procedure allowed to diverge on instances without failure can enumerate finite lists until one fails if their prices are uniformly computable. Its output cardinality is already an upper bound. Require totality on both types of promised input. Extra literals are for finite tests only. Introducing literals when measuring failure would destroy the construction.

## C2f

Write P(f)=min(f+T). For equal summaries choose z minimizing f+T and x realizing E_r k(z) for the other component k. Then k(x)+r d(x,z) ≤ f(z). Hence P(k)−P(f) ≤ T(x)−T(z)−r d(x,z). Integral bills make f(z)−k(x) an integer, giving the ceiling in this bound. Exchange components for the opposite direction.

For a maximizing pair x,z take k supported at x at cost 0. Add z at cost r d(x,z) to make f, rounding up for the integer version. The triangle inequality leaves the envelope unchanged everywhere. The price difference attains the claimed maximum, which is nonnegative by the diagonal. A coincident pair needs only one point. Compactness and continuity give a maximizing pair in the real case. Both profiles are lower semicontinuous. If all settings must be feasible, use the same sufficiently high constant away from the indicated points. The rounded construction applies to unrestricted integer bills, without any assertion about more constrained native profiles.

Substitution can be worse. On two settings at distance 1, use r=1/2 and tariffs 1,0. With k supported at the first at cost zero, the substituted price is 1/2 against true price 1. The integer ambiguity formula gives zero.

## Bstop

Conditional pass. The statement lock omits the detailed purchase protocol. Assume earlier free observations can be pooled and replayed, purchases on one case are reusable or jointly executable at additive upper cost, and solvers can be run off-promise with a budget cap and harmless fallback. No final label receipt is used.

Pool the three free singleton solvers on the same case. For each transcript each possible label now prescribes a definite bit. Discard impossible labels, or impute an arbitrary bit for undefined off-promise outputs. A unanimous cell stops. Otherwise choose a minority label A and run the pair solvers A,B and A,C against the same case at total cost at most 2. Return the minority bit exactly when both return it. For A both are correct. For either majority label its own pair vetoes the minority bit. For a cell with only two possibilities one pair suffices. In a finite decision tree an undefined off-promise branch can be filled or truncated harmlessly, provided queries are legal there.

The substantive risk is the word “purchases”. Bare B has no replay axiom. For example, on three cases A,B,C of bits 0,1,1 with no free information allow two tests “is B?” and “is C?” but disable all further tests after the first. Singleton and pair costs meet the bounds. The triple is impossible. This objection applies only to an interpretation permitting exclusive actions, and needs checking against the native definition.