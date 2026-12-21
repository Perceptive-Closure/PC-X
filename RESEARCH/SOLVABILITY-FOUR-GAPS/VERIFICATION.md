# Replaying and interpreting the evidence

In the local research directory run the following command with Python 3.13, Git and the already installed Lean 4.21.0 toolchain. The history option expects the supplied PC-X repository with history including 5b6b49608166fbea0de0ed45739d1f2484a9e356 with all historical commit objects available locally.

```powershell
python -I -B -X utf8 replay.py --history
```

Without `--history` the same command checks the extracted package alone, without a repository. Use a new directory with the package's original relative paths and preserve file bytes. The published checkout uses supplement/ for the original directory named aux/ and accepts the pinned base as an ancestor. The unmodified ZIP still expects the exact original HEAD for --history. Files in the standalone ZIP include the research kit, not the complete Git object database. Neither mode needs network access given the installed toolchain. Assertions must be enabled. ARTIFACTS.sha256 binds all files except itself. The enclosing ZIP has a separate digest. Rebuilding administrative records changes metadata. Use replay for read-only checking.

## New finite comparisons

Inputs and stopping rules are in [experiments](locks/experiments.md) and [regressions](locks/regression.md). P and Q wrote separate programs without access to one another's code or outcomes. Their own timestamps, inputs, assumptions and limits are in [P](experiments/P/notes.md) and [Q](experiments/Q/notes.md). The compared data are [P raw](experiments/P/raw.json) and [Q raw](experiments/Q/raw.json). Equality is exact after JSON parsing. There are no differing records to minimize. Execution times are descriptive only.

| Block | Independent comparison | Result and limit |
|---|---|---|
| R | Projection and join versus extension scans, certificate mutation | 100 of 256 binary triple relations are exactly reconstructed on xy,yz. Odd missing combinations expose the others. |
| C | Pareto pruning versus full supplier products | 28 of 256 ordered pairs have strictly lower shared-mode price. Empty fibers have their own sentinel. |
| E | Sublist consistency versus satisfying assignments after deletions | First halt indices 0–10 give minimum obstructions 3–13. Delays 0–10 hide extension of prefix 1 behind identical initial cells. Only finite examples. |
| O | Optimal tree recursion versus all-zero transcript subsets and positive exits | 15 center devices through n=6. Costs at six labels are 5, 9, 12, 14, 15. This establishes no upper bound across other devices. |
| D | Independent searches over label eliminations in live receipt columns | All 5,984 unordered triples of complemented six-bit columns pass at budget 12. Padding missing entries can only increase possible conflicts. A policy for the enlarged possibilities works on the actual device. Necessity comes from O. |
| H | Branch search with original blockers versus stable permutation enumeration and maximum consistent subsets | 256 ordered pairs at n=2 plus 60 deterministic cases at n=3. Of these 316, 141 have no solution. 314 have k=0 and two have k=2. Small k is overrepresented. No LP implementation or performance measurement is claimed. |
| V | Separate retests of V6, V96, V210 and U046-R | All four pass. Finite V96 checks cannot prove the countable quantifier. Paid address access precedes the free late reveal. |

The optional kit checker also ran separately after blind first work. See [log](logs/optional.txt) for 2,176 vector, 15,309 cover, 1,002 timing and 5,984 multiset checks. It is supplied evidence and is not counted as a third independent implementation. The default replay tests the new research programs, not that optional script.

## Formal scope

[Core.lean](formal/Core.lean) and [the actual axiom output](logs/formal.txt) cover eight declarations. local_iff proves projection visibility versus existence of local predicates. compose proves the upward sum identity at a fixed interface. probe checks conversion of vector bounds to a scalar with offsets. jointEscape and horizon check the indicated logical consequences assuming their premises. align and noBlock check interval arithmetic after scaling masses to integers. lowerTranscript assumes the omitted-edge witness implication. Dependencies are confined to propext, Classical.choice and Quot.sound where used. No proof placeholders occur in this file.

The compactness and computability arguments, native encoders, table cost accounting, generic rank lift, rotation, matching support extraction and LP decomposition are mathematical proofs with independent review. They are not mechanized by these eight declarations.

## Historical work

* [Source identities](SOURCES.csv) and [crosswalk](sources/crosswalk/README.md) resolve the different roots, including X16 separately. sources/build.py checked both earlier manifests and kit contents and constructed the locks. The history replay reads original Git trees, rechecks the registers and verifies the archived assertions. See [recovery](sources/pc/PC.md) for the unresolved historical identifier.
* [Early driver](sources/history_early.py) materializes pinned archives in temporary directories. It runs 14 offline unit suites X01–13 and X15 and ten additional checks or exact or replay commands on X01–05, X08–11 and X13. All 24 final exits are zero. See logs/Xnn-final.txt for outputs. Earlier logs retain failures. X02 requires the correct X01 checkout line endings. X04 needs checkout metadata. X05 and X11 require writable scratch locations. X06 requires predecessor directories. The corrected harness supplies those dependencies. No archived scientific source was changed.
* [Basis replay log](logs/history.txt) includes the first campaign's paired comparisons, its 3,992 fixed-tariff checks, 13 Lean declarations and the 124-entry manifest. Its full mode invokes the 74-entry [T31–T40 suite](../T31-T40/verification/checks.json) with 68 Python commands and six Lean invocations, including the archived X18–28 checks, and compares actual output to the original closed log. The [earlier subset](../T31-T40/verification/baseline.py) includes X14 replay, X16 forecast and reference comparison, and X17 predictions, exact controller, native and independent controls and evidence checks. These are selected existing tests, with varying coverage per experiment. No live data collection, new sealed cohort or repetition of unavailable historical runs occurred.
* [Adjudication matrix](sources/MATRIX.csv), [decision register](DECISIONS.csv) and [exposures](dispatch/EXPOSURE.md) are separate from executable evidence. Passing file and digest checks says nothing by itself about mathematical correctness or originality.
