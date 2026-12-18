# PC-X · T31–T40

Local extension of the [pinned manuscript](../../PAPER/README.md). All proposed identifiers refer to this research directory. Existing evidence and accepted theorems remain at their original pins.

Start with [Final adjudication](FINAL-REPORT.md), [mathematical synthesis](SYNTHESIS.md), [claim register](CLAIMS.csv), [counterexamples](COUNTEREXAMPLES.md) and [four regressions](REGRESSIONS.md). The [prior-work assessment](PRIOR-WORK.md) separates reductions from application-specific prices. [Next steps](NEXT-STEPS.md) includes the outstanding conditions for stronger claims.

## Evidence

- [Frozen prompt](instructions/EXECUTION.md), [definitions](DEFINITIONS.md), [assumptions](ASSUMPTIONS.md), [source pins](SOURCE-PINS.json) and [dependency audit](DEPENDENCIES.md).
- [87 entries](PCX-COVERAGE.csv), [index aliases](PCX-ALIASES.csv), [main-text presentations](PCX-PRESENTATIONS.csv), [21 source dossiers](PCX-DOSSIERS.csv) and [17 prior experiment records](EXPERIMENTAL-COVERAGE.csv).
- [Work plan](WorkPlan.md), [chronology](Path.md), [assignment receipts](AGENTS-LEDGER.md), [queue](QUEUE.json) and [assignment definitions](instructions/JOBS.md). Actual workers used distinct contexts and directories on one shared filesystem.
- [Reproduction commands](verification/README.md), [registered checks](verification/checks.json), [verification logs](verification/logs/) and [content manifest](ARTIFACTS.sha256). Run the following from this directory in the linked Git checkout.

~~~powershell
python -B -X utf8 verification/replay.py --finished
python -B -X utf8 verification/report.py
python -B -X utf8 verification/archive.py --tracked
~~~

## Research dossiers

Each decision links to the original statement, proof, first attack, subsequent audit, separate reconstruction and novelty assessment. Each experimental index links to the registered protocol and both implementations. Primary or independent data can sit beside its generating code. The prospective journals are in [X28 results](experiments/EXP-X28/results/).

| Research question | Decision | Experimental replay |
|---|---|---|
| Action menus under hostile proposals | [T31](theorems/T31/DISPOSITION.md) | [X18](experiments/EXP-X18/REPRODUCE.md) |
| Necessary control and information | [T32](theorems/T32/DISPOSITION.md) | [X19](experiments/EXP-X19/REPRODUCE.md) |
| Minimum assumptions and prices | [T33](theorems/T33/DISPOSITION.md) | [X20](experiments/EXP-X20/REPRODUCE.md) |
| Refusal and conditional capability | [T34](theorems/T34/DISPOSITION.md) | [X21](experiments/EXP-X21/REPRODUCE.md) |
| Replacement and rollback | [T35](theorems/T35/DISPOSITION.md) | [X22](experiments/EXP-X22/REPRODUCE.md) |
| Indefinite service | [T36](theorems/T36/DISPOSITION.md) | [X23](experiments/EXP-X23/REPRODUCE.md) |
| Compatible values and prices | [T37](theorems/T37/DISPOSITION.md) | [X24](experiments/EXP-X24/REPRODUCE.md) |
| Third-party outcomes | [T38](theorems/T38/DISPOSITION.md) | [X25](experiments/EXP-X25/REPRODUCE.md) |
| Trusted infrastructure | [T39](theorems/T39/DISPOSITION.md) | [X26](experiments/EXP-X26/REPRODUCE.md) |
| Integrated certificates and receipt timing | [T40](theorems/T40/DISPOSITION.md) | [X27](experiments/EXP-X27/REPRODUCE.md) |
| Joint prospective service | [Readback](experiments/EXP-X28/primary/OUTCOME.md) | [X28](experiments/EXP-X28/REPRODUCE.md) |

Supplementary versions are [U1](theorems/T34/UTILITY-PROOF.md), [T35 E2/N1](theorems/T35/SCOPE-v1.1.md), [T36 P3/P5](theorems/T36/SCOPE-v1.1.md), [T36 reset threshold](theorems/T36/RESET-PROOF.md), [T39 scope](theorems/T39/SCOPE-v1.1.md), [R1](theorems/T40/RECEIPT-PROOF.md), [R2](theorems/T40/ANCHOR-PROOF.md), [consistent references and R3](theorems/T40/prove/PROOF.md), [R4](theorems/T40/ROUND-PROOF.md), [R4 capacities](theorems/T40/ROUND-CAPS.md) and [R4 kernel scope](verification/Rounds.md). Read these with the [T40 amendments](theorems/T40/SCOPE-v1.1.md).

There are no production tests or remotely published deliverables in this extension. All physical claims are conditional on a specified implementation and complete support.


Two closeout clarifications govern the linked reports. See [T40 G3](theorems/T40/SCOPE-v1.2.md) for zero read cost after a paid setup and [X27](experiments/EXP-X27/CORRECTIONS.md) for policy identities and the two repaired comparison rows.
