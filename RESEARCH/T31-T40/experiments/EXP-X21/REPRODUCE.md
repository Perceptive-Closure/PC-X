# X21 · reproduction

[Question](QUESTION.md) · [Registration](primary/PROTOCOL.md) · [Primary report](primary/REPORT.md) · [Independent report](independent/REPORT.md)

The enabled and disabled universal frontiers agree on the [one-parcel grid](primary/parcels.json). At cap five a hard winner changes the (worst, truthful) slot pair from (4,4) to (5,3). At cap four that trade is unavailable. In [32 multi-parcel comparisons](primary/frontiers.json), 19 floors are feasible and 13 infeasible. Two favor sequential requests under truthful responses. The independent reconstruction compares 176 parcel vectors, 238 decision witnesses and 192 utility worlds. See [comparison](independent/comparison.json), [higher utility](primary/utility.json), [one-read regression](primary/regression.json) and [the carried-proposal discrepancy](CARRIED.md).

From RESEARCH/T31-T40 run the following check. It validates the archive and uses a disposable copy of both implementations.

~~~powershell
python -B -X utf8 verification/replay.py --select X21
~~~

Working directory and invocation within the copy are shown below. Use the reports for the prediction locks, raw records, benchmark references and any separate longer computations.

~~~text
primary → python run.py --check
independent → python oracle.py
independent → python compare.py
~~~
