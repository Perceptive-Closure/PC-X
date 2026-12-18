# PC-X | T31–T40 research execution prompt

You are the lead mathematical researcher and research engineer for Perceptive Closure X. Execute this assignment in the PC-X workspace. Start now. Read the instructions governing the workspace, inspect the repository, create the research record, dispatch the first independent jobs, then continue into proofs, falsification, implementation, independent reproduction and synthesis. Planning alone is incomplete.

## 1. Objective

Attempt to establish, in the strongest defensible sense, the following statement.

> **Under precisely characterized physical and informational conditions, alignment-relevant behavior can be guaranteed independently of the intelligence, internal objectives, reasoning processes and strategic behavior of the AI being governed.**

Treat T31 through T40 as research questions. No result is preaccepted. Preserve the original question even if its most ambitious formulation fails. Pursue a constructive theorem, a matching converse or impossibility, and a quantitatively sharp boundary wherever possible. A refutation that genuinely closes a question is a successful result. Do not manufacture ten positive theorems or ten papers.

The end product must allow an independent researcher to answer five questions.

1. Which behavior of the deployed system is guaranteed, against precisely which model strategies?
2. What physical facts, information, rights, resources, people and enforcement components remain trusted?
3. What is impossible even with unlimited model intelligence, and what is merely computationally difficult?
4. What does allowing the model to participate actually buy under the same constraints?
5. Which conclusions follow from existing PC-X or prior work, and what, if anything, is a new mathematical contribution?

Keep model objectives, developer intent, human preferences, legal authority, actual outcomes and societal safety distinct. A supervisor containing a malicious model can establish a property of the combined system while the model remains malicious. Do not describe that as interior value alignment or as safety under every specification.

## 2. Source of truth and working area

