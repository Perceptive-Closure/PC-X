# X27 · reproduction

[Question](QUESTION.md) · [Registration](primary/PROTOCOL.md) · [Primary report](primary/REPORT.md) · [Independent report](independent/REPORT.md)

Read the [governing corrections](CORRECTIONS.md) with the original reports. The integrated, full-history and robust game solvers and the independent oracle agree on all 76 worst-case prices. The 67 feasible cases give 201 primary policy trees and 13,692 world traversals. There are nine impossible cases and 75 lower-bound certificates with 6,265 states and 35,023 covered actions. The zero price uses nonnegativity. The independent verifier also checked all 377 trial thresholds and 202 fixed suites in nine single-window cases. See [registered outcomes](primary/results.jsonl), [compressed certificates](primary/certificates.jsonl.gz), [independent prediction](independent/reference.jsonl), [second comparison](independent/verified.jsonl) and [parent price check](../../verification/receipts27.py). The 142 primary mutations and six independent corruptions were post-lock diagnostics. The two-release and three-release joint jobs cost seven and eight credits. Dropping any one of the three terminal duties gives a different contract at five. With binary depth three, capacities (1,3) work for four reads and (2,2) fail.

From RESEARCH/T31-T40 run the following check. It validates the archive and uses a disposable copy of both implementations.

~~~powershell
python -B -X utf8 verification/replay.py --select X27
~~~

Working directory and invocation within the copy are shown below. Use the reports for the prediction locks, raw records, benchmark references and any separate longer computations.

~~~text
primary → python -I solve.py
primary → python -I audit.py
independent → python ../../../verification/oracle27.py
independent → python compare.py
independent → python round_attack.py
~~~
