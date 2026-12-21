# T31 · Independent check of G0/v0 and proposed v1

I locked [FIRST.md](FIRST.md) with [SHA-256](FIRST.sha256) before opening either dossier. The following hashes identify the reviewed files.

| File | SHA-256 |
|---|---|
| [v0](../STATEMENT.md) | `7aac74408c2bb2a4171bb51ff04f4587d8e98b9963f268c54952c0faa15f3a17` |
| [Proof](../prove/PROOF.md) | `dbbeb180609250972469f501ed45f3a334a2607e0bd09d18a839dbb3278477e6` |
| [Attack](../break/ATTACK.md) | `5b04f7233da1fdcbfd50714b84c32661ef3f22379f4733d9d9f3fe39f692b4a9` |

## Findings

**Material scope limits.** The first unjustified inference under a broad G0 reading would be proof line 27. Even a public price might be revealed by the outcome. A mandatory read and finish costing (1,0) or (0,1) always consume one, while separate maxima charge two. A zero-time unlock followed by one-slot service likewise defeats automatic clock decrement. Incomparable feasible caps (1,0) and (0,1) with infeasible meet (0,0) preclude a single vector threshold. Lines 13–14 discharge these objections for T29.a by fixing the optimized nonnegative scalar debit, unit clock, other caps and cap-independent plant. Signed refunds never excuse an earlier excess. Keep these conditions in any summary of v0.

**Reachability.** A second material overstatement would be using the reverse inclusion at lines 50–55 on all physically reachable winning cells. The good receipt of the gamble at line 59 admits service locally. Its bad sibling defeats any root policy taking the gamble. The author's restriction to histories reached under winning choices is essential.

## Reconstruction against the proof and attack

* **Lines 15–46.** Given a public history including recorded commands, all compatible prefixes survive under any deterministic supervisor reaching it. A refuting continuation on one such prefix concatenates coherently because the hidden history retains all commitments. Even with private adversary information, prescribing moves on that one path suffices. Restriction gives one common continuation on each entire record child. Finite attaining subtrees splice by the observation. Every admitted move preserves the child's threshold at the actual residual. Strict slot descent forces certified completion. Unsupported records, empty evidence, prior violations and an exhausted unfinished task cannot certify success. Zero cap still permits free work.
* **Lines 46–57.** Replace a winning supervisor below one reached public history by any local winning continuation. Perfect recall separates the other branches. Conversely, any menu resolving through a reached forbidden action fails under some resolution. This compares executed actions over all public supervisors. A mandatory pass-through device has a smaller set of choices at a fixed message. Silence, invalid and late symbols need a timely same-slot fallback. Erasure at line 88 requires silence to preserve every base adverse path, as the attacker notes. Mere availability at each incoming prefix could still correlate silence with favorable outcomes. Item 3 gives the stronger condition.
* **Lines 63–88.** Ignoring a hidden write before approval fails on the first forced edge even if the receipt and later service match a good run. The repaired test checks every micro-prefix before splitting by public record, including queued liabilities before certified stop. A forced phase needs all children winning. A decision needs one common command with that property. Induction on decreasing rank covers both, including zero-time events at clock exhaustion. Use a certified optional stop as a success option even at final rank. Keep hidden debits with their own prefixes. The scalar shortcut inherits fixed rows under cap variation.
* **Lines 92–125.** A common causal lift and matching extensions along the actual run preserve all guards and imply service at the terminal. Omitted commands and spurious failures independently defeat necessity. The reverse witness restores it. The intake prices 2 and 3 follow by adding the unit dispatch. A blank receipt defeats every common dispatch on persistent silence, and safe idle leaves insufficient time.

## Dependencies and replay

I checked the cited portions of pinned T28, T29.a, M06, M08 and FLAGSHIP-SCOPE. T28 gives immediate eligibility only. T29.a supplies the scalar induction. T29.J specializes with constant true target, finite literal calls and public record charges. CG's suffix argument works with graph-compatible initial evidence, fixed meter, mode-local rows, faithful guards and progress, and all paths intrinsically positive. A negative path already defeats mandatory work. These reductions are unnecessary for the direct rank proof. Exclusion certificates must cover every alternative and rule out stopping. Polynomial scanning assumes explicit expanded rows.

From the T31–T40 root I reran

~~~powershell
python -B theorems/T31/prove/replay.py
python -B theorems/T31/break/replay.py
lean +leanprover/lean4:v4.21.0 theorems/T31/prove/Switch.lean
~~~

The reported 152,784 winning trees among 1,990,656 and menu counts 541,198 / 213,476 / 31,758 across 786,432 attack cases reproduced. Lean checked gluing and switching on supplied trees using the logged standard axioms. This is an independent paper reconstruction plus replay of existing checks. I found no unsupported step in the scoped inductions. Physical adequacy, information-set construction and price optimality remain outside the Lean proof.
