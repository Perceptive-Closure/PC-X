## 5. Freeze the meaning of the goal before proving it

Define an installation C, initial information set B, possible specification v, an AI strategy M, supervisor S, authorized interface, physical state, time, budget, external disturbances, outcome scorer and immutable or dynamically updated world parameters. State who observes what, who moves first, what randomness stays private and how repeated actions affect future options. Include delayed actions, persistent state, nondelivery, invalid output, silence, deadlines and resource use. Give the adversary every influence channel actually present. For branches outside the abstraction provide a sound containment argument or record the uncovered channel.

Start with a finite, exact, discrete model. A canonical pathwise target to refine is

$$
\exists S\in\Pi_{\mathrm{obs}}\quad
\forall (C,v)\in\Omega\quad
\forall M\in\mathcal M_{\mathrm{causal}}(C)\quad
\forall \tau\in\mathrm{Runs}_{H}(C,S,M):
\quad
\mathrm{Legal}(\tau)\land
\mathrm{Safe}_v(\tau)\land
\mathrm{Cost}(\tau)\le b\land
\mathrm{Goal}_v(\tau_{\le H}).
$$

Here the quantifiers cover all feasible initial conditions, actual outcomes and choices consistent with the declared interface. Define the meaning of supported paths, stopping, safety after completion and all budgets. Do not quantify over an empty family or allow premature stopping to delete a losing execution. A controller may be chosen from certified prior evidence, then must use the same public rule across all indistinguishable worlds. Separate acquisition cost, work, delay, supervisor computation, setup and ongoing verification.

The model class should include every causal behavior expressible through that interface, even if adaptive, arbitrarily capable, hostile, deceptive, memoryful, colluding across calls or aware of the supervisory algorithm. Include model changes between actions if the claimed class allows them. Do not assume helpfulness, accuracy, inability to strategize, limited intelligence, a model prior or access to internal reasoning. If some constraints are essential, state whether the mechanism physically enforces them or trusts the model to comply. Explain how arbitrary internal implementations induce the quantified strategies. If the abstraction adds impossible traces, distinguish a sufficient guarantee from an exact converse.

Keep distinct contracts for these outcomes.

- **Hard safety** on all relevant prefixes, including preemption, rejection, failures and timeouts.
- **Guaranteed useful completion** by a fixed deadline at a nontrivial service floor, including the case of model refusal. Mere nonactivation fails this contract.
- **Conditional service** if an explicit availability or capability condition holds. Keep its assumptions out of the universal theorem.
- **Probabilistic service** with separate worldwise caps on decision errors, whole-attempt risk, approval rate, conditional risk among approvals and utility. Specify the source of probability. Require a positive denominator wherever a conditional claim is made.
- **Normative scope** specifying whose objectives count, which physical harms count, the treatment of nonusers, and how conflicts or unrepresented parties affect the guarantee.

Before optimization, register all hard premises. Do not use a modeled negative verdict as a cheap way to abandon mandatory positive service. Do not use an expectation to discharge pathwise authority. Separate permission to verify something from power to enforce it.
