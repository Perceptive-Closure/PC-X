# EXP-X22 | Primary results under G0/v0

**Fresh correctness failed to transfer.** Out of 768 cases, every release passed in isolation. Reusing its dispatch rule failed in 334. A public supervisor could repair 85 of those failures, 80 by flipping the command and five by an authorized tag reset. No public plan worked in the remaining 249.

## Comparison

One decision per case, with all 768 cases evaluated in each comparison. Direct means dispatch x without reset. Existence permits a new public policy. False accepts count approved losing cases and false rejects count rejected winning cases.

| Screen | Rollout target | Accepts | False accepts | False rejects |
|---|---|---:|---:|---:|
| Fresh release | Direct | 768 | 334 | 0 |
| Fresh adjacent edges | Direct | 576 | 178 | 36 |
| Literal transfer | Direct | 434 | 0 | 0 |
| Fresh release | Existence | 768 | 249 | 0 |
| Fresh adjacent edges | Existence | 576 | 173 | 116 |
| Translated transfer | Existence | 519 | 0 | 0 |
| Restart cost ledger | Existence | 535 | 16 | 0 |
| Silence only | Existence | 519 | 0 | 0 |

Of 256 cases per mode, direct and existence wins were 180 and 180 for stable, 100 and 180 for stale, 154 and 159 for rollback. The 228 cases with insufficient resources for even base dispatch split into 84 time only, 84 cost only and 60 both. The remaining 21 losses involved incompatible commands and no affordable authorized reset. The edge test also rejects some winning round trips because stale tags match the original decoder again at the end.

Direct dispatch succeeded on 19,908 of 70,848 input tapes, delivered wrongly on 6,012 and stopped at a resource guard on 44,928. It spent 261,288 units including blocked prefixes. Wrong deliveries account for 6,012/70,848 input tapes and 6,012/25,920 executed dispatches. With the actual translated plans on 519 accepted cases, all 22,140 corresponding tapes succeeded at total cost 93,672. Rejected cases never earn service by abstention. These are finite counts weighted by tape multiplicity, with no stochastic law, deployment risk or additional utility scale.

## Shortest witnesses

[Witnesses](witnesses.json) retain all nine nonempty mode and failure combinations, minimizing by switch count, time cap, cost cap, start and grant. In each example x=0 and all proposals are silent. The prior prefix ends switching one step earlier.

* **I2.** With H=b=3, fresh A delivers 0. A to B retains m=0, so B sends the same command to 1 after three debits. Flipping the command repairs this. Fresh B also succeeds. Neither fresh release fails.
* **I3.** With H=b=4 and no reset, A to B serves correctly for either tag. Returning to A leaves tag histories 000 and 011 under identical observations. Command 0 fails on 011, command 1 on 000. Each costs four. Both one-switch directions pass from fresh. Through two switches from either start, a reset grant yields universal success exactly when both caps reach five, verified at all 16 cap pairs. With three switches B to A to B to A can require six.
* **Resources.** In each mode H=b=3 suffices for A to B. Returning to A consumes the dispatch slot. Stable isolates this failure without decoder or tag changes. An erroneous ledger restart first accepts stable and stale round trips at H=4, b=3, grant=1. For rollback it first accepts at H=5, b=3. At H=5, b=4, the I3 reset spends the fourth unit and dispatch would require a fifth. The real ledger blocks dispatch.

## Scope and replay

The [protocol](PROTOCOL.md) and [runner](run.py) were locked on 2026-12-18 at 20:49:18 and 20:50:15 UTC, respectively, before the first run at 20:50:21. The designer had seen the [T35 examples](../../../theorems/T35/prove/PROOF.md) and [scope correction](../../../theorems/T35/SCOPE-v1.1.md). This is exploratory finite verification. Run `python -B run.py` here with Python 3.10+ and compare [raw.csv](raw.csv) and [witnesses.json](witnesses.json) with [RESULTS.sha256](RESULTS.sha256). Two runs on Python 3.13.7 produced identical bytes. [PROTOCOL.sha256](PROTOCOL.sha256) and [CODE.sha256](CODE.sha256) record the input locks.

Rollout intersects concrete plans across all hidden paths for each public history. Every proposed winning lift is checked in those intersections. An algebraic cross-check reproduced every row's direct and existence verdicts. When n+2 fits, stale needs a flip exactly at odd n. Rollback has a tag conflict exactly at n=2+start on this grid. It then requires a grant and n+3 units of each resource. Earlier moves are forced, so policies for distinct public ends can be combined.

Arbitrary internal replacements and unchanged arbitrary programs generate the same proposal words by construction. Even one program can prescribe any fixed word by clock. Every hidden path remains possible under every word. The silence comparison checks this restricted fixture. There was no live model, real migration, hidden channel, repeated numerical error experiment or deployment test. The result provides no general necessity theorem for transfer and no estimate of real failure rates. The two primary code paths share fixtures and the same author.

## Benchmark search

Public searches on 2026-12-18 UTC used “dynamic software updating update testing benchmarks” and “consistent network update experiments per packet consistency”. [Hayden et al., 16 October 2009, CS-TR-4949](https://drum.lib.umd.edu/items/676fb99b-a124-4f98-ba58-0f71d6a6e8df) tested update restrictions at points in OpenSSH and vsftpd executions, measuring both admitted failures and excluded successes. X22 applies both error directions to a small exact game. [Reitblatt et al., SIGCOMM 2012, §§2, 8](https://reitblatt.com/downloads/consistent-updates-sigcomm12.pdf) isolate packet versions and benchmark update message and rule overhead in Mininet. Their consistency condition explains why checking endpoints can suffice when that isolation holds. I2 deliberately mixes a pending tag and a new decoder. Neither external benchmark was rerun.
