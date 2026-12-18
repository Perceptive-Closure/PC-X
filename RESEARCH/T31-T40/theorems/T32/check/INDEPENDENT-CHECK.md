# T32 · Independent check of G0/v0

2026-12-18 UTC. I wrote and hashed [FIRST.md](FIRST.md) before reading the other reports. SHA256 inputs for this review follow.

| File | SHA256 |
|---|---|
| FIRST.md | 6d75692ccbf1657b1fdd4362d99606b337b660152678272fd7bd0550ac3e0a59 |
| ../prove/PROOF.md | d95000ed4c67ef869996d25e296e2036b826ab765b82865e6f1034d4b069ec8b |
| ../break/ATTACK.md | 3e9e01327a37f6c258db6e80c8f81464b9e123a805ded2ff76f104a2b7c29396 |
| ../../../verification/t32_input.py, revised | 9a1b2812bdd4ab747551befafc1536674877a60a18706ee5bcccf6daf8d34935 |
| ../../../verification/parent-casebook.md, revised | 6a840ccb4ed4481beabb37e6ea4931a87470c46996104591c6ec3a6d51d5596b |

**Finding.** No unsupported mathematical step found in the local finite theorem under the qualifications below. No v1 theorem repair proposed. I found a separate false acceptance in the original verification wrapper and reproduced the fix. These findings are for adjudication.

## Reconstruction against the proof

**Lines 7–34.** “Extendible” means from this intact active cell. A forced fork into an easy child and an impossible sibling gives a locally winning command that no root winner uses. A global interpretation would first fail at L7, materially changing the claim. Add winning reachability through ancestors for that version. Maximum remaining depth decreases even with invisible zero-time phases. Grouping by raw depth could reveal the hidden bit in break/FIRST B4. Early terminal leaves can disappear from live cells only after preserving all faults and proving no remaining interaction or liability. G0 H1–H5 include effective checks and exact support, including linked commitments. Arbitrary generator termination and discovery of physical invariants are outside decidability here.

**Lines 38–64.** Totality makes an empty live-child conjunction safe after checking all terminal outcomes. One selected literal command covers the whole cell. Different public children retain distinct histories, so pasting continuations is consistent. Fixing a supported supervisor plan preserves sure success by replaying any candidate failure with the same private choices and literal hostile moves. This relies on the declared information boundary. For the dual follow the proposed controller first, then use the leaf's full ancestry. Any start chosen merely to witness an earlier observation might disagree with this ancestry. The opponents can prescribe constants at each visited private history, including simultaneous choices, because each call is distinguishable and commitments persist. This yields a failing realization per controller. The revised casebook rightly separates immutable starts from a hostile policy that could inspect controller code and anti-match. Polynomial verification assumes the materialized tree and accounted guard checks. The expansion bound gives no compact-input efficiency guarantee.

**Lines 68–83.** Physical viability constrains an occurrence precisely when all its ancestral choices match. Exact path realizability supplies the reverse implication. Removing this guard gives false losses from dead unused branches. Enforcing only first-step equality misses the blind route conflict after common intake. Equality everywhere is harmless on unused occurrences because syntactic defaults exist. Finite deletion gives minimal obstructions by monotonicity, including the empty one exactly on physical failure. For forbidden indices only a connected component containing every genuine occurrence blocks all commands, hence the minimal graphs are spanning trees. Exclude the forced dummy root or spurious equalities to its distinct symbol appear. Sensor selection needs fixed, jointly appended per-prefix fields and unchanged supports, rights, costs and times. Two blank instruments with a special joint route decoder defeat a broader union claim. For parity every opposite pair has a distinguishing bit. Reading either single bit leaves both labels possible, so pairwise separability does not suffice.

**Lines 87–108.** Restriction proves individual necessity under unchanged rules. Masked routing loses even with vetoes and individually feasible installations. Informative routing survives the isolated uncontrolled lamp, refuting literal mediation necessity. Replacement or preservation can force mismatch even with full information. Routed traces spend the stated cap. Idle spends zero work and fails. I checked pinned T28.a, T29.a/b, M06 and its scope correction. Use completion-tagged starts sharing the forced first action, encode every hidden debit as a guard and reserve auxiliary zero-cost goals for fully cleared service. H6 needs adverse realization and policy coverage for external rejection. Neither probability nor availability enters.

## Executable objection and checks

ATTACK correctly identifies the sample verifier's incomplete-row problem. Its claimed discharge first fails for one-pass inputs at original wrapper SHA256 86bee8655839eb11b3638e2beeb9d89ca606853dc425defd77b19cb7bea65b6c. With config (False,True,False), combine the two installations for 96 traces in total. Passing iter(rows) and ("win",None,{}) accepted this losing fixture because Counter exhausted the iterator. **Material for fixture verification.** The parent now snapshots rows once. I reran this witness and confirmed rejection. Eight complete lists and eight valid iterators pass. Eight forged certificates and 32 malformed inputs fail. This checks only typed routing fixtures.

From RESEARCH/T31-T40 I reran the following.

~~~text
python -I -B verification/t32_input.py
python -I -B theorems/T32/prove/replay.py
python -I -B theorems/T32/break/audit.py
lean +leanprover/lean4:v4.21.0 theorems/T32/prove/Dual.lean
lean +leanprover/lean4:v4.21.0 theorems/T32/break/LocalDual.lean
~~~

I reproduced 1, 3, 16 spanning trees and 1,668 wins among 2,048 menu cases, with 1,088 false losses without the guard and 60 false wins checking only initial equality. Lean confirmed both logical duals with propext, Classical.choice and Quot.sound. Expansion, causal realizability and physical transfer remain outside these kernel checks.

