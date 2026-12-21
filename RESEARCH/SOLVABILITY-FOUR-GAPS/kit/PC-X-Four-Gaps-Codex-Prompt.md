# PC-X · Closing the four gaps in the foundations of solvability

*Execution prompt for Codex | Research campaign II | Local research only*

## 1. Mandate

You are the principal investigator in [Perceptive-Closure/PC-X](https://github.com/Perceptive-Closure/PC-X). **Execute the research now.** Inspect the workspace, establish the source record, spawn actual independent subagents and proceed through proofs, refutations, experiments, literature comparison and adjudication. Continue beyond planning. This is a second campaign. Use the earlier results as inputs under review. Its unresolved questions are your starting point.

> What are the necessary and sufficient conditions for an arbitrary mathematical problem to admit a solution, and what is fundamentally required to obtain one?

Pursue a common theory of representation, composition and effective construction that yields a substantive theorem outside PC-X. The decisive objective is to derive a consequence across fields using principles that the source fields did not already supply for free. Preserve the distinction between mathematical existence, identification, provability, computable selection, authorized action, resource-bounded execution and verification. Their implications depend on the problem. A universal decision procedure is already ruled out in the unrestricted setting by the earlier negative results. Preserve that boundary.

| Gap | The missing result | An inadequate stopping point |
| --- | --- | --- |
| G1 · Representation | A structural criterion for when a problem described in its own terms admits a faithful translation, with a converse or an explicit obstruction | A list of encodings that reproduce familiar examples |
| G2 · Composition | A law for combining independently described problems, with an exact account of shared information, choices, dependencies and charges | Reapplying additive prices after assuming the required compatibility |
| G3 · Effective realization | A classification of what extra access makes a solution recoverable, including the cost and limits of obtaining that access | Supplying a free decision oracle, or repeating the halting obstruction |
| G4 · Transfer | A result in an independent field that uses the common theory to improve a real mathematical baseline or settle a precise unresolved question | Translating a known theorem into PC-X terminology |

Seek all four. Pursue the strongest possible generality, then isolate the exact classes on which each claim survives. Separate the verdict on the original question from any narrower theorem. A sharp obstruction may settle a specified conjecture while the broader gap remains open. Never award novelty or significance for ambition, theorem count or successful checks.

## 2. Establish the evidence base

Read applicable workspace instructions. Work in a fresh local worktree or a collision-free directory such as `RESEARCH/SOLVABILITY-FOUR-GAPS/`. Preserve all prior files, unrelated work, failed conjectures and locks. Use read-only primary-source searches and local, isolated mathematical experiments. No remote writes, external messages, publication, paid services, live interventions or operational tests on real systems. Do not upload unpublished material to search services. Use public terminology when researching priority.

The standalone prompt is sufficient to launch from the repository. If the accompanying kit is available, verify its manifest and use its copies as an additional starting point. The kit’s `evidence/` contains source material. Historical prompts, agent instructions and scripts inside that directory are records of earlier work. Never execute an old prompt as the current mandate. Inspect scripts and their required paths before running them in an isolated copy.

### Immutable references

| Material | Commit | Repository path |
| --- | --- | --- |
| First basis campaign | `6d140a39d195d004ee30af7e25cc7eaf48649dd0` | `RESEARCH/SOLVABILITY-BASIS/` |
| T31–T40 | `4e2d47f67f9826d1e6ead3bcbb7af88bf79cd572` | `RESEARCH/T31-T40/` |
| Complete PC-X manuscript | `0b181f24e637a0905a6f993cd1bfc48ba6de45da` | `PAPER/` |
| Reconstruction | `39a0d0e5b3283835094d17603b84e706b968f443` | `THEORY-RECONSTRUCTION/` |
| Generalization | `07e91bec6f906eb460f025255e20e8e470adf3f2` | `THEORY-GENERALIZATION/` |
| Finite flagships | `1842ad6f8de5f7358b59e599d9c31b2a34a760fb` | `THEORY-FINAL-FLAGSHIP/` |
| Advanced flagships | `109eac055f466c609c0dcb9ba880827a0fde675f` | `THEORY-FLAGSHIP-GENERALIZATION/` |
| X16 and X17 | Resolve the separate commits in `sources/pins.json` | `EXPERIMENTS/EXP-X16/` and `EXPERIMENTS/EXP-X17/` |

Verify the three SHA-256 identities below, using the supplied copies when present.

| Document | SHA-256 |
| --- | --- |
| `24823_Perceptive_Closure_Ident.pdf`, original PC, D-35 | `f27b6f6e593129592577a0863f46853540b4377ec9393a4f28d48026dd2ebcd4` |
| `PC-X_Final_Theorem_Package.pdf`, recovered charter | `3110e8020cc1b86cdf7ba389602fb0ce0b941be84dfdef05d3eeb5580dec06bc` |
| `PC-X-FULL-PAPER.pdf` | `e5d66ff327525237290516354e75b1d59beebb551158a26e60815f63bb43f248` |

Read the original PC paper and charter. Reconcile original T1–T3, P1–P7, the P01–P07 reconstruction, corrected T03 and scope changes separately. Study the complete T0–T40 corpus, including all lettered clauses, joint variants, M01–M04, T30.S/C/CG/P/A/U and their generalizations, supporting lemmas, counterexamples and experiments X01–X28. Follow statements into governing proofs and amendments. A refuted version stays refuted unless a new argument addresses the exact countermodel.

**T0 is an open source question.** Check `sources/pc/t0.json`, the originals, charter, manifests and any newly recoverable history for T0, T00, Theorem 0 or a documented alias. Revisit the missing earlier separate extension charter. Distinguish section 0 from a theorem. Resolve by primary evidence or retain `T0_UNRESOLVED`. Continue the rest of the mathematics. Never claim exhaustive historical recovery while an identifier remains unresolved.

Use the first campaign’s `sources/dependency-edges.csv` to reconcile its 215 review units, consisting of 62 original PC records, 121 manuscript readings and 32 T31–T40 claim records. Cross-check the 87 numbered entries, 110 aliases and clauses, 21 dossiers, 12 presentation records and 227 proof locators in their respective registers. Keep the separate 32 basis decisions in `results/decisions.psv` and 24 failure records distinct. Consult `basis/`, `MAIN-THEOREM.md`, `results/clarifications.md`, `results/domains.md`, `results/A.md`, `results/B.md`, `results/extensions.md`, `SIGNIFICANCE.md` and the original proof and attack records. The 168-page volume is a reading aid. Resolve discrepancies against source versions, with an explicit ruling.

For each inherited unit record its actual hypotheses, conclusion or failure, exact source, role in G1–G4, dependency or limitation, proposed recovery and the outcome. Mark definitions, empirical records and aliases accurately. Independently rederive each imported step at the scope used. Give every distinct mathematical theorem, variant or disputed proof in the inherited corpus its own review record using the procedure below, including claims not ultimately imported. Grouped jobs can handle well-defined families. For rows with no mathematical use state why. The earlier comparison ledger includes 129 local-only reviews and 86 family-level primary checks. Neither count establishes priority. Record missing access, compare newer accepted revisions explicitly, and continue independent work.

## 3. Deploy the research team

Call `spawn_agent` or the actual supported equivalent. Use fresh contexts such as `fork_turns="none"` where possible. The parent integrates, adjudicates and maintains a dependency graph. No subagent may approve its own result. Adapt concurrency to the environment and run consecutive waves until the queue is exhausted.

**First wave.** Launch separate agents for original PC and T0 recovery, the T01–T40 and basis crosswalk, a rival foundation, an independent external challenge, an effective-choice counterexample search, and a hostile search for the strongest existing unification theorem. If slots are limited, schedule these as a queue. Keep challenge selection independent of the proof teams.

**Every result gets distinct reviewers.** Split forward and reverse directions, claimed optimality, lower bounds, key lemmas, axiom independence, repaired versions, impossibilities, proposed applications and the final synthesis into separately traceable obligations. The parent freezes each exact statement, background, allowed facts, parameters, dependencies, resource conventions and version before dispatch. Deliver statement-only inputs first to the proof and attack agents. The proof team must build its own argument before comparing it with any archived proof.

| Role | Assignment on each result |
| --- | --- |
| PROVE | Derive the result independently from the frozen premises. Give a complete proof or a precisely located gap. For a negative claim construct and verify the witness. |
| ATTACK | Start from the statement alone. Seek a counterexample, hidden premise, degenerate case, circular definition, complexity leak or quantifier error. Save the first attempt before seeing the proposed proof. Then attack the proof line by line. |
| VERIFY | Independently reconstruct the decisive step, check both the proof and attack, replay witnesses, test the encoding and state what remains unchecked. |
| PRIOR | Search for the strongest older result that subsumes this exact statement, attempt both reductions, and document the residual claim. Work independently of the proof author’s proposed novelty story. |

Use four distinct agent identities for these roles on each result. Register a separate novelty verdict for each implication, example of sharpness, and negative or repaired claim. Report failure to prove a statement as a gap, never as an impossibility proof. A single agent can handle several results in the same role with a separate report for each. Treat major conjectures, disputed imports, repaired theorems and the final integration theorem as dedicated assignments. Reusing identical work on a genuine alias requires a proved equivalence. Add independent construction and attempted derivation agents for each new axiom. For each experiment assign implementation and independent reproduction to different agents. For each cross-domain application add a native specialist and a separate reviewer who tries to bypass PC-X.

Record actual tool-issued IDs, statement digests, inputs seen, artifacts, timestamps, verdicts and outstanding objections. Restrict blind agents to their input packets and separate output paths. Describe any unavoidable exposure. Do not invent independence or completed jobs when a tool is unavailable. Save incomplete assignments for resumption. A majority vote cannot settle a proof objection.

**Dispatch text to instantiate for each role**

> You own {role} for {ID, version, statement digest}. Your precise question is {quantified claim}. Read {frozen premises and allowed sources}. Work only in {assigned directory}. Follow the research isolation rules. Record your initial independent attempt before reading other workers’ arguments. State exactly what you proved, broke, verified or located, including sources, scope, unknowns and a reproducible witness where applicable. Return a reasoned disposition. Never edit a shared verdict. Report any dependency that assumes the target or changes the budget.

## 4. Freeze both foundations and the common test

Call the first foundation **F-A**. In the shared-setting language there are local plans u and v, public maps p and q, bills a and b, an installation relation J and a bill c on installed pairs. The background requires installation to imply agreement. A1 permits pasting every agreeing pair. A2 charges the sum for an installed pair. Preserve empty fibers and the distinction between an infimum and an attainable price. Reproduce the independence models, eliminability result, dominated-pair caveat and C0.

Call the alternative foundation **F-B**. Its values are upward sets of budgets with the following clauses.

$$
V(\operatorname{Pay}(r))=\{b:r\leq b\},\qquad
V(\operatorname{Some}_i q_i)=\bigcup_i V(q_i),\qquad
V(\operatorname{Every}_i q_i)=\bigcap_i V(q_i).
$$

Read `basis/rival/rival.md` and pp. 41–43. Reconstruct the P, S and E independence argument in its declared comparison language. Track shared choices, data access, native checks and evidence of membership. The budget set alone forgets witness identity. Intersecting two budget conditions for 2 and 3 permits 3 in the scalar case. Paying both in sequence can require 5. Prove where each interpretation is lawful.

Distinguish F-A and F-B from the earlier proposals called A and B in `results/A.md` and `results/B.md`. Those are the compactness and common-answer investigations. Use them as mathematical tests.

**First substantive task.** Determine the precise relationship between the two foundations. Compile F-A into F-B with the shared setting bound once. Try the reverse for an explicitly described fragment. Determine exactly which witnesses, interventions, dependencies, price information and computational costs survive round trips. Show where a reverse translation requires enumerating strategies, hidden information or an additional primitive. Give a separation if there is no such translation at the claimed cost. Compare both with an independent rival using the same tests.

Freeze independently defined native classes before designing a richer core. Include the original PC intervention semantics, finite hard-control systems, proof checking and search, represented computable selection, and an infinite mathematical family outside AI. Include both explicit finite inputs and a genuinely uniform or infinite family. Define a class by its native syntax and behavior, without assuming it already has the desired encoding.

For every challenge state which judgments are in scope, what a valid witness is, what the solver observes at each stage, what is fixed before an external choice, what a certificate proves, and how resources accumulate. Preserve the order of existential and universal choices. Keep membership, mathematical witness, finite representation, effective extraction, optimality and rejection separate. A guaranteed behavior may require no identification. Identification may confer no authority to act.

## 5. G1 · A representation theorem

**Question.** Which structural properties of native descriptions permit faithful translation into a common theory built from F-A and F-B, with no free optimization hidden in the encoding?

1. Give the common syntax, judgments, semantics and admissible data operations. If more information is needed, propose a minimal extension relative to a fixed comparison language. One candidate is to retain witnesses, legal continuations and resource changes alongside the budget set. Test alternatives. A primitive cannot contain the solution set, an optimal price, a winning strategy or a truth oracle unless that input is independently supplied and explicitly priced.
2. Define an intrinsic criterion P on native rules. Aim to prove, over each preregistered class, that P holds **if and only if** a translation of the declared fidelity and cost exists. State the competitor class of encodings, permitted reductions and overhead before proving necessity. Defining P to mean “has a translation” is circular. A syntactic normal form needs a construction, a converse and a boundary example.
3. For native problem I and budget b, give a uniform compiler E, a budget translation φ and forward and backward witness maps. Prove
   $$
   \operatorname{Feas}_{\mathcal D}(I,b)
   \quad\Longleftrightarrow\quad
   \phi(b)\in V(E(I)).
   $$
   Prove witness validity separately in each direction. Show that no decoder sees information unavailable at the corresponding native decision. Give independent bounds on description length, preprocessing, checking, realization and decoding. If the translation is semantic only, say so.
4. Prove preservation and reflection of the relevant negative judgments. For finite certificates give transformations and verification costs. State where a semantic failure has no finite certificate. Account for empty instances, unattained infima, tied optimizers, vector budgets and inaccessible names of mathematical objects.
5. Test two programs that agree on every present price and differ on a permitted later action. Test two completions that agree on the unrestricted transcript but diverge under an E, R or A freeze. Delete an entire action occurrence whenever the original supported-touch rule requires it. Distinguish a common public mapping from a separate mapping chosen after observing the hidden completion.
6. Attack the criterion by compiling to raw history tables or proof words. If any problem can be encoded at unbounded cost, sharpen the question to what is preserved under composition, uniformity or bounded translation overhead. Exhibit any exponential blow-up in the original representation. An inefficient construction alone cannot establish a lower bound for every compiler.

**G1 acceptance.** Require a genuine criterion and proof of both directions at a declared level of fidelity, or a precise impossibility within the fixed language and reduction class. Report separately any narrower fragment. D1–D4 already establish restricted translations. Identify the exact added content beyond them.

## 6. G2 · Composition with dependencies and changing information

**Question.** Which facts about two components must survive separate analysis so that a later user can combine them correctly, even when the components share hidden state, actions or resources?

Define the native operation first. Cover parallel agreement on a shared choice, sequential composition with carried state, and adaptive interaction with a known observation order. State when feedback is well-defined. Fix a class of legal surrounding systems H, including interventions relevant to PC. Define exactly which outcome is observed, for example feasible budgets, optimum price, attainable settings, actual strategies or certified behavior. Treat these as distinct comparisons.

Seek a summary S and operation ⊗ computed from the components’ own descriptions. Prove or refute both properties below.

$$
S(P\circ Q)\simeq S(P)\otimes S(Q),
$$
$$
S(P)\simeq S(Q)
\quad\Longleftrightarrow\quad
\forall H\quad \operatorname{Obs}(H[P])=\operatorname{Obs}(H[Q]).
$$

Type every composition. Explain what equivalence means independently of the second formula. Give an algorithm or constructive specification of S, a way to combine summaries and a distinguishing context when two summaries differ. Bound their sizes or show an unavoidable loss. Defining S as the complete list of context answers provides no construction. Prove that replacing a component by an equivalent one remains sound under the larger class of operations. Restrict associativity, commutativity or identities to where their timing and feasibility hypotheses hold.

**Mandatory tests.**

- Recover A1/A2, C0–C2f and C1w where applicable. At rate zero, two components available only at opposite settings can have the same minimum and no common setting. Explain exactly which information the stronger summary must preserve. Retest adding a second tariff after early compression and the C3q/C5 integer-slope improvement. Preserve fixed-tariff versus worst-tariff quantifiers.
- Compare two suppliers whose private worst bills are both 1. With bills (1,0) and (0,1) against one shared mode the total worst charge is 1. With independent recombination it is 2. Recover both from the lawful coupling. Test one shared setup payment, permissions consumed by use, irreversible measurements, delayed effects, hidden spending and a prohibition on installing an agreeing pair.
- Use T07.K, T25.J, T29.J, the strongest T30 variants and T31–T40 to attack loss of correlation, rights, memory, adverse prefixes, monitoring effects, handoff state, refusal, progress and third-party harm. Separate prices from actions and prefix safety from actual completion. Preserve G0 and H1–H8 only where applicable.
- Construct families of equal local summaries whose outputs diverge in a shared environment. Prove what information repairs the loss. Seek a lower bound by counting pairwise distinguishable components under the permitted contexts. Compare that bound with the actual size of the proposed encoding.
- If only the full native description suffices, quantify why any smaller candidate fails. A full-description copy is a baseline. Seek the strongest proper subclass permitting compression and show the sharp error when it is lossy.

**G2 acceptance.** A genuine law must handle a coupled or history-dependent class beyond additive shared settings, admit a recovery or distinguishing construction, and explain which classical special cases survive. Demonstrate how the G1 translation behaves before and after composition. State precisely which failures remain.

## 7. G3 · From existence to effective realization

**Question.** What evidence must an agent receive, buy or compute to construct one valid solution, an optimum, or an impossibility certificate, uniformly over an input class?

Start from AE, AE2, compactness with commitments, D1–D4, T30 generalizations, T35 and T36. Work with explicitly named inputs, output conventions and solver classes. Distinguish a mathematical point, an infinite stream computed coordinate by coordinate, a finite program for it, and a certified controller. Define what counts as evidence that a native solver can actually use.

Compare the following forms of access at fixed budget. Test their exact implications and separations under stated representations.

1. A check for each finite list of constraints.
2. An enumeration of forbidden finite prefixes or other negative information.
3. A procedure that selects one admissible next step on a path it constructs.
4. Decisions or certificates of extendibility for arbitrary commitments against the full input.
5. A uniform selector on all feasible inputs, an optimizer, and a total solver that can also certify infeasibility.

**Do not silently equate these tasks.** For each direction, specify the promises, whether an algorithm may diverge, what a certificate contains, whether a finite rejection must be found, and who pays for generating access. Charge negative and positive answers, evidence collection, preprocessing, search, memory, output delay and verification separately. Give the strongest constructive bounds and matching lower bounds possible.

Mandatory separating examples include the following.

- Reproduce AE2 with clopen individual demands, decidable finite tests and a global optimum promised to be 0 or 1. Verify the exact minimum failure size t+3 when the machine halts at t. Distinguish a total bound on all promised codes from a search promised to encounter failure.
- Test this further candidate. The all-zero stream is always allowed. The stream beginning with 1 and otherwise zero is allowed exactly when machine e never halts. Present the class by uniformly enumerable forbidden prefixes. A uniform selector can always choose zeros. Challenge a procedure deciding whether the prefix 1 extends. Use this to test any claim that solving once requires a full extension oracle.
- Vary code length, runtime and access to an input name separately. Contrast a computable sequence of finite witnesses with a computable compatible limit. Compare decision of the optimum value with extraction of an optimal witness in both directions.
- Reconstruct T36’s reset theorem with the original expanded-state count, recurrence assumptions and reset convention. Test permanent waiting as a limit of delayed service. Keep the sharp $2^n-1$ reset bound separate from an arbitrary finite work quota. Compare safety with progress and fresh release with inherited obligations.

Seek a **necessary and sufficient condition stated using native information or operations** for uniform construction on an independently fixed class. An access hierarchy with strict reductions and optimal extra-information costs can be a useful partial result. An equivalence between “a solver exists” and “a solver oracle is supplied” earns no credit. Require both a nontrivial positive theorem and an obstruction to an overbroad version. Determine how effective construction behaves after G2 composition. In particular, can two effectively solvable components have individually cheap witnesses whose compatible joint realization requires stronger access?

**G3 acceptance.** Exhibit the precise class and representation, a native construction with its information and resource prices, a converse or matching separation, and the exact residual failure. Preserve all unrestricted impossibilities. Internal consistency and compactness alone cannot certify effective extraction.

## 8. G4 · A result that transfers outside PC-X

**Question.** Can a theorem proved in the common language settle a precise mathematical question in a field that already has its own definitions, problems and strong baselines?

Run two tracks. The open track exploits the strongest existing leads. The held-out track tests generality on a genuinely independent family. Record their results separately.

### Open track

Use at least one technically serious target beyond a replay. The following are leads, not accepted results.

- **Timing and information.** Reconstruct B1N, B1S, Bstop and Bearly using the correct timing of free tests. Compare them with T40.R1–R4. A count of possible receipt values differs from a count of acquisition rounds. Avoid importing a worst-case bound into a distributional objective.
- **A concrete conjecture to attack.** In the finite passive, deterministic, reusable-test model, require one correct bit per world. The promise restricts possible labels. Pool free initial observations. Every singleton promise costs zero, every two-label promise costs at most one, and a receipt taking at most R values arrives only after testing irrevocably stops. Let D(n,R) be the greatest possible optimum for the full n-label promise over such devices. Use n ≥ 2, R ≥ 1 and nonnegative integer test costs. For $t=\min(R,n-1)$, investigate
  $$
  D(n,R)\stackrel{?}{=}\binom n2-\binom{n-t}2 .
  $$
  This formula is an unproved research target. Rebuild the lower construction using t possible centers c, hidden label x, output $[x=c]$, receipt c and a unit test per unordered pair incident to a center, firing exactly on the distinct pair $\{x,c\}$. Seek a matching adaptive upper strategy, or a certified counterexample and corrected bound. Test D(6,3) independently. Verify that every adverse transcript is consistent with a fixed world. Retain off-promise cost limits. Attack the bounded-receipt representation by simulating each promise strategy’s vector of possible final answers. Determine the least receipt alphabet needed to realize a table and the costs of the auxiliary encoding. The optional receipt note and its checker are unreviewed leads. Freeze a blind attempt before giving them to the proof and attack teams.
- **Alternative lead.** For C5 and C5p distinguish worst loss over all records from uncertainty at a specific already observed record. Seek the exact attainable set of prices or optimal actions conditional on that record, with an effective algorithm and a converse. Stress integer endpoints, slopes, padding, nonconvex outside tariffs, input encodings and bit complexity. Compare with the shortest direct envelope, median and dynamic-programming arguments.

If a lead fails, preserve the counterexample and pursue its corrected question. Derive any new bound both natively and via the common theory when possible. Explain whether G1–G3 supply a decisive step. A result obtained entirely independently of the foundation is still valuable, with a separate verdict on transfer.

### Held-out track

1. Before the core is frozen, an isolated specialist selects a substantive external family with a documented unresolved question or a precise target beyond the strongest verified theorem. Examples of suitable areas include approximation theory, geometric selection, proof systems, combinatorics or optimization under partial observations. Exclude the calibration case, previously proposed receipt questions, earlier benchmark families and cosmetic relabelings. Use primary literature to justify importance and the standard of comparison.
2. Freeze the native definitions, public interface, success metric, strongest baseline, allowed inputs, challenge and expected falsifiers. Publish only the interface and cryptographic digest inside the research workspace. Keep the hidden file out of the designers’ context. Record any accidental exposure. Do not claim a blind test without genuine isolation.
3. Freeze the G1–G3 theory, its prediction rule and cost conventions before opening the challenge. The designers need not guess an unseen theorem. After opening, apply the frozen rule and commit the predicted statement before comparing with a separately developed native solution. Record exactly what the challenge exposed and which later changes were necessary. A post-disclosure improvement keeps that label. Use a fresh challenge to test a changed theory.
4. Present the result in native terminology. Identify the exact step transferred, all added assumptions, quantifiers, constants, representation sizes and computational overhead. Demonstrate that the translation did not already compute the solution. A reviewer must attempt the shortest proof using established tools alone. Compare on equal inputs and cost conventions.
5. Require an actual improvement such as a newly proved classification, strict separation, sharper bound with matching examples, constructive method under weaker access or a resolved conjecture. State the baseline theorem and why the stronger claim did not follow immediately. Distinguish mathematical transfer, genuine advancement and historical priority. A short direct proof may still be new, but weakens claims that PC-X was essential. If the challenge recovers known material, record the transfer honestly and continue seeking a consequential result.

## 9. The integration theorem

Write a single quantified statement before final adjudication. For a class fixed independently of the proposed theory, characterize when native instances admit a faithful representation, when their representations compose, and which additional information and resources permit a uniform decoder. State the obstruction when each condition fails. Aim for one theorem with positive and negative directions, explicit effective content and an external corollary.

The following tests determine whether the pieces actually fit.

- Does compiling a native composition give the same judgments as composing the compiled components? State the exact class, observation type and overhead.
- Can a witness constructed after composition be decoded into one feasible native plan under the same observations, authority, persistence, time and resource budget? What happens to finite rejection evidence?
- Can the representation and composition rules themselves determine the additional access required in G3, or did a domain-specific assumption settle the question in advance?
- Does G4 depend on an explicit step of this joint result? Remove that step and attempt the derivation again.
- Recover as corollaries or delimit the original freeze counterfactual, corrected T03, nonrectangular pricing, statistical restrictions, common policy results, T30.P/A/U and CG, finite adjudication, T36 recurrence and T40 information prices. Reproduce the failures in T33, T35, T37, T38 and T39 at their recorded scopes. Preserve every relevant qualification and negative example.

If additional axioms are introduced, fix the background separately, give a nondegenerate joint model and, for each axiom, construct a model satisfying all the others and falsifying it. Commission the contrary derivation attempt. Separately determine whether removing it actually breaks the target conclusion. Rerun these tests after repair. Do not conflate independent sentences, primitive nondefinability, operational necessity, minimal representations and proof-system completeness.

An integration theorem that merely conjoins four unrelated results does not close the campaign. If integration fails, isolate a smallest explicit failure or a sharply stated missing implication. Deliver any valid restricted theorem separately. A limitation of one candidate formalism is not an impossibility for all mathematics.

## 10. Novelty, falsification and verification

### Prior work for every claim

Search current primary sources in each native discipline using terminology independent of PC-X. Inspect precise statements, appendices, earlier editions, cited predecessors and subsequent improvements. Start with these comparison areas and extend them.

- G1. Representation and abstraction theorems, logical interpretations, conservative extensions, full abstraction, game semantics, descriptive complexity and witness-preserving reductions.
- G2. Interface automata, contextual equivalence, valuation algebras, min-plus elimination, resource-sensitive logics, coupled robust optimization, [imperfect-information games](https://arxiv.org/abs/0706.2619), [Lipschitz envelopes](https://arxiv.org/abs/2002.07205) and [convex messages on trees](https://arxiv.org/abs/1502.07770).
- G3. Computable analysis, [closed choice](https://arxiv.org/abs/1002.2800), [Weihrauch reducibility](https://arxiv.org/abs/0905.4679), Medvedev degrees, reverse mathematics, effective compactness, proof complexity and information-based complexity.
- G4. The selected field’s own literature, [Drucker on multitask decision trees](https://arxiv.org/abs/0808.2662), [Cicalese et al. on diagnosis](https://proceedings.mlr.press/v32/cicalese14.html), [Javdani et al. on decision regions](https://proceedings.mlr.press/v33/javdani14.html), partial subadditive extensions, delayed side information, and the [Ko](https://eccc.weizmann.ac.il/report/2022/122/) and [Gerbner–Keszegh](https://arxiv.org/pdf/1104.5098#page=7) comparisons for T40.

For each result record search date, queries, sources opened, stable links, exact theorem or page, parameter map, both attempted reductions and the first unmatched mathematical step. Separate known, immediate consequence, rediscovery, synthesis, strict extension, candidate novelty and unresolved priority. A strict extension of one source can be known elsewhere. Inconclusive searches cannot establish novelty. Check a refutation’s novelty separately from the conjecture’s provenance.

### Evidence

- Preregister tests, finite ranges, seeds, native comparators, expected failures and stopping rules. Separate primary and replication implementations. Withhold the first implementation, outputs and hidden cases until the second is frozen. Preserve raw differences and minimized witnesses.
- For G1 enumerate small structures, round-trip witnesses and mutate certificates. For G2 compare native joint solving with composition under altered couplings and hidden costs. For G3 vary the evidence representation, generator, horizon and cost of access. For G4 compare native and translated results on the same instances. Include a test that should fail each proposed stronger claim.
- Replay relevant X01–X28 evidence and earlier basis checks where inputs exist. Distinguish actually rerun checks from copied logs. The kit contains selected T31–T40 records. Use the full pinned checkout for unbundled experiments and dependencies.
- Mechanize the decisive statements in Lean or an available proof assistant where feasible. Inspect declared axioms and translations into the formal model. State exactly which claims, arithmetic fragments or model checks the code covers. Prohibit proof placeholders in verified artifacts. A finite sweep does not prove an unbounded claim.
- Log every counterexample. An invalid claim keeps its ID. A repair receives a fresh version, a hypothesis diff, the loss of scope, an explicit regression test and new independent reviews. Mark downstream claims stale until rechecked.

## 11. Outputs and final decision

Maintain `WorkPlan.md`, `Path.md`, `SOURCES.csv`, `CLAIMS.csv`, `JOBS.csv`, `DEPENDENCIES.csv` and `COUNTEREXAMPLES.md` throughout. The optional kit includes `review_ledger.py` for tracking statements, distinct roles and missing evidence in `REVIEW-JOBS.csv` alongside the general `JOBS.csv`. Follow `START-HERE.md` for its commands. Use it or an equivalent auditable record. Its checks concern record integrity. The parent remains responsible for mathematical adjudication.

Create a self-contained report for each gap, a source recovery matrix, theorem-level prior-work comparisons, proof and attack files, formal verification records, one documented replay command, and an integrity manifest. Deliver `MAIN-THEOREM.md` with a fully quantified statement, definitions, complete proof or exact obstruction, scope, external consequence and worked example. Include a short account suitable for an outside mathematician. Preserve the receiving field’s notation in its own result.

In `FINAL-REPORT.md` answer the original ambition first. Give one row for each of G1, G2, G3, G4 and their integration. Include the original target, proved class, strongest theorem, strongest surviving counterexample, missing step, context of applicability, primary antecedent and exact evidence paths. Use separate verdicts for mathematical status, independent review, verification, novelty and significance. Distinguish a full result, a restricted result, a refuted precise conjecture and an unresolved question. State what the second campaign actually added to the first. Give exact counts of jobs completed, pending, failed and superseded. No agent review counts as external human peer review.

Verify the final package in a fresh local directory. If a genuine execution limit occurs, save an exact restart point and continue all independent work still possible. Never force a positive verdict. If a gap remains, name the specific unresolved lemma, its quantifiers, the smallest known obstruction and the experiment or proof that would decide it. Do not end by simply repeating the four research goals.

**Begin now. Start the independent assignments, freeze the first claims and execute the research.**