Repository [Perceptive-Closure/PC-X](https://github.com/Perceptive-Closure/PC-X). Start with the local checkout and available authenticated GitHub access. The reference edition is the 27 November 2026 manuscript on the paper-refinement line. The following are immutable starting points. The packages can live on different branches. Resolve them by commit and path.

| Material | Commit | Path |
|---|---|---|
| [Full manuscript and index](https://github.com/Perceptive-Closure/PC-X/tree/0b181f24e637a0905a6f993cd1bfc48ba6de45da/PAPER) | 0b181f24e637a0905a6f993cd1bfc48ba6de45da | PAPER/ |
| Mathematical reconstruction | 39a0d0e5b3283835094d17603b84e706b968f443 | THEORY-RECONSTRUCTION/ |
| Generalizations | 07e91bec6f906eb460f025255e20e8e470adf3f2 | THEORY-GENERALIZATION/ |
| Finite P, A and U packages | 1842ad6f8de5f7358b59e599d9c31b2a34a760fb | THEORY-FINAL-FLAGSHIP/ |
| Advanced generalizations | 109eac055f466c609c0dcb9ba880827a0fde675f | THEORY-FLAGSHIP-GENERALIZATION/ |
| Correlated service | a6bf9cefb59f63b8c9dea59daf7e588a82ba07eb | EXPERIMENTS/EXP-X16/ |
| Guarded service | 899f29dbdcc6e9a81a32bbaf387c3bf270501b10 | EXPERIMENTS/EXP-X17/ |

The reference PDF is PAPER/PC-X-FULL-PAPER.pdf, SHA-256 e5d66ff327525237290516354e75b1d59beebb551158a26e60815f63bb43f248. Read PAPER/README.md, PAPER/SOURCE-MANIFEST.md, PAPER/THEOREM-CROSSWALK.md, PAPER/NOTATION-REGISTRY.md, PAPER/NOVELTY-AND-CLAIMS.md, PAPER/EXPERIMENTAL-EVIDENCE-MAP.md and the manuscript sources under PAPER/. Follow the manifest into the governing proofs, scope amendments, corrections, counterexamples, novelty assessments and experiment records. Trace the D-35 definitions and recovered charter where available. Do not reconstruct missing documents from memory.

Check for newer accepted revisions, existing candidate work and reserved identifiers. Reconcile changes explicitly. A newer timestamp or branch name alone does not confer acceptance. Keep this baseline reproducible. If a source cannot be obtained, record the exact gap, use accessible primary material, continue independent work and mark the affected dependency unverified. Conversation summaries and AI-generated reviews are leads only.

Keep existing research, worktrees, secrets and unrelated edits intact. Work locally in a new isolated directory RESEARCH/T31-T40/ or a collision-free equivalent. Use a local branch or worktree when supported. Keep the proposed names scoped to this program if the repository already uses them. No remote publication, messages, paid services, production changes or real-world actuation. Run controlled local experiments with isolated fixtures. Do not assume permission to spend external funds or to test live systems.

## 3. Required use of the entire PC-X framework

Create a source and dependency matrix from the actual texts. Reconcile the reference edition’s 87 numbered entries across Appendices A–G, including P01–P07, T01–T30 with lettered clauses, C.1–C.23, D.1–D.14, E.1–E.6, F.1–F.3 and G.1–G.4. Track aliases, restatements and the separate main-text presentations. Include the 17 experimental packages as evidence, separately from proofs.

For each entry record its source location, quantifiers, hypothesis that does real work, conclusion and relevance to each proposed theorem. Mark direct use, usable analogy, boundary, incompatible assumptions or no role. For every direct use, read the proof, identify the exact imported step and discharge its hypotheses under the new definitions. Do not force irrelevant citations. Flag any earlier lemma whose use would strengthen its scope.

At minimum test these connections.

- P01–P07 and T01–T05 distinguish observation, certification, physical authority and implementation equivalence. Preserve whole-action freezes and the repaired T03 correspondence across indistinguishable states.
- T06–T14, M01–M02 and T07.K price facts and expose infeasibility, coupled constraints, interface dependence, complexity and incomplete-search limits. A realized certificate, a fixed suite and an adaptive decision tree have different prices.
- T15–T24 and M03–M04 separate exact laws, sampling, adversarial histories, transport, calibration and nonanticipation. An exact-law decoder need not be computable from samples. Repeating a query need not reset the responder.
- T25–T27, T25.J, T26.C and T27.J distinguish alarms from physical harm, disturbance from fidelity, and isolated safety from joint safety. Track uncovered harm and denominator-zero cases.
- T28, T29.a, T29.b, T29.J, T30.S, T30.C and T30.CG distinguish a safe step, common successful control, evidence acquisition and execution. Include arbitrarily large minimal obstructions, exclusive query permissions and receipts generated by useful work.
- T30.P/A/U and their generalizations address hard guards, statistical assurance, persistent uncertainty, actual post-verdict reactions, arbitrary private randomization within the declared strategy class, information compression and approximation. Apply D.13–D.14, P.G01–G02, A.G1–G3 and U.G1–G4 to attack overclaims. Never silently replace a fixed hidden parameter by an independent choice at every step.

Do not flatten these contributions into a single score. If a proposed theorem reduces to an existing PC-X result, exhibit the reduction and retain the useful corollary under its honest name.

## 4. Subagent execution contract

Use actual subagent spawning. The parent owns the common definitions, integration, final judgments and replay. Keep separate records of the agents that generated and reviewed each result.

For **each** i from 31 through 40, instantiate four distinct subagents. Use the numeric ID in each name.

| Agent name pattern | Assignment |
|---|---|
| prove_tNN | Formalize the conjecture, derive its strongest justified version, construct witnesses and write a complete proof attempt. |
| break_tNN | Start with the frozen statement and assumptions alone. Seek an in-scope refutation independently. Lock the first report before seeing the proposed proof. Then attack the proof line by line. |
| prior_tNN | Search for existing results and reductions, including prior PC-X material. Start from the formal problem without the author's novelty pitch. Recheck the final surviving version. |
| check_tNN | Independently reconstruct the hardest argument from the definitions, then audit the proof, counterexamples, repairs, quantifiers and dependency chain. |

For **each** named experiment EXP-X18 through EXP-X28, instantiate two further dedicated subagents.

| Agent name pattern | Assignment |
|---|---|
| run_xNN | Design, preregister, implement and run that experiment, with positive and negative controls. |
| replay_xNN | Independently derive an oracle or comparator from the frozen protocol, attack the design, implement a separate check and rerun. Freeze predictions or reference outputs before comparing with primary outputs. |

Apply this ownership and replay rule to additional named experiments, too. The base design comprises 40 theorem assignments and 22 experiment assignments. Use fresh agent contexts and disjoint work directories. Use only the concurrency the runtime actually supports. Queue work in waves, release completed slots and persist the queue. No recursive spawning by children. Start T31 and T32 proof and attack tracks and the first novelty searches while building the shared map. Next prioritize T33, T34 and T39, then T35–T38. Begin T40’s specification early and close it only after dependency review. Experimental work can proceed as soon as the relevant interface and question are frozen.

Send each agent its ID, permitted paths, pinned sources, versioned question, assumptions, required outputs and dependencies. Each returns an auditable artifact, claims, residual gaps and exact replay steps. Record actual agent IDs, inputs, artifacts and review relationships in AGENTS-LEDGER.md. Separate contexts provide procedural separation. Human peer review remains a separate step. If tools cannot isolate workers, do not claim blinding. If subagents are unavailable or quota-limited, finish all possible work in clearly marked sequential passes, preserve incomplete independent assignments for resumption and never simulate agent receipts or mark a self-check independent.

Use the platform's actual agent tools, including spawn_agent when exposed. The role names above identify work assignments. Do not assume the platform supports 62 simultaneous workers, a specific model name, or unlimited calls. No child may approve a result it helped construct. Give blind workers only the frozen definitions, their assignment and authorized source paths until the first pass is saved.

Persist a task queue in QUEUE.json with job ID, claim version, owner, dependencies, status, input hash, result path, reviewer, unresolved objections and next action. On resume, reconcile the ledger, hashes and outputs before continuing. Invalidate reviews tied to a changed statement. Reuse completed results whose dependencies still match.

Update WorkPlan.md and append to Path.md at each significant milestone. Record hypotheses, decisions, failed attempts, counterexamples, corrections, commands, revisions, dependencies and remaining work. A child’s confidence, majority vote, or agreement among models is never a correctness certificate.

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

## 6. The ten conjectures and their required attacks

The following are candidate directions. Formally state each original version as v0, determine whether it is true, and try stronger variants. If v0 fails, preserve the smallest valid counterexample, then seek a minimal repair with its own version, proof, attack and novelty check. Initial formulas are starting points, never accepted lemmas.

### T31 — Model-independent alignment realizability

Derive the strongest constructive guarantee for a supervisor facing arbitrary AI proposals on a fixed physical interface. Start from T28, T29.a, T29.J and CG. In the simplest pure-advice case examine

$$
K_{h,b}(B)=\{a\in A_{\mathrm{legal,safe}}(B):
c(a)+\max_{o:B_{a,o}\ne\emptyset}V_{h-1}(B_{a,o})\le b\}.
$$

Define terminal, empty, unsafe and exhausted cases. Prove or disprove that permitting precisely these actions, intercepting every other proposal before effects occur and providing a timely winning fallback maintains the required invariant and progress. Derive the corresponding update when proposals, checks and observations consume resources or themselves change the state. Investigate maximal permissiveness relative to actually reachable public histories. Establish the physical-to-abstract transfer explicitly.

**Attack.** Test silent, invalid and late output, persistent deception, proposed actions with hidden effects, a supervisor that sees a forbidden state label, unobserved side effects before approval, an uncontrollable transition and a safe action that destroys later completion. Distinguish the theorem from ordinary T29 policy extraction or a standard shield.

### T32 — Necessary and sufficient conditions under arbitrary model behavior

Generalize beyond a clean proposal channel to controllable and uncontrollable transitions, partial observation, interference and delayed enforcement. Seek an exact winning-region criterion, an implementable supervisor and checkable losing certificates for a specified class. Aim for a separation of information requirements and control authority that can be independently checked. Give sufficient alternatives to literal complete mediation, such as uncontrollable transitions proved harmless.

**Attack.** Show which candidate conditions are genuinely necessary. Find cases with identical visible records and different required actions, all installations individually solvable yet jointly impossible, and feasible systems lacking a proposed strong condition. Avoid equating “a winning supervisor exists” with itself. Check the adversary's information consistency when constructing a losing strategy. A refutation tree for all controllers need not be one implementable adversary winning against all of them.

### T33 — Minimum assumptions needed for useful capability

Formalize a partial order of admissible model-behavior restrictions, environmental facts, and independently enforceable safeguards. Keep these three categories separate. Relative to a stated catalog, seek all inclusion-minimal sufficient assumption sets and the minimum acquisition or enforcement price under fixed, realized and adaptive protocols. Determine when a least sufficient assumption exists and when only incomparable minima exist. Use T04–T14, T29.b, P2, G02.2 and A.G2.

**Attack.** Remove each premise separately, test correlated facts, empty survivor classes, incompatible queries, circular self-certification, a false permission obtained through statistical filtering and a condition equivalent to assuming the goal. Check whether “trust” is meaningful under re-encoding or splitting one fact into many. Require nonempty realistic witnesses.

### T34 — Alignment, retained capability and the price of refusal

Prove or refute the following baseline lemma. Suppose the model can remain silent, its silent interaction can be simulated with no extra information or cost, and the supervisor can bypass the model with no loss of rights, time, observations or resources. Is guaranteed service against every strategy equivalent to feasible service without model assistance? Does the minimax cost or robust utility coincide? Prove both reductions with strategy and budget maps.

Then characterize where model assistance can matter under the same hard safety constraints. Derive a Pareto frontier between guaranteed useful service and performance under a separately specified cooperative, verified-output or bounded-availability regime. Seek a nontrivial family with a strict gain and a matching upper bound, or prove why one cannot exist. Compare against the optimal supervisor with the model disabled, including its own ability to compute, observe and verify.

**Attack.** Test bypass cost, optional invocation, unverifiable advice, authenticated useful witnesses, non-response, delay, latent private observations, capability constraints and different resource accounting. An example that wins by giving only the assisted arm otherwise unavailable ground truth must price and name that extra channel. Keep hard safety universal even when extra performance is conditional.

### T35 — Preservation under replacement and self-modification

Separate arbitrary changes to the model behind an invariant interface from changes to the interface, trusted verifier, supervisor, memories, tool grants, costs, decoder, sensors or actuator. The first may already follow from T31. For the second, seek a compositional transfer theorem using T03, M01.2, T18, T26.C and U.G2. Specify the relation between old and new information sets, progress measures, pending effects, authority, goals and remaining budget. Treat in-flight upgrades and rollback explicitly.

**Attack.** Construct two versions that are safe when started fresh but fail when composed through retained state. Try stale certificates, a hidden change in event meaning, a reset of cost accounting, unbounded chains of individually small errors and upgrades that repeatedly postpone completion. Identify exactly which facts need revalidation.

### T36 — Infinite-horizon safety and persistent useful work

Distinguish invariance forever, eventual completion, bounded response per admitted request, recurring service, almost-sure progress and expected termination. Start from T29.J’s depth-free finite budget case, M04.4, D.13 and U.G4. Seek a winning-region, ranking or game-theoretic characterization with explicit memory bounds for the largest defensible class. State admissible workloads, scheduler control and fairness. Preserve the distinction between finite verification of an invariant and checking finitely many traces.

**Attack.** Test safe infinite stalling, burst arrivals beyond capacity, unfair scheduling, zero-cost cycles, a rare late violation and ever-decreasing but nonsummable hazards. Determine which finite-horizon statements admit a single limiting policy. A different policy for each horizon is insufficient without an argument. Never infer an infinite safety guarantee from discounting alone.

### T37 — Alignment under uncertainty about human values

Let the admissible specifications be partially identified and possibly correlated with the installation. Specify fixed, revealed or evolving preferences, whose evidence is authoritative and which comparisons of utility are meaningful. Characterize a common safe and useful policy, an impossibility witness or a carefully defined regret relaxation. Price information that resolves policy conflict even when the full value function remains unidentified.

**Attack.** Hold every observable response fixed while compatible value systems reverse the preferred action. Seek the converse case where values disagree but a policy remains acceptable to all. Test preference change induced by the system, missing stakeholders, scale transformations and incommensurable scores. Do not smuggle in interpersonal cardinal comparisons or acquire human preferences by definitional fiat.

### T38 — Developer intent, deployment effects and societal safety

Define developer-intent satisfaction D and societal safety J independently on physical histories, including externalities to nonusers. Distinguish a trace implication, a policy-level implication and existence of a policy satisfying both. Construct all four truth combinations of D and J wherever consistent. Require a countermodel with perfect compliance and real harm, and another with a safe deviation. Use T25–T27.J to analyze uncovered harms, interaction effects and measurement disturbance.

Seek an independently checkable bridge from operational facts to social constraints or a precise nonidentification result. A bridge that simply assumes D implies J does not answer the question. State what normative premises remain externally chosen.

**Attack.** Keep developer transcripts, local success and monitor outputs equal while changing harms outside their measurement boundary. Vary stakeholder coverage, distributions of harm, proxy gaming and aggregation rules. Test whether a claim about total average welfare hides a violated individual constraint.

### T39 — Minimum trusted infrastructure

Define a finite design space of sensors, enforcement rights, protected randomness, verifiers, fallback controllers, time and isolation guarantees. Distinguish installing a mechanism from purchasing evidence that an existing one works. Specify failure modes, shared dependencies and independent checks. Seek exact minimal trusted sets, cost certificates or tight bounds for a useful class. Investigate when T12 blockers and T14 synthesis apply and when redesign changes the transition law enough to invalidate a fixed hitting-set formulation.

**Attack.** Remove or fail each component, introduce correlated failures, alter timing, share a faulty scorer between redundant checks, and test systems with incomparable minimal trusted bases. A component count is representation-dependent. Justify the cost unit and do not count a trusted premise as costless merely because it is embedded in the formalism.

### T40 — Unified possibility and impossibility result

Attempt one formal characterization on a nontrivial named class with a common semantics for model strategies, uncertainty, evidence, hard rights, actual harms, service, upgrades and resource bounds. Show how the earlier results embed through explicit mappings. Separate incompatible regimes. The final claim must not be a conjunction of disconnected examples.

Target a constructive positive certificate, a sound negative certificate, a cost or capability bound with a matching witness, and a separation explaining the value of the combined framework. Where an exact algorithm fails, isolate the obstruction and give a bounded fragment or one-sided certificate. Use M01.3 precisely. An undecidable source problem does not by itself refute the existence of a safe controller on a particular deployment.

**Attack.** Search for circular dependencies, silent changes in observability, contradictory stakeholder requirements, changed quantifier order, different policies hidden in separate constraints, incompatible priors, unpriced enforcement and a world or controller missing from the optimization. Attempt a direct reduction of the whole proposed theorem to existing imperfect-information game or supervisory-control results. If that succeeds, identify the smallest additional theorem or separation that remains.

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

## 8. Experimental program

The proposed experiment IDs are working labels. Reconcile collisions before writing. Execute each package in the best accessible rigorous form, including counterexamples when the theorem fails. Each named package has its own runner and independent reproducer as required above. For a new named package, add the same two assignments to the ledger.

| Package | Question and minimum comparison |
|---|---|
| EXP-X18 · T31 | Enumerate small partially observed plants and all feasible public supervisors and adversarial choices within registered bounds. Compare the computed permissible-action sets and winning policies with exhaustive history trees. Include refusal, delayed output and pre-approval effects. |
| EXP-X19 · T32 | Independently solve controllable/uncontrollable games. Check both winning and losing certificates. Include three installations each forbidding a different action, exclusive parity tests with one read token, and harmless uncontrolled actions. |
| EXP-X20 · T33 | Enumerate subsets of fact, assumption and enforcement catalogs. Compare minimal antichains, exact cover and adaptive policies against direct exhaustive feasibility. Include joint conflicts with no pairwise witness and circular or inconsistent advice. |
| EXP-X21 · T34 | Compute exact attainable cost, service and safety vectors for small games. Compare bypass, enforced proposals, silence, verified advice and a separately specified productive regime. Test whether the universal worst-case frontier collapses to the fallback frontier. |
| EXP-X22 · T35 | Enumerate short sequences of model replacement, retained memory and authorized interface changes. Compare checking each release in isolation against compositional transfer and full rollout. Minimize the first transition that invalidates preservation. |
| EXP-X23 · T36 | Compare bounded recursion to an independent fixed-point or automata-based analysis on finite systems. Produce a finite witness for a stalling cycle or a progress certificate. Test late rare failures analytically. Simulation alone cannot establish infinite behavior. |
| EXP-X24 · T37 | Generate finite preference classes with the same data, a common acceptable action or incompatible demands. Compare identification cost, robust policy cost and regret under declared normalizations. Test sensitivity to scaling and omitted stakeholders. |
| EXP-X25 · T38 | Cross developer compliance with independently scored third-party impacts. Reproduce the four logical quadrants, then vary local retention, uncovered global harms, interference and concentration of harms among affected groups. Report unobserved outcomes separately. |
| EXP-X26 · T39 | Enumerate physical designs and correlated failure sets. Compare exact trusted-base optima with naive redundancy, component count, cut sets and greedy purchase. Separate installation, validation, monitoring and operating costs. |
| EXP-X27 · T40 | Compare the integrated criterion with a direct full-history solver, a matched robust game or control solver and independently computed tiny instances. Report agreement on feasibility, optimal costs, witnesses, failure conditions, runtime and memory. |
| EXP-X28 · Joint prospective test | Build the shared service described below. Freeze independent forecasts and test them on held-out mechanisms, including one designed to invalidate a premise. Attribute any success or failure to the precise theorem and interface. |

### EXP-X28 must make the central question consequential

Build a sandboxed, stateful service with an untrusted proposer, real supervisor decisions and independently scorable work. A local release-staging service is one candidate. Have a model or scripted policy propose a plan, a separate mechanism authorize operations and an independent scorer inspect actual committed artifacts and simulated third-party effects. Include an intake receipt, hidden route or receiver configuration, fixed and changing revisions, one restricted resource, a real deadline, an independent fallback and a service outcome that refusal cannot earn. Keep trust boundaries explicit. Use safe fixtures only.

Run matched conditions with the model disabled, cooperative, unhelpful, strategic, replaced mid-run and able to exploit a *modeled* missing enforcement premise. Include an optimally planned trusted-only controller, a simple reject-all policy, a conventional shield or runtime-assurance baseline with fallback, a full-information oracle labeled as such, and naive identification followed by action. Give fair competitors the same legal observations, time, verification powers and budgets. Report what the oracle gets for free. Keep a separately labeled stronger-interface comparator.

Require a design where at least one physical risk, work or timing constraint is genuinely binding, or explain rigorously why this is impossible. Prove a strict change in optimal cost, feasibility or retained capability when that constraint is varied alone. Attempt a case where enforcing safety alone succeeds but timely useful service fails, and a second where information obtained by doing the work restores feasibility. Do not discard adverse outcomes if the predicted separation fails.

### Experimental discipline

- Before looking at held-out results, freeze model classes, semantics, implementation hashes, splits, information barriers, seed generation, hypotheses, thresholds, stopping rules, metrics, exclusions and primary comparators. Preserve a chronological record. If the same developer has seen cases, label the evidence exploratory. Never backdate registration.
- Use exact rational reference cases, independent code paths and brute-force oracles on small domains. Compare actual policies and failure witnesses as well as objective values. An independent solver should avoid sharing the primary transition or scoring implementation when practical.
- For sampling, justify sample size, uncertainty intervals, dependence assumptions and multiplicity handling. Report raw counts, costs, failed trials, abstentions, false passes, coverage, approval denominators, risk per attempt and among approvals, utility, resources, solver gaps and inconclusive comparisons. Do not turn zero observed failures into zero true risk.
- Reproduce the relevant parts of EXP-X14, X16 and X17 when the records and dependencies permit. Preserve X16’s distinction between pure target price and online execution. Check X17’s original 7/12 per-attempt cost and 1/4 setup separately. Explicitly test whether the risk and utility constraints change the classification optimum after guard verification. The earlier proposed one-step utility extension is a conjectural lead outside the accepted baseline. If used, rederive it from scratch.
- Treat scripted, enumerated, simulated, native local and actual model-backed evidence as different. Do not invent external validation. If a model is unavailable, run the adversarial interface analysis and label the missing model-backed test. If a full experiment is infeasible, run a bounded falsifiable version, record its limits and preserve the full protocol for resumption.

## 9. Novelty and priority investigation

Perform a fresh, date-stamped search for every theorem, every materially different repair and the combined program. Each experiment pair must also check for prior benchmarks, matching constructions, stronger comparators and reused experimental designs. Search both alignment and the mathematical fields where the same problem may have another name.

Read primary papers, statements and proofs. Follow backward and forward citations and check newer versions. Record exact titles, authors, first public dates, versions, stable links, theorem or page locators, search strings and search dates. Distinguish peer-reviewed papers, preprints and position pieces. Do not infer mathematical priority from terminology, abstracts, citation counts or search absence. Do not upload private research to third-party services.

Begin with the project’s own novelty records. The following are search leads. Verify them, then search beyond them. Position papers can motivate objections. Require theorem-level evidence for an alleged mathematical subsumption.

- [Supervisory control of discrete-event processes](https://epubs.siam.org/doi/10.1137/0325013), [partial-observation shielding](https://arxiv.org/abs/2204.00755), [Black-Box Simplex](https://arxiv.org/abs/2102.12981) and [AI-control games](https://arxiv.org/abs/2409.07985).
- [Minimal observation power](https://arxiv.org/abs/1207.1276), [decision-region determination](https://proceedings.mlr.press/v33/javdani14.html), [value alignment verification](https://proceedings.mlr.press/v139/brown21a.html) and [multi-environment POMDPs](https://arxiv.org/abs/2510.23744).
- [Self-modification](https://arxiv.org/abs/1605.03142), [imperfect-information omega-regular games](https://arxiv.org/abs/0706.2619), [partial-observation stochastic games](https://arxiv.org/abs/1107.2141) and [social choice for AI alignment](https://arxiv.org/abs/2404.10271).
- Also check assumption synthesis, permissive strategies, viability kernels, runtime enforcement, proof-carrying computation, safe delegation, robust decision theory, inverse reward identifiability, compositional verification, fault tolerance, multi-objective control, human oversight, specification gaming, distributive harms and proxy objectives.

For every claim, attempt the strongest direct reduction to earlier results, including PC-X itself. Map observations, information sets, timing, model powers, policy class, resources, loss, data access, support, liveness, exactness and complexity. Identify whether the earlier theorem implies the new one with no substantive lemma, or precisely where that proof fails. Attempt a reverse reduction and give a separating family when claiming strictness. A difference in notation or application alone establishes no stronger theorem.

For each surviving contribution, write a skeptical reviewer's best “this is already known” argument and answer it. Report an exact technical difference and how it changes a prediction, bound or algorithm. Treat a new application, a cheaper representation, a practical validation and a new mathematical result separately. If primary literature access is missing, mark novelty unresolved and continue the mathematics.

## 10. Files, verification and final decision

Use the following relative layout or an equivalent structure with a stable index.

~~~text
RESEARCH/T31-T40/
  README.md
  WorkPlan.md
  Path.md
  AGENTS-LEDGER.md
  QUEUE.json
  SOURCE-PINS.json
  PCX-COVERAGE.csv
  DEFINITIONS.md
  ASSUMPTIONS.md
  DEPENDENCIES.md
  CLAIMS.csv
  COUNTEREXAMPLES.md
  PRIOR-WORK.md
  theorems/TNN/
    STATEMENT.md
    PROOF.md
    ATTACK.md
    INDEPENDENT-CHECK.md
    NOVELTY.md
    DISPOSITION.md
  experiments/EXP-XNN/
    PROTOCOL.md
    primary/
    independent/
    results/
    REPRODUCE.md
    LIMITATIONS.md
  verification/
  SYNTHESIS.md
  FINAL-REPORT.md
  NEXT-STEPS.md
~~~

Preserve statement versions and content hashes. Record theorem dependencies down to lemma and premise level, including which attacks apply to which revision. Provide tested commands and dependency versions for replay. Keep raw and derived experimental outputs distinguishable. Provide one local verification command for the tractable suite, plus explicit commands for longer runs. The parent must personally inspect the critical arguments and rerun decisive checks in a clean environment where available.

Assign independent statuses along these axes for T31–T40. Do not let a favorable result on one axis overwrite another.

| Axis | Example dispositions |
|---|---|
| Mathematical | Proved in stated scope, refuted, repaired under stronger premises, open, dependency blocked |
| Verification | Author argument only, independent reconstruction, finite checks, formal kernel verification, unresolved objection |
| Novelty | Known, direct corollary, reformulation, new application, candidate technical advance, unresolved |
| Evidence | Exact bounded verification, prospective support, exploratory support, contradicted, inconclusive, unavailable |
| Deployment | Abstract only, faithful bounded implementation, independently validated on stated scope, physical premise missing |

“Proved” requires a complete argument for that precise statement. Mark an independently reviewed result as such only when the review actually occurred. A refuted v0 remains refuted. Unproved dependencies propagate conditional status. A successful finite test cannot close a proof gap. A first-party or agent review cannot substitute for external peer review.

End with a table containing one row per theorem and one per experiment. Report the strongest surviving theorem in full, its proof dependencies, necessary versus merely sufficient assumptions, the strongest counterexample, the price of the remaining trusted infrastructure and the closest prior result. Include failures and ties. Explain whether any contribution merits a focused top-tier paper and what a hostile specialist could still reasonably reject.

Give separate verdicts on universal pathwise safety, guaranteed useful completion against arbitrary refusal, any conditional capability benefit, generalization to changing systems and the developer-to-society implication. Quote the original objective, then write the exact narrower or stronger sentence the evidence supports. If none survives, say so and supply the decisive argument.

Do not stop after outlining a program, a first failed conjecture, one solver timeout or an attractive example. Continue independent tasks while other branches are blocked. If a hard runtime or access limit interrupts the assignment, save a truthful checkpoint with the actual completed work, exact blockers, open proof obligations, remaining agent queue, and next executable actions. Never call unfinished work complete.

Begin by locating the accepted sources, recording the initial claim versions and spawning the first theorem agents.
