# X26 · reproduction

[Question](QUESTION.md) · [Registration](primary/PROTOCOL.md) · [Primary report](primary/REPORT.md) · [Independent report](independent/REPORT.md)

Across 11 cases, 667 of 28,684 designs win. The independent decoder checked 39,070 winning commands, 1,137 collisions, 26,880 failures of mandatory infrastructure, 36 minimal winning designs and 66 baseline choices. Compare [worlds](primary/worlds.csv), [designs](primary/designs.csv) and [derived table](primary/summary.json) with the [predictions](independent/predictions.jsonl.gz) and [comparison](independent/compare.py). Fresh cuts agree on all 28,672 passive bank designs. Reusing nominal cuts falsely approves 236 bank and three relay designs. A delayed relay raises the purchase price from eight to twelve while destroying service. Three raw readings beat one calibration by a credit in the standard one-block case. Joint faults defeat every design.

From RESEARCH/T31-T40 run the following check. It validates the archive and uses a disposable copy of both implementations.

~~~powershell
python -B -X utf8 verification/replay.py --select X26
~~~

Working directory and invocation within the copy are shown below. Use the reports for the prediction locks, raw records, benchmark references and any separate longer computations.

~~~text
primary → python run.py
independent → python oracle.py
independent → python compare.py
~~~
