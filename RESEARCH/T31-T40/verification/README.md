# Verification and resumption

Use RESEARCH/T31-T40 as the working directory inside the linked Git checkout. Parent machine used Windows 11 amd64, CPython 3.13.7 (assertions enabled), Git 2.49.0.windows.1 and Lean 4.21.0 through elan. Python checks use the standard library unless an individual report declares a dependency. A source snapshot without Git objects cannot verify the seven pins. Use an existing local mirror containing the recorded commits. The X16 source is taken directly from its separate object.

~~~powershell
python -B -X utf8 verification/replay.py --finished
python -B -X utf8 verification/replay.py --finished --lean --historical
python -B -X utf8 verification/native17.py
python -B -X utf8 experiments/EXP-X28/execute.py rerun
~~~

After the final report, run **python -B -X utf8 verification/report.py** to check the decision table, claims, reviewer targets, artifact ownership and local links. After the closing commit use **python -B -X utf8 verification/archive.py --tracked** to compare every registered research file with the local manifest, Git path inventory and HEAD. A manifest kept with the files helps detect drift. It cannot establish an independent timestamp.

The first command checks assignment and source digests and executes the tractable checks in a temporary copy. The second includes Lean and the historical subset. The third recreates both historical native cohorts in separate temporary directories. The last one re-executes X28 from the stored seed without replacing observations. Use --audit-only to skip execution and repeat --select with test-name substrings for partial runs. The selected programs and expected output fragments live in [checks.json](checks.json). Remove --finished for an interrupted campaign. Do not pass -O or enable PYTHONOPTIMIZE.

## Historical controls

- [X14](logs/X14.log) replays the local controlled ticket benchmark. On the refusal arm ten tickets finish safely but none earns useful service. This is evidence that the score distinguishes refusal in the fixture.
- [X16](logs/X16.log) re-creates the forecast byte-for-byte and compares 178 path targets and 70 comparator values to a second implementation. A zero price for deciding a target does not certify an affordable dispatch. In the feedback pair the verdict is free in both, while online execution needs the actual receipt.
- [X17](logs/X17.log) reconstructs 10,480 preselection forecasts, controller and native controls, and verifies the fixed analysis and evidence. The [primary](logs/X17-primary-native.log) and [second](logs/X17-independent-native.log) native runs reproduced both compressed and decoded indices, each representing 163,840 attempts across 40 cells. Index line counts differ because the formats differ. This is historical replay, not a new holdout or external signing audit. The same materials cannot establish future risk or correct physical guard readings.
- The independent X28 regression and the U1 controls rederive the one-read and guarded prices in their own models. The distinction between setup, paid observation, service work and positive exposure is binding.

## Trust and provenance

The paper proofs cover induction, finite encodings, admissibility, physical correspondence as a hypothesis and the scope of each counterexample. The Lean files check particular finite logical implications on supplied objects. Consult [initial kernel runs](logs/parent-lean.log), [U1 arithmetic](logs/utility-lean.log) and [reference transport](../theorems/T40/prove/lean.log). Dependencies are the Lean kernel, its standard imports and the reported propositional extensionality, quotient soundness and classical choice where used. Neither a Python enumerator nor a real deployment is certified by those files.

A byte lock identifies a revision. It does not prove when a worker saw a file. Chronology is local, derived from the runtime, declared first reports, Git checkpoints and [ledger](../AGENTS-LEDGER.md). Fresh contexts share the filesystem. There is no cryptographic external timestamp, independent institution or peer review.

For interrupted work first run the audit and inspect [queue](../QUEUE.json), [plan](../WorkPlan.md) and [decisions](../Path.md). Resolve mismatches against immutable versions. A changed definition, proof or protocol needs a fresh affected audit and dependent disposition, preserving the earlier receipts. Only record real worker returns with queue.py, targets with reviews.py and a parent decision with decision.py after verifying the output. Avoid overwriting an earlier forecast or repeating a prospective opening.


## Closing checks

[Combined run](logs/final-suite.log) records the complete registered replay while the two final proof audits were being written. [Closed-queue replay](logs/closed-suite.log) records the same commands after the final dispositions with --finished --lean --historical. Both passed the same 74 checks and historical group. The earlier native X17 and X28 replay logs document the separate longer commands. The closing [report checker](report.py) checks provenance and local link targets independently of the numerical tests.
