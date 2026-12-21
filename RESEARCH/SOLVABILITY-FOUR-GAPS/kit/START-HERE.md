# PC-X research campaign II

## Launch in Codex

Extract this kit beside the Perceptive-Closure/PC-X checkout. Open Codex with access to both folders and give it the instruction below. If the kit is already attached, refer to that attachment.

> Read PC-X-Four-Gaps-Codex-Prompt.md in the supplied kit and execute it in full. This is the second campaign. Use original PC, every T0–T40 family including variants and repairs, and both candidate foundations. Spawn independent proof, attack, verification and novelty agents for each result. Have an isolated specialist select the external challenge before the new theory is frozen. Keep all work local. Preserve failures and report exactly which of the four gaps and their integration are closed, restricted, refuted or open. Begin now.

Use the root prompt as the assignment. The older prompt inside the archive is historical evidence. The kit includes the following material.

| Path | Use |
| --- | --- |
| `evidence/papers/` | Original PC (18 pages), recovered charter (43), full manuscript (131), and Foundations volume (168) |
| `evidence/SOLVABILITY-BASIS/` | First campaign source archive extracted byte for byte. Its own manifest lists 124 files. It includes both candidate foundations, proofs, attacks, 215 inherited review units, 32 decisions, 24 adverse examples and earlier checks. |
| `evidence/T31-T40/` | 93 selected Git files including statements, dispositions, proof paths, reviews, scope corrections, comparison records and central campaign documents |
| `evidence/unreviewed/` | The proposed receipt extension and finite checker. Keep these away from blind workers until their own first attempt is locked. |
| `T31-T40-BLOBS.csv` | Source paths, immutable Git references and blob identities for the selected files |
| `SOURCE-INDEX.csv` | Starting index of inherited records, first campaign decisions and failure cases, with separate identifiers. The rows overlap mathematically. |
| `review_ledger.py` | Optional local evidence tracker using Python 3.10 or newer and the standard library |
| `SHA256SUMS.txt` | Digests of all other files in this kit |

The kit includes the primary papers and selected source records. Use the pinned repository for full revision history, source subtrees, cross-file references and earlier experiment code. Relative links and replay scripts inside the preserved archives may assume their original directory layout. Inspect them before use. Preserve exact bytes and verify original path mappings when replaying. T0 and an earlier separate extension charter remain unresolved. The recovered final theorem package is identified by its own hash.

## Review tracker

Use the following commands from the extracted kit directory. Replace WORK with the path to the isolated research output folder. Store one frozen UTF-8 statement and its premises per version in `WORK/claims/ID/VERSION/statement.md`. Names may contain ASCII letters, numbers, periods, hyphens and underscores, starting with a letter or digit. Example identifiers include `G1-representation/v1` and `G2-converse/v2`. Include the exact premises in the frozen input or reference them by hash.

~~~text
python review_ledger.py check-kit
python review_ledger.py sync WORK
python review_ledger.py audit WORK
~~~

Sync appends four slots per statement to `WORK/REVIEW-JOBS.csv`. It preserves existing assignments and rejects in-place statement edits. The parent must actually dispatch the agents. Record the tool-issued agent ID, status, initial exposure, evidence path relative to WORK and any relevant notes. For a genuinely blind attack use the literal value `statement-only` in `initial_exposure`. The frozen premises and definitions are allowed. Record other exposures honestly even if the audit flags them. Only use `done` when the report has been delivered. A completed attack may invalidate the theorem. Track mathematical verdicts separately.

Audit checks role coverage, IDs, missing or duplicate reports, blind-attack labels and changed statements. It does not authenticate the agent history, judge the proof, check source quality or detect all failures of independence. Keep earlier versions and adverse evidence. If work stops with unresolved exceptions, report them rather than modifying records to obtain a clean check. Extra files are ignored by check-kit.
