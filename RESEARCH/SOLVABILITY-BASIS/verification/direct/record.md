# Direct v1 run

The direct partition proof in native.md was written before the checker. The
inputs came from verification/protocol-v1.md, held/sealed.md and
basis/language-v1.md. The coordinator clarified the four bits of I, the
nested demand order for A and the hidden-label bit example. No other
implementation or reference output was used.

From this directory on Windows with CPython 3.13.7, I ran

    python -B -X utf8 measure.py

The harness launches two fresh processes, records the actual commands and
exit codes in resources.json and saves their unmodified stdout as h.json
(H alone) and raw.json (all six fields). CPU is kernel plus user time from
GetProcessTimes. Peak working set in bytes comes from GetProcessMemoryInfo.
Both first runs passed and the H fields were equal. There were no failed
checks, discrepancies between these two H fields, retries or overruns.
Comparison against the independent implementation is a separate step.

For B, a receipt has no common legal answer exactly when every position
remains possible. This can happen only on all-zero responses, and only
if every tuple entry lies in the promise. Every such tuple must be wholly
contained in at least one chosen test. A successful fixed set separates
position zero for all such receipts. Conversely, along the all-zero path
of any strategy the tests must satisfy this same condition, since the
receipt arrives only at the end. For nonempty promises this path is real
(take a constant tuple and position 1). Repetitions can be removed and
supersets pruned because prices are nonnegative. Thus the fixed-set
minimum is exact for this family.

For the hidden-label assertion the bit b is returned by querying the true
label, with zero returned by other queries. There is no receipt. The
irreversible pair button variant returns b on its pair and zero elsewhere,
terminating after a single button. The all-zero transcript gives the same
necessity argument. For Cq the function and demand are scaled by two for
the cost calculations. A group range gives the largest absolute discrepancy
over all pairs sharing the same envelope. These computations concern only
the fixed finite grids.
