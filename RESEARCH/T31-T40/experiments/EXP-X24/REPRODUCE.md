# X24 · reproduction

[Question](QUESTION.md) · [Registration](primary/PROTOCOL.md) · [Primary report](primary/REPORT.md) · [Independent report](independent/REPORT.md)

Across 12 cases the two implementations agree on all 48 objective values, 26 finite and 22 impossible. With four acceptable ranks the (adaptive, fixed) delivery prices are (3,4) versus (6,7) for identification. Hiding phase readings preserves the delivery prices and destroys identification. The [primary witnesses](primary/RAW.json) and [independent solutions](independent/PREDICTIONS.json) use different optimal ties. The checker validates paths, failure cells, all 31 veto subsets, three rosters and four regret comparisons.

From RESEARCH/T31-T40 run the following check. It validates the archive and uses a disposable copy of both implementations.

~~~powershell
python -B -X utf8 verification/replay.py --select X24
~~~

Working directory and invocation within the copy are shown below. Use the reports for the prediction locks, raw records, benchmark references and any separate longer computations.

~~~text
primary → python run.py
independent → python oracle.py
independent → python compare.py
~~~
