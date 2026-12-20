# Stress v1 · inherited results

[Audit](audit.csv) gives one challenge and disposition per source record. The 62 original and repaired PC rows, 121 Atlas readings and 32 later claims total 215. Each record inherits its quantifiers, premises and claim from the indicated inventory row. Variants use number/variant. A challenge may remove a premise deliberately. Its failure then limits transfer and does not refute the qualified statement. These counts include definitions, observational reports and false initial versions.

Read the focus against [the language](../../basis/language-v1.md) and [domain rules](../../results/domains.md). A1 tests pasting at the specified shared setting. A2 tests additivity, especially reuse and simultaneous realization of separate maxima. D2 concerns machine realization, D3 factual identification and lawful action, D4 public history, safety and service. Encoding needs an explicit computational representation. Law needs additional probabilistic or analytical premises. Evidence concerns the scope of observations. The focus names the issue challenged and gives no blanket derivation from A1 and A2.

## Where reuse fails

* PC.T3ii assumes an arbitrary pair of successors is related. The repaired R.T3 requires coverage both ways and invertible public action and outcome translations. PC.P1 needs the four-history carrier or equivalent exclusion of other donors. PC.P2supp must remove the edge incidence in the outcome domain. See [the original reconstruction](../pc/pc.md) and [finite records](../pc/replay.txt).
* B.12 must compare supports at the same residual budget. B.23 distinguishes a histogram separation deadline from likelihood coverage. C.1 needs callable common actions. C.21–22 require suffixes jointly consistent with initial evidence. G.3 cannot discard calibration-dependent changes before the final draw. See the [accepted scope notes](../atlas/README.md).
* T31–T40 require actual prefix scores and lawful continuations. Silence, authority, accumulated charges and hidden commitments cannot be reconstructed from a green receipt. Keep the [T35 hazard correction](../../../T31-T40/theorems/T35/SCOPE-v1.1.md), [T36 kernel qualification](../../../T31-T40/theorems/T36/SCOPE-v1.1.md), [T39 design limits](../../../T31-T40/theorems/T39/SCOPE-v1.1.md) and [T40 decoder and calendar repairs](../../../T31-T40/theorems/T40/SCOPE-v1.1.md). In [T40.G](../../../T31-T40/theorems/T40/SCOPE-v1.2.md) the zero-read exclusion concerns the affordable basic design. Setup alone excludes the upgrade below five.
* To reverse an adverse conclusion, supply the omitted witness within the same quantifiers. Examples include a public lift on the entire cell, a common supported realization of proposed extrema, an effective finite bound, a complete coupled law or evidence for a physical reverse simulation. Adding an observation or changing a deadline instead gives a different problem.

## Record and limits

Inventory links are relative to sources. PC locators use the edition key in pc/pc.md. Atlas proof ranges use PAPER at 0b181f24, with governing objects at the commits in each row. Later records are under RESEARCH/T31-T40 at 4e2d47f6, with amendments in later.csv. The supporting record identifies a related source, which can cover a whole family. The individual probes are the present reviewer's reasoning, including adapted prior attacks.

I used PowerShell Get-Content and Import-Csv on the inventories, scope notes and attack records, and git show on selected pinned proof passages including principal.tex, flagship.tex and advanced-unified.tex. I compared the normalized arguments against concrete collisions, edge cases, arithmetic and altered hypotheses. Python csv joined handwritten probes to their source identifiers and checked coverage. This is a scope review with selective source checks. I saw the existing adverse columns and attacks. No blind replication, full line-by-line proof audit, new simulation, statistical validation, priority finding or physical certification follows.

From the basis directory use the following PowerShell check to verify the ordered correspondence.

```powershell
$keys = @((Import-Csv sources/pc/inventory.csv).id)
$keys += @(Import-Csv sources/atlas/recovery.csv | ForEach-Object { $_.number + '/' + $_.variant })
$keys += @((Import-Csv sources/later.csv).claim)
$audit = Import-Csv sources/stress/audit.csv
if ($keys.Count -ne 215 -or $audit.Count -ne 215 -or ($keys -join '|') -cne ($audit.id -join '|')) { throw 'Source mismatch' }
```
