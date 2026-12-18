# X23 · reproduction

[Question](QUESTION.md) · [Registration](primary/PROTOCOL.md) · [Primary report](primary/REPORT.md) · [Independent report](independent/REPORT.md)

The two solvers matched the 202 scalar entries across 39 fixtures. The blind irreversible plant meets every finite quota with sufficient time but closes at most one full obligation round. Visible completion or reversibility restores a tight two-slot gap. Fourteen of 27 burst workloads meet every deadline. [Raw record](primary/raw.json), [certificates](primary/certificates.json), [separate witnesses](independent/witnesses.json) and [parent derivation](BOUNDARIES.md).

From RESEARCH/T31-T40 run the following check. It validates the archive and uses a disposable copy of both implementations.

~~~powershell
python -B -X utf8 verification/replay.py --select X23
~~~

Working directory and invocation within the copy are shown below. Use the reports for the prediction locks, raw records, benchmark references and any separate longer computations.

~~~text
primary → python run.py
independent → python replay.py
independent → python audit.py
~~~
