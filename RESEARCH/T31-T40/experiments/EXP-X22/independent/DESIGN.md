# X22 independent design · G0/v0

2026-12-18 20:51:57 UTC, before executing or inspecting the primary run. Inputs are G0, H1–H5, shared experiment instructions, X22 question and protocol. Exposed synthetic grid. No randomization, exclusions, holdout or fit. Shared disk, procedural separation.

* SHA256 of PROTOCOL.md is a827d059fd84f0a497ef08278f45a95c7383c546dca7a038360ebbd71f8461f0.
* SHA256 of predict.py is 90af29da36ff50281399be03cf54feacb8d591b95630ca9b445dfc3e318decdf.
* Evaluate all 768 rows. Predict all fields by parity, number of A→B draws, and residual time and cost. Check by execution on exhaustively generated histories with guards before each debit, solving each public cell by testing plans. Expect exact equality per row, all three non-loss rules used and erroneous cost forgiveness to accept infeasible cases even when reset is optional.
* Design attacks. Replacing the tag at a B→A return masks rollback. Independent tags cannot be deduced from freely chosen messages. Counting only endpoints would lose duplicate paths on B→A→B or A→B→A→B. A fresh edge test can also fail to recognize recoverable errors. Track both directions. A policy conditioning on the future schedule would be invalid. Forced preterminal actions and the public stop remove that concern here.
* Freeze reference CSV before reading primary results. Validate all prepared primary minima by exhaustive exclusion of predecessors in prescribed order and replay of each claimed action or conflict. This tests a finite template, not a general transfer theorem.
