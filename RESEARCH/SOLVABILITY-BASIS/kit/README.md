# PC-X solvability research kit

Open Codex in the Perceptive-Closure/PC-X checkout and make this extracted folder available. The prompt can also be used alone. Copy the instruction below, replacing the folder name with its path if needed.

> Read PC-X-Foundations-of-Solvability-Codex-Prompt.md in this folder and execute the full assignment. Use the bundled notes as conjectures and the repository as primary evidence. Spawn the independent subagents, preserve failed conjectures, and report which results survive with their exact scopes. Keep all work local.

## Contents

- PC-X-Foundations-of-Solvability-Codex-Prompt.md gives the research objective, source pins, independent assignments, candidate theorems and decision criteria.
- REGISTER-SEED.csv indexes the 87 numbered appendix entries and 32 later claim records from PCX-COVERAGE.csv and CLAIMS.csv at commit 4e2d47f67f9826d1e6ead3bcbb7af88bf79cd572 under RESEARCH/T31-T40/. These are source rows with possible overlaps. Original PC, T0, clauses, aliases and later discoveries need their own reconciliation.
- PC-X-Solvability-Basis.md and PC-X-Common-Answer.md are the two existing research drafts. Neither is presumed correct or original.
- pcx_cost_check.py is the existing finite checker for the common-answer draft. Run it locally with Python 3.10 or newer using the command below. The checker uses the standard library.
- SHA256SUMS.txt lists the hashes of the other files.

~~~text
python pcx_cost_check.py
~~~

The kit does not include the repository or the original PC PDFs. Codex should locate the exact sources using the pinned history, local research material and manifests. It should identify every access gap and continue independent work. The campaign itself has yet to run.
