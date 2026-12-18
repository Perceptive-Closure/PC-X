# X19 · reproduction

[Question](QUESTION.md) · [Registration](primary/PROTOCOL.md) · [Primary report](primary/REPORT.md) · [Independent report](independent/REPORT.md)

Fourteen of 30 cases win. All 705 public policies on 4,380 runs were compared. The 22 winning certificates and 16 losing trees passed. All 54 mutations failed. The parent also regenerated the [independent profiles](independent/profiles.json) and compared the separate prediction with the [primary data](primary/raw.json).

From RESEARCH/T31-T40 run the following check. It validates the archive and uses a disposable copy of both implementations.

~~~powershell
python -B -X utf8 verification/replay.py --select X19
~~~

Working directory and invocation within the copy are shown below. Use the reports for the prediction locks, raw records, benchmark references and any separate longer computations.

~~~text
primary → python run.py
independent → python ../../../verification/json_output.py forecast.json,../primary/raw.json oracle.py
independent → python ../../../verification/json_output.py profiles.json replay.py
~~~
