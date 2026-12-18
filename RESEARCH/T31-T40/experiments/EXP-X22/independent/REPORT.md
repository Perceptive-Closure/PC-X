# X22 independent replay · G0/v0

**Exact agreement.** All 768 rows, all 20 fields and all nine minimum witnesses matched, including 34 command outcomes and costs. Reproduce from this directory with `python -B compare.py` (tested Python 3.13.7). It regenerates the forecasts in memory, checks the locks, compares every row, independently verifies witnesses, then reruns a copy of the primary script in a temporary directory and checks both output files byte for byte.

## Evidence and oracle

[Design](DESIGN.md) and [oracle](predict.py) preceded [forecast](forecast.csv). [Lock](LOCK.txt) recorded 2026-12-18 20:52:11 UTC before access to any primary result or code. Separation was procedural on shared disk. The [primary protocol](../primary/PROTOCOL.md) disclosed expected behavior. These cases are exploratory. The primary raw CSV and forecast share SHA256 `00b6c983d3d0d3f2acb806864aebaf2fb4800d4d3027842b3945a36f54b01f99`. Primary witness SHA256 is `aa45b9f1f058a126f2bfda0d011f2941fa2003da9cb688de4170748538ce3a37`. [Comparison](compare.py) pins the primary runner.

Let d = n+2. Both resources must cover d for dispatch. In stale mode odd n reverses every command. In rollback, a = floor((n+1−start)/2) fresh binary draws give 2^a distinct tag histories per public input. Only an A endpoint after at least one draw creates incompatible commands. There a reset grant and d+1 of each resource are necessary and sufficient. Every public input admits every tag history. Consequently no proposal word distinguishes the conflicting histories. Explicit simulation verified the formula under every supplied word. The public end and forced earlier actions let the rules combine over schedules.

## Results

* Direct dispatch won 434 cases. A flip repaired 80 and a reset repaired five. Of 249 remaining losses, 228 lacked basic dispatch resources (84 time, 84 cost, 60 both), and 21 had a conflict with no affordable permitted reset. Silence gave the same 519 existence verdicts as all words.
* Against direct dispatch, fresh and edge screens respectively produced 334/0 and 178/36 false accepts/rejects. Against existence they produced 249/0 and 173/116. Both corresponding transfer checks had zero errors. Forgiving costs falsely accepted 16, including three rollback cases where dispatch alone fit.
* Among 70,848 direct tapes, 19,908 succeeded, 6,012 delivered wrongly, 44,928 blocked and total spend was 261,288 units. Accepted translated plans served all 22,140 relevant tapes for 93,672 units.
* Ordered minima confirmed stale A→B at H=b=3 sends 0 to 1, while rollback A→B→A at H=b=4 leaves 000 and 011 tag histories requiring opposite commands under silence. With grants, universal rollback through two or three switches requires both caps at least five or six respectively, checked for all 16 cap pairs per bound.

The edge screen only checks a fresh state per edge. Its rejection on even stale round trips need not imply final failure. Conversely, checking a fresh B→A misses retained rollback state. To clarify the design note, rollback B→A→B has distinct final tags but identical final delivery behavior. A→B→A→B also merges histories at the same final tag. The oracle retained full multiplicity throughout.

## External benchmarks and limits

Public search on 2026-12-18 UTC covered “state transfer correctness dynamic software updates benchmark” and “mixed version distributed systems upgrade benchmark rollback”. [Finkbeiner, Klein and Metzger, *Live synthesis*, 31 March 2022, §7](https://link.springer.com/article/10.1007/s11334-022-00447-5) compare updates per obligation state with universal updates on robot and SYNTCOMP examples. X22 adds bounded dispatch costs and a private tag. [Zhang et al., SOSP, 26–28 October 2021, §6.1.4](https://www.cs.purdue.edu/homes/yonglezh/pub/upgrade-sosp21.pdf#page=11) document a failed downgrade after a new version wrote incompatible logs. This motivates retained state on rollback. Neither benchmark was rerun. No model, real upgrade or probability law was tested. Replacement equivalence follows from the imposed message channel. Nothing here estimates field risk or establishes a general preservation theorem.
