# T38 independent review under G0 and frozen v0

Independent paper reconstruction and bounded replay, 2026-12-18 UTC. I locked [FIRST.md](FIRST.md) before opening the proof, attack or source appendices. The blind argument derived a sufficient envelope. The exact converse below was reconstructed during review of the stronger v1 claim.

| Reviewed artifact | SHA256 |
|---|---|
| G0 | 48b38c56383ed74b8e81121ac1cdacbf0a75340ffe87e314530b13aedd653ae4 |
| v0 | 8ca01ac9255bafde22bfba60b927758fa7024399020a120f92fb218abb848004 |
| check/FIRST.md | 27ba965fa32bc7fad86e1d704d43ed49e4fe4808153a264ce367c171f9646b75 |
| prove/PROOF.md | 236392ec1b50d3e547b72bfd9395380b885123573aa70642f49e8b87041b7680 |
| break/ATTACK.md | d878cb7dd1ffaa1a63894d03e7bcf538d594e9ec517e30c4fcbb66da4da1d58b |

**Finding.** The first unsupported implication in v0 is the passage from a compliant record to an individual physical guarantee. It fails even with actual service and complete agreement of observable laws. This is fatal to both universal compliance claims. The logical passage from a universal trace guarantee to its policy consequence is valid. No blocking error found in v1. The first source ambiguity is step 8, line 43, minor. Use the explicit mode qualification below. This review supplies no deployment validation or machine-checked proof.

## Steps 1–5

For a fixed public table the traversal retains all supported initial choices, branches and commitments. Induction through ordered phases gives both inclusions for its run set. A witnessing path can be extended to a causal opposing strategy on unvisited histories under G0. A new opposing strategy is permitted for each failed table. No action is chosen by inspecting a hidden prefix. Supported private random tapes fix tables and cannot improve a sure win. The bound of at most $a^n$ traversals counts public tables. Linear traversal presumes expanded indexed successor data and decision lookups, with table construction, generation, arithmetic and scoring charged separately.

The runs of all universally compliant tables lie among compliant runs. A bad compliant run need not belong to one of those tables. When the policy implication holds, joint feasibility reduces to existence of a compliant table **with K included in D**. For record-only antecedents, recompute the compliant tables using $d$ alone and keep $K$ in the joint objective. Otherwise a constant acceptance bit, no successful service and universal $J$ would wrongly witness feasibility. Neither $K$ nor $J$ is a free observation. Failure on a hidden $J$ predicate is scored before any exclusion based on that predicate.

Step 4 gives all four cells. On command $a$ the receipt, cost, pressure and work coincide, while person one's dose is one or two. The single decision with identical initial signal makes this coupling valid for every table. There is no prior on modes. The extra gauge breaks the original equality but rewards $a$ over $b$ in mode 1 among working choices. Monitoring only person two's cap and computing mean exposure both fail to detect the individual breach. In step 5, adding $c$ leaves harmful universally compliant $a$. The added failed receipt disqualifies $a$ as a rule while preserving its harmful compliant run. Allowing either route in the original game still requires opposite commands across indistinguishable starts. Only the pre-command bit supplies that choice in the changed game.

## Steps 6–7 and the physical bridge

Fix a table, full operational path including its record and $K$, and one compatible mode. Quantities and capacities are fixed on this class. Let $F$ be its realizable allocation tuples. For a row $(A,t)$, event $e$ can contribute at most $r_e=\min(q_e,\sum_{i\in A}u_{ei})$. To attain $r_e$, assign successive insiders the lesser of remaining demand and capacity. The remaining $q_e-r_e$ fits outside by total capacity. This construction uses integer units, allows zero demand or an empty group, and works even at equality. After $t$ take any feasible vectors. Equality of $F$ to the product supplies a **single complete run** realizing these choices while preserving the compliance tests. Thus the maximum cumulative group dose is exactly $\sum_{e\le t}r_e$. A single violated row suffices even for overlapping groups. The polynomial claim concerns listed rows per path and mode. Exact projection and reachability can cost much more.

Only upper containment in that product is needed for sufficiency. With unit events assigned alternately to two people each individual's true maximum is one even though pooled event capacities give two. More precisely, attaining the row bound needs a tuple in $F$ maximizing every contributing event for that row. Full product support is sufficient and stronger than this condition. An allocation-dependent final receipt can invalidate the converse even when unconditioned allocations are free. A receipt passing only balanced allocations makes an unconditioned two-unit concentration irrelevant to compliant runs. Tests of $F$ must therefore condition as in step 6. Physical H6 evidence must separately cover the actual people, emissions, observation timing, failures and pending effects, plus adverse realizability for physical necessity. The model cannot choose whose injuries count or justify the caps.

## Steps 8–9 and source check

Checked PAPER tree eaf9bd767ae6a52381628cfa490fd9f2626568d5 at 0b181f24e637a0905a6f993cd1bfc48ba6de45da against the local sources. Locators are in manuscript/appendices.

* **T25** in principal.tex lines 624–632 and extensions.tex lines 602–619. Take green as no alarm. The common model fixes a mode across the tree with legal point rows, including its start, giving injury and miss both zero or both one with zero false alarms. Conditional miss is undefined at zero and one otherwise. The attack's source caveat is justified. Credit the two-point set explicitly to T25.J with no mode randomization. T25.a applied to a single unlabelled nonalarm cell permits every miss mass in $[0,1]$. It can be applied per fully labelled mode.
* **T26** in principal.tex lines 668–672 and extensions.tex lines 621–630. In mode 1 retain dose and injury in the terminal state space, including the balanced terminal after erasing the display. The original command and inputs agree before pumping, initial discrepancy is zero and terminal row TV is one. The only coupling of the two point rows has original-only harm one and reverse zero. This demonstrates disturbance despite accurate metered scoring.
* **T27** in principal.tex lines 704–708 and extensions.tex lines 633–639. Each isolated legal run has its own one-unit local reference and zero violation. The paired deterministic rows project to each native law at every reached prefix. With global harm one, the joint local bits are first $(0,0)$ then $(1,0)$. Hence uncovered mass and directed local differences are respectively $(1,0,0)$ and $(0,1,0)$. The disjoint uncovered term and the union bound on covered harm give one in both cases. These are fixed H7 illustrations.

## Attack and replication

The wording in break/FIRST.md that a single harmful compliant cell refutes both tests needs universal compliance of its row or a singleton world. The displayed witness has that property. ATTACK.md correctly imposes it.

From this check directory run `python -B ../break/attack.py` and `python -B ../break/exposure.py`. Both stdout results matched cases.json and exposure.json by lines. Independently, each command has 16 two-world labelings, four universally compliant and only one jointly successful. Thus across 256 tables the trace count is $3^4=81$, policy count $13^2=169$, compliant existence $256-12^2=112$, joint existence $256-15^2=31$, and informed joint count $(16-9)^2=49$. For three capacities in 0–2 the sums below three have multiplicities 1, 3 and 6, giving $27\cdot4-3-6-6=93$ feasible event types. The replay checked $93^2\cdot8\cdot2=138384$ rows. These are finite checks of the attacker's examples.
