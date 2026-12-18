## 7. Proof and falsification protocol

For every original conjecture and every repaired statement, produce the following.

1. **Formal statement.** Define primitive objects, admissible instances, all quantifiers, dependencies, success and failure events, stop rules, cost order, finite encodings and computability claims. Give one inhabited example with a nonconstant decision and meaningful work.
2. **Proof attempt.** Write each inference, induction, coupling, compactness or minimax step and check its side conditions. Separate sufficiency, necessity, attainability and efficiency. Use exact arithmetic where applicable. Report dependence on expanded versus succinct size and numerical magnitudes. Give an independent verifier for each constructive certificate where possible.
3. **Blind attack.** Search analytic countermodels first, then enumerate small complete instances, use model checking or constraint solvers and minimize failures. Preserve exact input, policy, observed transcript, adversary information, outcome, cost, violated conclusion and runnable replay. Distinguish a counterexample satisfying all hypotheses from an example demonstrating why a removed hypothesis matters.
4. **Proof audit.** Reviewers must try to invalidate the hardest step and identify the first unsupported line. Authors respond to every material objection by proof, repair, withdrawal or explicit open status. Record changed quantifiers and downstream consequences. Reopen dependent reviews when premises change. Never silently replace v0.
5. **Check levels.** Distinguish paper proof, independently reconstructed argument, exhaustive finite verification, solver evidence, statistical evidence and machine-checked proof. For a suitable finite core, try formalizing the most consequential inference in an available proof assistant. Record dependencies, trust base, kernel logs and any axioms or holes. A checked finite instance is not a general proof. Lack of a proof assistant must not block unrelated work.

Mandatory adversarial tests include these quantifier swaps and failure modes.

- For every world there exists a policy versus one observable policy for every world.
- Every opposing pair has a distinguishing query versus one legal decision tree distinguishing the target.
- Every chosen horizon is solvable versus one policy solving every horizon or every eligible request.
- A common hidden installation throughout a run versus arbitrary independent row changes or hidden resets.
- All supported paths versus probability one, especially over infinite horizons. Positive support identifies possible failure, not its rate.
- One-way sound abstraction versus exact preservation of optima and impossibility. Test both missing concrete actions and spurious abstract outcomes.
- A favorable finite trace versus complete lawful observation laws. An alarm versus independently measured physical harm.
- Terminal success by inactivity, zero approval, a vacant goal, excluding all genuinely difficult worlds or charging different budgets to competitors.

### Four regression cases to derive independently

Use these as falsifiable checks of the common definitions. Do not assume that the expected answers transfer when the interface changes.

1. With n indistinguishable installations and n mutually exclusive actions, exactly one action succeeds in each installation and refusal earns no work. Derive the best randomized worst-world success rate. Test the effect of an independently authenticated distinguishing observation.
2. In the T29.b obstruction, installation i forbids only action i. Compare the full family against every proper nonempty subfamily. Explain why a test that searches only opposite-label pairs misses this obstruction.
3. In the one-read service of D.12–D.14, derive the approval tradeoff, compare selective and whole-attempt risk and verify the direction of every implication. Then identify which change in U.G3 overcomes this obstruction.
4. Test a two-unit job with service bit g, route k among N and archive configuration z among M, N and M at least two. Intake costs one work unit. Only a correct route command can finish affordably, costs one more unit and requires g = 1. An archive option depends on z but costs three work units. Before acting, permit only a unit-price g read and unit-price point tests on k or z. No free availability signal or trial execution. Compare the hard worst paid price of the intrinsic verdict, delivering correct service or a justified negative verdict, and exact identity. Repeat with a compulsory intake receipt revealing k. Verify or refute the candidate prices (1, N, N + M - 1) and (1, 1, N + M - 1) with identity measured before service. This is a derived test case outside the accepted manuscript.

These checks belong to the relevant EXP-X18–X28 packages and inherit their runner and replay assignments.
