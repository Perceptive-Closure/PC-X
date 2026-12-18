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
