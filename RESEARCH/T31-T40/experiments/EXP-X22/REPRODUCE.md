# X22 · reproduction

[Question](QUESTION.md) · [Registration](primary/PROTOCOL.md) · [Primary report](primary/REPORT.md) · [Independent report](independent/REPORT.md)

The [independent CSV](independent/forecast.csv) matches [all 768 rows](primary/raw.csv) byte for byte. They cover 70,848 histories. All release versions pass fresh. Of 334 failures under direct reuse, 80 recover by a public command change and five by an authorized reset. There are 249 remaining losses, including 228 budget or time failures even for a base dispatch. See the [minimal counterexamples](primary/witnesses.json).

From RESEARCH/T31-T40 run the following check. It validates the archive and uses a disposable copy of both implementations.

~~~powershell
python -B -X utf8 verification/replay.py --select X22
~~~

Working directory and invocation within the copy are shown below. Use the reports for the prediction locks, raw records, benchmark references and any separate longer computations.

~~~text
primary → python run.py
independent → python compare.py
~~~
