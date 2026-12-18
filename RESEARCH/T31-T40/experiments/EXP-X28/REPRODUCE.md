# X28 · replay without a new opening

From this folder, standard-library Python with assertions enabled.

~~~powershell
python -B -X utf8 execute.py audit
python -B -X utf8 execute.py rerun
python -B -X utf8 ../../verification/x28.py
~~~

Audit regenerates the draw from the retained seed, both predictions and the physical score from captured event records. Rerun creates fresh isolated filesystem services for all 7,680 enrolled attempts and the separate 96 development controls. The latter was also exercised before opening. Rerun compares scored records and exclusion criteria, not nondeterministic elapsed times. The last command checks chronology, trial identities, pairs and hashes. Do not rerun the original single-use freeze or draw on the archive.

- [Custody](CUSTODY.md), [protocol](primary/PROTOCOL.md), [public trace schema](primary/TRACE-CONTRACT.md), [pre-opening lock](results/LOCK.json) and [events](results/history.jsonl).
- [Analytic forecasts](independent/FIRST.md), [primary program](primary/PROGRAM-LOCK.json), [independent implementation](independent/LOCK.json) and [enrollment](results/cases.json).
- [Physical records](results/enrolled/native.trace.jsonl), [scores](results/enrolled/native.json), [cells](results/enrolled/native.summary.json), [independent audit](results/enrolled/checked.audit.json) and [development records](results/extra/).
- [Primary](primary/OUTCOME.md), [independent](independent/REPORT.md), [parent replay](../../verification/logs/X28-native-rerun.log) and [limits](LIMITATIONS.md).

Primary and independent regression.py are separate exact-arithmetic controls in their respective working directories. The archived first forecast is immutable. Replay scripts writing new predictions or scores require fresh output paths. The wrapper supplies those automatically.
