# X27 · corrections governing the archived reports

The two original submissions retain their bytes. These findings affect reporting and comparison, with no change to a frozen prediction, case, controller, price or proof.

## Which policy spent less on some worlds

The text in [primary report](primary/REPORT.md) reverses the solver names in its example of different optimal choices on A-common-seq. The independent reviewer found this. The parent checked line 39 of the [scored rows](primary/results.jsonl) against the decompressed [certificates](primary/certificates.jsonl.gz). The [independent comparison](independent/verified.jsonl) confirms the differences.

| Policy | Paths at one credit | Paths at two credits | Worst price |
|---|---:|---:|---:|
| Integrated | 0 | 8 | 2 |
| History | 0 | 8 | 2 |
| Robust game | 2 | 6 | 2 |

All eight pathways deliver the required answer. All three controllers minimize the stipulated maximum charge. No mean-price tie is claimed.

## Two failed comparison records

In the first pass of the [independent comparison](independent/comparison.jsonl), ET-left and ES-left raised exceptions while comparing transcripts. The receipt contains a nested edge. Converting the outer tuple to a list left an inner tuple which did not match its JSON representation. See the [original decoder](independent/first/decode.py) and the [corrected decoder](independent/decode.py). Recursive serialization for that comparison resolves both cases. All 74 other rows are unchanged. The forecast, independent model, original reference and primary witnesses remain fixed. The parent regenerated the forecast with fresh resource measurements and reran the corrected comparison.

## Replay

Run the following from RESEARCH/T31-T40.

~~~powershell
python -B -X utf8 verification/replay.py --select X27
~~~

It checks the prices, witness records, timing-independent forecasts, original discrepancies, semantic comparison and certificate mutations. The 142 primary corruption checks and six separate comparison checks were supplementary diagnostics.
