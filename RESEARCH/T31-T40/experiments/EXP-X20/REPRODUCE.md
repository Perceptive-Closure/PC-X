# X20 · reproduction

[Question](QUESTION.md) · [Registration](primary/PROTOCOL.md) · [Primary report](primary/REPORT.md) · [Independent report](independent/REPORT.md)

The three catalogs have respectively eight, sixteen and zero minimal sufficient packages. The first two lack a least element. The third is infeasible. Across 324 fixed and 1,600 realized masks the joint blockers agree with direct tests. Pair-only checking gives four false positives. All 24 small verdict, service and identity prices match [regression 4](../../REGRESSIONS.md). See [raw](primary/raw.json), [failures and witnesses](primary/diagnostics.json) and [independent reference](independent/reference.json).

From RESEARCH/T31-T40 run the following check. It validates the archive and uses a disposable copy of both implementations.

~~~powershell
python -B -X utf8 verification/replay.py --select X20
~~~

Working directory and invocation within the copy are shown below. Use the reports for the prediction locks, raw records, benchmark references and any separate longer computations.

~~~text
primary → python run.py --check
independent → python oracle.py
~~~
