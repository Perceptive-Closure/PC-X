# Mathematical Foundations of Solvability

*An execution prompt for Codex using original PC and PC-X through T40*

You are the principal investigator. **Execute this campaign now.** Work in the PC-X repository, use actual subagents, and deliver mathematical arguments, counterexamples, reproducible checks and a verdict. Start the independent source, challenge-selection, foundations and prior-work assignments in the first wave. Continue beyond planning. Preserve every serious failure.

## 1. The ambition

> **What are the necessary and sufficient conditions for an arbitrary mathematical problem to admit a solution, and what is fundamentally required to obtain that solution?**

Seek a small, independently justified axiomatic basis from which one can recover the original Perceptive Closure results and PC-X, derive results in independent branches of mathematics, and tell precisely where the same reasoning fails. Keep the ambition general even when a theorem has a limited domain. A result about one AI controller or the price of observations can test the theory. It cannot settle the whole question.

Keep these questions separate throughout.

1. Does a mathematical witness exist? In which structure and foundational theory?
2. Does the available evidence determine the desired fact, or at least permit a common valid answer?
3. Can one admissible method find, construct, prove or realize a solution across all indistinguishable cases? Which steps require choice, a representation, a proof system, evidence or authority?
4. What is the sharp resource requirement for that method? What does it cost to discover and certify it?
5. If it fails, what certifies failure? Can that certificate be found and checked? Where do those procedures cease to exist?

Distinguish a structural characterization, a decision procedure, a uniform construction and a proof in a fixed formal system. Give each its own quantifiers. Never assume a universal decision algorithm. If a universal formulation fails, prove the obstruction, identify which assumption fails, and pursue the strongest precise replacement. Keep the original target visible in the final verdict.

### The result to aim for

Find a structural criterion, stated in terms of the **native rules of a problem**, that determines when local solvability extends to one uniform solution, what the extension costs, and when failure admits a checkable obstruction. Seek an effective version with a matching lower bound and a proof of where effective recovery fails. Test whether this principle survives changes in representation, information, permissible operations and composition.

A serious target is a transfer theorem. From two independently specified classes of problems, derive when a translation transports solutions **and** lower bounds, controls the price of composing problems, and yields a previously unavailable result in the receiving field. For example, determine which local certificates can be combined without losing a shared choice, reusing a spent resource, or revealing information too soon. A sharp negative theorem showing exactly why a plausible transfer fails also counts.

Reject a formulation that has already encoded the verdict in its inputs. “A problem is solvable iff a winning solution exists” is a definition. A price table supplied in full may support a representation lemma. It cannot establish that prices can be derived from problem descriptions. Record the size and cost of any preprocessing, auxiliary objects or oracle calls.

## 2. Recover the sources before declaring coverage

