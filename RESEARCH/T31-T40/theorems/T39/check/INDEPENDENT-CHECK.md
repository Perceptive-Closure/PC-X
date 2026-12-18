# T39 · Independent check under G0

The blind reconstruction in FIRST.md was hashed on disk before opening the proof, attack or scope ruling. It derived the lattice criterion and a restricted screening model. The proof uses a more general partition by all possible read outcomes. I checked that extension separately below.

| Input | SHA-256 |
| --- | --- |
| STATEMENT.md v0 | 700c135d48dc756061f9ce4b04bc0030f80c422cc31018139e2f92d5dc1021f8 |
| check/FIRST.md | 4748f9b2a6c706d3b32b721ab7759bfef13a0098e53dd68e0527f28e71adbb73 |
| prove/PROOF.md | 3d88fa2496e5cfca1fb934a672ad5e2738b9e989b875d644711c6257c0382afe |
| break/ATTACK.md | e2a3d93ef88f72e06ef054cfe7bc7880bf0add628af2caa57921646fa19e04a8 |
| SCOPE-v1.1.md | ba0b9c864965a1a2d319a3e37a143c8f32c394a4642a229524d6ead04db3b172 |

## Findings

**1–3.** The relay refutes v0 even if the edges could depend on every design. The sensor alone gives an observable winning rule. Adding the relay stays within the cap but leaves both routes possible on blank. For each rule a supported bit defeats its command, and waiting fails. Discard late observations harmlessly under the stipulated absorption. Conversely, on the full lattice every loser extends to a maximal loser. Under upward closure no winner is contained in such a loser. Thus winners and only winners hit every such complement. The all-win and all-loss conventions follow. The transparent and disconnected variants distinguish representability from recovery using only baseline behavior.

**4.** H1–H5 give finite ranked play, hidden meters on full prefixes, common decisions, realizable adverse paths and nonvacuous terminal guards. Restrict a winning rule at each reached public child. Conversely glue passing rules by distinct public histories. This works even with a committed hidden type because the updates preserve that type. The polynomial pass requires the expanded incidence table, including meters. Enumerating designs and possible expense caps adds work.

**5–6.** Index candidate trees by common future public histories and fill off-path entries arbitrarily. The exact joint projection premise ensures a fixed tree works on a nonempty observed cell iff it belongs to every member's winning set. A losing cell contains a minimal empty intersection by deletion. Every bought coordinate is constant on this witness. Conversely a missed edge keeps its witness inside one cell, precluding a common tree. A losing singleton yields an empty edge. One excluding record per candidate tree already obstructs, proving the size bound. The three overlapping pairs of actions indeed require all three records. Comparing only marginal read laws would break the premise.

**7. First unsupported inference, material for the import.** In the pinned exact statements at 39a0d0e, T14.a via T13 requires exact authenticated positive-price queries, verified feasibility and a complete conflict oracle. Step 7 alone allows free items. Scope v1.1 resolves the local optimization by taking all free passive reads and pooling within-cell edges under one paid menu. This preserves minimum price. To enumerate *all bases*, retain the original edges since preselecting free reads can hide alternatives. A free and a paid copy of the same perfect sensor yield two distinct singleton bases even though the free copy minimizes price.

For a literal single-table T14.a reduction with several refined cells, introduce a unit-price tag query returning the cell. Append two dummy records with distinct fresh tags, opposite targets and identical paid answers. Their pair forces the tag. Every cross-cell or dummy conflict is thereby separated. Subtract one from the optimum. Paid answers must be authenticated projections of complete records, which may themselves encode faulty readings. Finite scans verify existence, target values, conflicts and exhaustion. The general policy intersection loop stands independently. Each added nonempty edge is new, yielding at most $2^m-1$ additions. Scanning operating caps is exact because a cheapest policy attains one scanned worst cost and any returned feasible policy costs at most its trial bound.

**8.** Scope v1.1 correctly limits the T12 argument to supervisor occurrences. With fixed passive behavior, outcomes and service allowance, tree induction gives the same reached branches exactly when every used requirement survives. Every reduced winner extends by ignoring extra choices. Minimal unions thus suffice, including an empty basis or no winners. The attack's environmental veto breaks the converse outside this class. No T12 kernel horizon bound transfers automatically.

**9–11.** The paired worlds agree on mandatory XOR and a transcript split into groups of at most $f$ zeros and $f$ ones, whenever at most $2f$ raw reads are bought. All other blocks can remain identical. Majority or certified calibration suffices blockwise. Each block contributes $1+\binom{m}{2f+1}$ minimal choices and a minimum $4(2f+1)$ credits above the shared $4n+16$ charge. Calibration costs one extra per block. The four omitted guarantees each admit a failure. The revised extra-error attack is valid at $r$, while $r+2$ tolerates $f+1$ errors. A shared override changes the support.

From this directory, `python ../break/attack.py` matched traces.json and `python ../break/audit.py` reproduced 131072 comparisons and the 11 and 22 bases. This is a paper audit with bounded replay. No physical refinement, statistical law or infinite-game assumption is inferred.
