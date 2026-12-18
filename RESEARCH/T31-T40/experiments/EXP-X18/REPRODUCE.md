# X18 · reproduction

[Question](QUESTION.md) · [Registration](primary/PROTOCOL.md) · [Primary report](primary/REPORT.md) · [Independent report](independent/REPORT.md)

Across 144 exposed plants, 75 have a hard solution. Exactly 2,494 of 1,901,232 public policy tables win. The primary enumerator and independent solver agree on each winning ID and the recorded comparisons. See [transitions](primary/branches.csv), [tables](primary/tables.jsonl), [regression](primary/regression.csv) and [comparison](independent/comparison.json).

From RESEARCH/T31-T40 run the following check. It validates the archive and uses a disposable copy of both implementations.

~~~powershell
python -B -X utf8 verification/replay.py --select X18
~~~

Working directory and invocation within the copy are shown below. Use the reports for the prediction locks, raw records, benchmark references and any separate longer computations.

~~~text
primary → python run.py
independent → python oracle.py
independent → python compare.py
~~~