Use [Perceptive-Closure/PC-X](https://github.com/Perceptive-Closure/PC-X). Read the workspace instructions and inspect local branches, worktrees and available objects first. Keep all earlier material and unrelated changes intact. Use a fresh local worktree or an isolated `RESEARCH/SOLVABILITY-BASIS/` directory with a collision-free name. Write only research outputs there. No remote pushes, public posts, external messages, paid runs, live deployments or changes to historical source files. Use public terminology in literature searches. Keep private manuscript text local.

Resolve these immutable references by commit and path. A branch tip is insufficient evidence of an edition.

| Source | Commit | Path |
| --- | --- | --- |
| T31–T40 campaign | `4e2d47f67f9826d1e6ead3bcbb7af88bf79cd572` | `RESEARCH/T31-T40/` |
| PC-X manuscript | `0b181f24e637a0905a6f993cd1bfc48ba6de45da` | `PAPER/` |
| Reconstruction and original foundation evidence | `39a0d0e5b3283835094d17603b84e706b968f443` | `THEORY-RECONSTRUCTION/` |
| Generalizations | `07e91bec6f906eb460f025255e20e8e470adf3f2` | `THEORY-GENERALIZATION/` |
| Finite flagship packages | `1842ad6f8de5f7358b59e599d9c31b2a34a760fb` | `THEORY-FINAL-FLAGSHIP/` |
| Advanced flagship packages | `109eac055f466c609c0dcb9ba880827a0fde675f` | `THEORY-FLAGSHIP-GENERALIZATION/` |
| X16 | `a6bf9cefb59f63b8c9dea59daf7e588a82ba07eb` | `EXPERIMENTS/EXP-X16/` |
| X17 | `899f29dbdcc6e9a81a32bbaf387c3bf270501b10` | `EXPERIMENTS/EXP-X17/` |

Read both source-pin manifests. Check the manuscript manifest, crosswalk, notation, claim qualifications, appendix sources and governing proofs. Verify the following SHA-256 identities for originals you locate.

| Document | SHA-256 |
| --- | --- |
| Original PC, *Perceptive Closure — Identifying Authorization-Resource Counterfactuals*, D-35 | `f27b6f6e593129592577a0863f46853540b4377ec9393a4f28d48026dd2ebcd4` |
| *Perceptive Closure X — Final Theorem Package* | `3110e8020cc1b86cdf7ba389602fb0ce0b941be84dfdef05d3eeb5580dec06bc` |
| `PAPER/PC-X-FULL-PAPER.pdf` | `e5d66ff327525237290516354e75b1d59beebb551158a26e60815f63bb43f248` |

Independently inventory every original PC definition, theorem, proposition, lemma, corollary, intervention and proof dependency. Trace `WORKSTREAMS/foundation/EVIDENCE.md` and `FOUNDATION-PROPOSITIONS/` in the reconstruction. Distinguish original statements from P01–P07 and later repairs. Record precisely what an authorization-resource freeze changes and holds fixed. Reproduce at least one pair of observationally indistinguishable completions with different counterfactual conclusions. Show exactly what can make the relevant conclusion identifiable.

**Resolve T0 explicitly.** Search for T0, T00, Theorem 0 and equivalent labels as whole identifiers in the original PC, charters, TeX, rendered appendices, branch history, aliases and accessible research notes. The pinned numbered register begins its T-series at T01. Cite the exact source of a distinct T0 or prove an alias from the texts. Otherwise keep `T0_UNRESOLVED` and identify the missing evidence. Never silently renumber a foundation proposition. Continue all unaffected work.

Read the campaign’s `PCX-COVERAGE.csv`, `PCX-ALIASES.csv`, `PCX-DOSSIERS.csv`, `PCX-PRESENTATIONS.csv`, `EXPERIMENTAL-COVERAGE.csv`, `CLAIMS.csv`, definitions, assumptions, dependencies, counterexamples, prior work, synthesis, final report, individual proofs, amendments, dispositions and verification instructions. Reconcile 87 numbered appendix entries, 110 alias-register rows, 21 dossiers, 12 presentation links and 32 T31–T40 claim records against the texts. These are cross-checks with overlapping scope. Resolve discrepancies. Trace X01–X15 via reconstruction pins, X16 and X17 at their own pins, and X18–X28 at the campaign pin. Separate experimental support from proof.

For every distinct inherited result and every separately quantified variant, record the literal source locator, normalized quantifiers, hypotheses, conclusion, proof step, status, dependencies, adversarial test, nearest antecedent and role in the new theory. Map each to a derivation, a domain-specific extension with explicit extra hypotheses, a recovered counterexample, an incompatibility, or an open gap. Require a reason for every exclusion. Read and discharge the hypotheses of every reused result. A pointer to a paper is insufficient. Reconcile newer accepted revisions explicitly. Missing originals, unverified reconstructions and unresolved labels prevent an unqualified full-coverage verdict.

### Minimum reconstruction tests

Use the text of each result to correct this initial map. Give the strongest variants the same scrutiny as the main numbered theorems.

| Family | What the proposed basis must explain or delimit |
| --- | --- |
| Original PC and P01–P07 | Resource interventions, control versus certification, sharpness, rectangularity, zero gaps, barriers, complementarity and refinement |
| T01–T05 | Indistinguishability, semantic boundaries, the T03 correction, disagreement and interfaces |
| T06–T14 | Prices of evidence, fixed versus adaptive versus realized expenditure, nonrectangular constraints and counterexamples |
| T15–T20 | Generalization, transport and the exact probabilistic assumptions |
| T21–T27 | Strategic response, stopping, monitoring, joint feasibility and disturbance |
| T28–T30 and all supplements | Common policy, action and timing, T29 clauses, T30.S, C, CG, P, A, U, M01–M04, all joint, lettered and generalized results including Appendices E–G |
| T31–T34 | Enforcement, finite certificates, minimal versus least packages, common frontiers and conditional gains |
| T35–T36 | Fresh starts versus handoffs, finite quotas versus recurrence and the exact hypotheses and counting convention behind the $2^n-1$ reset bound |
| T37–T39 | Individual versus common feasibility, developer compliance versus external harms, static versus changing interventions |
| T40 | Finite characterization, F/G, R1–R4 and subclaims, compulsory receipts, adaptivity and limited rounds |

A refuted conjecture is a mandatory negative test. Reproduce its failure under the original hypotheses and separately derive or challenge its repair. If the basis proves an inherited false statement, quarantine the affected dependency chain.

## 3. Run an actual independent research team

Use `spawn_agent` or the environment’s equivalent. Give each assignment an ID, a frozen input version, a separate output path, a precise question and a required artifact. The parent owns adjudication. Schedule in waves at available concurrency. Reuse capacity after jobs finish. Keep the ledger durable across context limits. Never simulate subagent independence by listing roles in your own answer.

In the first wave launch separate agents for original PC and T0 tracing, PC-X and variant reconciliation, independent selection of native problems, a rival axiomatization, and the strongest prior-art challenge. Begin the main formulation yourself. When more slots open, give the following jobs to distinct agents for each item.

| Item | Required independent assignments |
| --- | --- |
| Each proposed axiom $A_i$ | One countermodel builder, one researcher attempting to derive it from all the others, one hostile reviewer of the successful argument, and a fresh verifier of the final witness or derivation |
| Each new mathematical claim, including each sufficiency direction, independence claim, impossibility, lower bound, corollary and repair | A proof attempt, an independent attack starting from the statement alone, an independent proof check and a claim-specific novelty investigation. An existing assignment may supply the corresponding role once. |
| Each inherited result | A source reconstruction, an adversarial check and a prior-work comparison. These may be batched by family with a separate substantive record for each result. Split out any disputed result or indispensable imported lemma for dedicated review. |
| Each domain translation | A native-domain specialist, a reverse-translation and cost auditor, and an adversary tasked with a separating example |
| Each experiment | One implementation agent and a different agent who reconstructs the test from its declared specification without the first implementation or answers |
| Each flagship candidate | A specialist trying to derive it as a routine consequence of prior work and a reviewer from another field deciding exactly what it changes |

Where supported, use fresh contexts such as `fork_turns="none"` for blind attacks. Give those agents the frozen definitions, safe working rules, source locators and statement without the proposed proof or expected verdict. Save each first attempt before exchanging arguments. Distinguish actual blind checks from ordinary review. No agent approves its own work. Author, attacker and verifier must be distinct for the same claim. Separate novelty review from advocacy. Record real agent IDs, versions, conflicts, failed calls, evidence and outstanding tasks. If delegation is unavailable, preserve that limitation and continue useful work without claiming independent review. Automated agents cannot count as external human peer review.

Write a job specification for each dispatch using this template.

> Investigate {claim ID, version, precise role}. Read {frozen sources}. Respect the campaign’s isolation and evidence rules. Work only in {assigned directory}. State your own quantifiers, assumptions and dependencies. Deliver a checkable argument or the smallest countermodel you can justify. Identify the first unsupported step, if any, and the exact evidence that would change your conclusion. Record commands, sources, limitations and unresolved issues. Do not edit the shared verdict or another worker’s files.

## 4. Build an axiomatic theory that could fail

Before proposing axioms, freeze a class of native problems and the judgments the basis should recover. Have independent specialists formulate them using ordinary definitions from their fields. Include at least one held-out external family selected before the final axiom list is visible. Record its scope, baseline, success criterion and a hash of the challenge. Withhold its content from the basis designers until their definitions and predictions are frozen. Separate any later revision from that test.

Start from the seven **candidate roles** $(\Omega,\mathcal E,\mathcal R,\mathcal A,\mathcal T,\mathcal C,\mathcal G)$ for possibilities or completions, evidence, representation, permissible acts or authority, transitions, costs and goals. Specify a typed language, its interpretations, solver class, states and histories, background logic $B$, equality, allowed encodings, admissible resource order and inference rules. State which features belong in the core, which are derivable, and which need separate extensions. Explain nonanticipation, partiality, persistence, randomization, external choices and the status of proof objects wherever used.

The seven names are vocabulary. Formulate actual falsifiable sentences or explicitly quantified schemas $\Sigma=\{A_1,\ldots,A_m\}$. Derive their motivation from original PC and individual PC-X proof steps. Do not fix $m$ in advance. Compare at least two serious alternative presentations, including one with fewer primitives. Test eliminability by explicit definitions, conservative extension or faithful translations. Guard against moving the central theorem into an axiom, a definition of admissible models or a free predicate that computes the solution.

### Independence, consistency and necessity

1. Exhibit a nondegenerate model of $B\cup\Sigma$ and explain any relative consistency assumptions. Demonstrate solvable, unsolvable and differently priced examples where the intended theory calls for them.
2. For **each** $A_i$, give a model
   $$
   M_i\models B\cup(\Sigma\setminus\{A_i\})\cup\{\neg A_i\}.
   $$
   Specify every sort, map and relation. Verify every remaining axiom under all required assignments and show the explicit failure of $A_i$. For a schema distinguish dropping the whole schema from dropping an instance. Publish the model-by-axiom truth matrix with justifications.
3. In parallel try to prove $B,\Sigma\setminus\{A_i\}\vdash A_i$. A valid derivation defeats independence. Reconcile conflicts at the first divergent definition or inference. A failed search on bounded models proves no general independence. If the theory changes, recheck affected models, derivations and translations under the new version.
4. Independently test **operational necessity**. Which conclusion breaks if the axiom is removed? Give a separating model or prove the conclusion survives. For a primitive symbol, seek two expansions of the same reduct with distinct target judgments, or define the primitive from the others. State exactly what the example shows.
5. Distinguish independence of this axiom list, indispensability for a theorem, nondefinability of a primitive, and uniqueness of a cost representation. Do not claim a smallest possible theory without fixing a comparison language and proving a lower bound. Conjoining axioms can change the count for free.

### Joint sufficiency

Freeze the scope independently of the axioms. The theorem must quantify over a stated class that extends beyond the development examples. For each class $\mathcal D$ define a translation $E$ from native problem descriptions and a budget map $\phi$. Aim to prove, for every native instance $I$ and budget $b$,

$$
\mathrm{Sol}_{\mathcal D}(I,b)\ne\varnothing
\quad\Longleftrightarrow\quad
\mathrm{Sol}_{\Sigma}(E(I),\phi(b))\ne\varnothing .
$$

Define the left side independently in native terms. Define the right side by the proposed rules. Give actual maps on witnesses in both directions. Show why translation preserves lawful information, representations, permissions, intervened resources, valid evidence, goals and quantifier order. Identify any nonconstructive step. Demonstrate that mapped solutions can be decoded and can still solve the native task. Account for overhead in each direction. For exact prices, prove both inequalities and account for missing budget levels, setup costs, unattained infima and infinity. For several resources use the feasible upper sets or Pareto fronts. Distinguish evidence cost, computation, proof length, controller memory and physical expenditure.

Prove the promised implications for negative instances and separately transport any claimed finite, checkable certificates. Infeasibility alone need not produce one. If claiming a characterization of all abstract models, also prove a representation theorem in the reverse direction or delimit the image. If claiming deductive completeness, specify a proof calculus and prove its soundness and appropriate relative completeness separately. Distinguish these from recovering the historical corpus. State any choice, compactness, classical logic or other background principles on which the proof depends.

Test the following classes with an infinite family, a positive example, a failure and a sharp boundary wherever possible.

| Native domain | Required separation |
| --- | --- |
| Logic and proof | Truth in a structure, formal derivability, proof search and bounded proof length |
| Computability and construction | A witness for each input, a single effective selector, and the cost of representing inputs and outputs |
| Independent mathematics, such as convex geometry, analysis or combinatorics | Local compatibility, global existence, constructive recovery and a lower bound in the domain’s own parameters |
| Original PC and PC-X | Observational equivalence, identification after specific interventions, certification and one admissible policy across all completions |
| Dynamic control and AI governance | A fixed hidden world versus a changing adversary, safety versus useful completion, and finite success versus indefinite obligations |

Explicitly compare $\forall x\,\exists y$ with $\exists s\in\mathcal S\,\forall x$ where the second statement requires the output or behavior of one lawful $s$ to work on $x$. Exhibit a case in which the desired fact cannot be identified but a common action succeeds, and a case in which identification succeeds but permission or resources prevent action. Recover the T31–T40 conditional governance objective under its actual assumptions. Keep faithful modeling, enforcement, internal objectives, stakeholder rights and societal outcomes distinct.

## 5. Try to defeat two existing proposals

The optional kit includes `REGISTER-SEED.csv`, an index of 119 pinned rows for orientation. Reconcile it with the actual registers and add original PC, T0, clauses, aliases and any missing results. If present, read `PC-X-Solvability-Basis.md`, `PC-X-Common-Answer.md` and `pcx_cost_check.py` in the kit. All are unadjudicated leads. The following tests are required even if the notes are absent. The proposed general theory may supersede both.

### A. Local obstructions and exact prices

Let $P=\prod_{i\in\mathbb N} A_i$ with nonempty finite discrete alphabets. For each integer budget $b\ge0$, let $P_b\subseteq P$ be the admitted candidates and $C_{d,b}\subseteq P_b$ those satisfying demand $d$. Both families grow with $b$. Include every coordinate commitment $[i=a]$ among the requirements. For any collection $S$ let $K(S)$ be the least common feasible budget, or $\infty$. Put $c_0=K(\varnothing)$ and

$$
J=\{(F,K(F)):0<|F|<\infty,\quad K(F)>\max_{G\subsetneq F}K(G)\}.
$$

Prove or refute the equivalence of budgetwise closedness of all $P_b,C_{d,b}$, a finite subcollection witnessing each failure at a fixed budget, and the identity for every $S$

$$
K(S)=\sup\left(\{c_0\}\cup\{w:(F,w)\in J,\ F\subseteq S\}\right).
$$

Specify whether uniqueness holds only for the stated finite-support supremum representation. Test inconsistent commitments, empty admission, infinite prices, nonclosed classes, omitted commitments, infinite branching, and changes of budget order. Separate a finite obstruction at every finite budget from a single finite obstruction at all budgets. Try a family with unbounded finite prices. Distinguish full knowledge of $K$ from an effective test for extending a partial solution.

Give the strongest reduction to existing compactness and order-theoretic results first. Then seek something stronger. Derive obstructions **from the generating rules** with size or discovery bounds in the original description, show how to extract a witness at optimal cost, or prove why one of these objectives is impossible. Compare against exhaustive enumeration with its true input size. Determine whether the obstruction system for two separately solved tasks determines that of their composition. If it does not, construct two systems identical on the proposed invariant but differing under the same external task. State exactly which shared choices, interfaces or histories were forgotten. Seek a sufficient enrichment and prove a necessity result for the information it adds.

Mandatory boundary test. For all program indices $e$ and times $t$, require a total computable binary function $s$ to disagree at $e$ with $M_e(e)$ if that program returns a bit within $t$ steps. Verify finite satisfiability, failure of a common computable solver and the distinction from unrestricted mathematical functions. Vary the program-length and runtime restrictions separately. Test effective selection from a nonempty closed class as a separate issue. Identify what kind of oracle or representation would restore construction.

### B. Common answers, receipts and strategy conflicts

Take a finite set of labels $X$, finitely many worlds over those labels and a promise $B\subseteq X$. A deterministic solver may buy passive reusable tests of a fixed world with nonnegative integer costs. When it stops buying tests it sees one free final receipt and must give a common answer for all remaining compatible worlds. Answers belong to a fixed family of nonempty sets whose largest finite inclusion-minimal empty intersection has size $k\ge2$. Let $f(B)$ be the least worst-case test cost.

Test the proposed realization theorem for entire integer-or-infinite tables with $f(\varnothing)=0$. Is a table realizable, allowing a finite auxiliary world construction and keeping the answer family fixed, exactly when every finite list satisfies

$$
 B^k\subseteq\bigcup_j A_j^k \quad\Longrightarrow\quad f(B)\le\sum_j f(A_j)?
$$

Include tuples with repetitions. Attack the global realization across all promises, the all-zero branch, free tests, unit-bit implementation, and hidden dependence on the promised set. Test irreversible actions, no receipt, exclusive menus, permissions and composition. Audit any asserted signal comparison, coloring equivalence and Ramsey consequence separately. Price the auxiliary encodings.

Separate the Helly number of terminal answers from the size of a minimal conflict among strategies. With $n$ labels and an independent bit, a unit query at $i$ returns the bit only on label $i$ and zero otherwise. A demand for label $i$ requires correctness on both bit values there. Check all proper subsets and the full set at budget $n-1$. Explain why this example does or does not obstruct a general local-to-global theory.

### C. A precise candidate for a transfer theorem

Fix a class of components, a typed interface and a class of permitted contexts $H$ independently of the proposed invariant. Write $H[P]$ for installing component $P$ in that context. Try to derive an invariant $I(P)$ from the component’s native rules such that, for components with a common interface,

$$
I(P)=I(Q)\quad\Longleftrightarrow\quad
\text{for every allowed }H,\quad K(H[P])=K(H[Q]).
$$

Each context must be allowed to impose competing demands through the stated interface. Require an explicit composition rule for the invariant, a construction of a distinguishing context when the invariant differs, and bounds on its description or the size of that context. In the effective case ask for an algorithm. Defining the invariant as the right-hand side, or listing the answers for every possible context, disqualifies the proposed construction. Test whether the same invariant transports witnesses or only prices. Compare with full abstraction, contextual equivalence, automata minimization and compositional game semantics. Try this on two independently motivated mathematical classes. If this conjecture fails, preserve the original ambition and investigate a corrected transfer principle.

### D. The decisive cross-domain test

Before unsealing the held-out problem, freeze one proposed theorem that predicts a native consequence outside the PC-X corpus. State the consequence in the receiving field’s standard vocabulary. Prove it by the basis, then commission an independent direct proof or counterexample without PC-X. Compare hypotheses, constants, effective content and asymptotics. Check if the translation has done all the difficult work. An existing theorem recovered faithfully supports scope. A genuinely stronger consequence or a sharp separation supports a claim of significance.

## 6. Attack every result and investigate priority

For each statement, freeze a version before testing. Give every direction of an equivalence its own proof obligation. Attack hidden quantifier swaps, dependence on future observations, empty or degenerate models, information leakage, nonuniform advice, illicit choice, free preprocessing, invalid changes of representation, omitted setup costs, and confusion between actual and certified success. Check edge cases and independently attempt stronger and weaker versions. For every essential hypothesis, remove it while holding the others fixed and seek the smallest failure. State whether minimality was proved or merely searched.

Register counterexamples under immutable IDs. A repair gets a new ID, the hypothesis change, the price paid in generality, an explicit regression test, a fresh attack and a fresh priority check. Retain unresolved objections. No majority vote or confidence score can close a proof gap.

### Priority review

Search current primary literature in the native vocabulary of each field, including earlier terminology, equivalent dual formulations, later generalizations and citation chains. Search for the strongest theorem that would make the candidate an immediate corollary. Start with these leads and follow the mathematics further.

- Compactness, finite character, closure systems, Helly theory, obstruction sets, ordered and weighted representations, and constraint satisfaction.
- Proof theory, reverse mathematics, model theory, constructive choice, Medvedev and [Weihrauch reducibility](https://arxiv.org/abs/0905.4679), [closed choice](https://arxiv.org/abs/1002.2800) and information-based complexity.
- [Drucker on multitask efficiencies](https://arxiv.org/abs/0808.2662), [Javdani et al. on decision making](https://proceedings.mlr.press/v33/javdani14.html), query and certificate complexity, decision regions, exact covers, adaptivity and resource-sensitive composition.
- [Games with imperfect information](https://arxiv.org/abs/0706.2619), supervisory control, synthesis, viability, statistical decision theory, causal identification and AI control.
- For the T40 comparisons, recheck [Ko’s paper](https://eccc.weizmann.ac.il/report/2022/122/) and [Gerbner and Keszegh’s tree-search result](https://arxiv.org/pdf/1104.5098#page=7). Verify the precise theorem statements, hypotheses, cost metrics, round conventions and both proposed reductions.

For every result log search dates, queries, accessible primary sources, theorem numbers or pages, editions, exact variable and assumption translations, reduction attempts in both directions and the residual mathematical claim. Cite unresolved access limitations. A failed reduction leaves a question open. Establish a strict separation by a proof or a separating example when possible. Distinguish known, immediate consequence, independent rediscovery, synthesis, strict extension, candidate novelty and priority unresolved. No search can certify absence from all literature.

### Significance review

Make the underlying question important enough to interest mathematicians outside AI. Then evaluate the **answer** independently. Have a skeptical reviewer write the shortest proof using established theory alone. Require a second reviewer to explain what can now be proved, constructed, bounded or ruled out that the closest prior theorem did not provide. Compare like assumptions and full costs. Identify a concrete beneficiary, an independently verified consequence in the receiving field and the strongest objection. Claims about universality, venue quality or priority require their own evidence. If the strongest result is a known theorem in a useful language, say exactly that and isolate the next unresolved step.

## 7. Verification and replication

For every experiment, preregister the precise proposition tested, finite ranges, generators, expected failure cases, independent comparator, resource cap and falsification condition. Keep seeds, versions, commands, raw outputs and minimized discrepancies. Use the existing checker only as one implementation. Verify at least the following.

- Enumerate small structures and independently validate every finite independence witness. Mutate each witness so a required condition fails and confirm rejection.
- Compare direct enumeration of lawful solutions with the proposed criterion, checking both outcomes and costs. Include hidden setup costs, incompatible commitments, infinite-price examples, and tasks with the same marginal data and different joint behavior.
- Recheck the two proposals, their adverse examples and the held-out prediction. Rerun relevant historical experiments when importing their results. Document exactly which historical cases were re-executed.
- Mechanize the central proof steps and countermodels in an available proof assistant where feasible. List the exact statements checked, imports, trusted axioms and uncovered informal bridges. Inspect dependencies for assumptions equivalent to the goal. Admit no placeholders in a verified claim. Test the correspondence between the encoding and the native statement.

Finite tests establish finite facts within their ranges. Preserve the distinction between executable checks, checked mathematical proofs, independent agent review and external human review.

## 8. Delivery and decision

Maintain a reproducible local record. Use human-readable Markdown for arguments and machine-readable tables for coverage and status. Write the following outputs, adapting filenames only to avoid collisions.

| Output | Required material |
| --- | --- |
| `WorkPlan.md`, `Path.md`, `JOBS.csv` | Current phase, evidence paths, frozen versions, agent assignments, adjudications, blockers and exact restart point |
| `sources/` | Source pins, original PC inventory, T0 ruling, aliases, dependency graph, per-result reconstruction, experiments and unresolved rows |
| `basis/` | Native challenges, language, axioms, rival theories, model class, independence matrix, redundancy proofs, consistency and necessity |
| `results/` | Separate versioned statements, proofs, attacks, adjudications, counterexamples, repairs, domain translations and recovered results |
| `PRIOR-WORK.md`, `SIGNIFICANCE.md` | Theorem-level comparisons, strongest alternative proofs, residual contributions and outside-field assessment |
| `verification/` | Runnable checks, proof artifacts, blinded reports, independent replications, environment record and a single documented replay command |
| `MAIN-THEOREM.md`, `FINAL-REPORT.md` | Standalone account of the strongest surviving theorem or obstruction, exact assumptions, worked example, proof, limitations and next open problem |

Run the replay command in a clean local environment. Reconcile every expected source row, axiom and result ID with actual evidence. Report completed, failed, unverified and pending counts separately. Include an integrity manifest for the final evidence. If interrupted, save durable state and resume from the last verified dependency. Do not silently downgrade a required job to a future plan.

Open the final report with the strongest defensible answer to the main ambition in plain English. Then state the central result formally. Give distinct verdicts for consistency, each axiom’s independence, joint sufficiency by domain, recovery of PC and PC-X, effective construction, sharp resource bounds, impossibility certificates, novelty and significance. Make every claimed scope restriction visible. End with the first exact mathematical obstacle separating the proved result from the full ambition, and the most informative next test.

**Begin now.** Inspect the source objects, create the register, launch the first independent agents and pursue the strongest defensible mathematics. A decisive refutation is a valid outcome. Never assume the proposed basis is correct.
