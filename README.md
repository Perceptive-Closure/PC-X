# PC-X · Foundations of Solvability

**Saif Malik** · 21 December 2026 · 168 pages

[**Download the research volume**](RESEARCH/output/pdf/PC-X-Foundations-of-Solvability.pdf?raw=1) · [View the PDF](RESEARCH/output/pdf/PC-X-Foundations-of-Solvability.pdf) · [Download the evidence ZIP](RESEARCH/SOLVABILITY-BASIS/PC-X-Solvability-Basis.zip?raw=1)

When two suppliers need the same dial setting, each can quote its own minimum cost and still leave the joint price unknown. The [main theorem](RESEARCH/SOLVABILITY-BASIS/MAIN-THEOREM.md) identifies exactly which price information survives composition under specified assumptions. A second question asks whether a method can find a solution whenever every finite set of requirements passes inspection. The [computability results](RESEARCH/SOLVABILITY-BASIS/results/A.md) show how that inference can fail.

## Reading guide

Select a title on page 3 to open a chapter. Select PC-X in the running header to return. The examples on pages 4 and 5 show a minimum-cost certificate and the difference between quoting a stored price directly and estimating the true price from it.

| Pages | Contents | Records |
| --- | --- | --- |
| 6–17 | Findings, decisions, counterexamples and limits | [Final report](RESEARCH/SOLVABILITY-BASIS/FINAL-REPORT.md) · [32 decisions](RESEARCH/SOLVABILITY-BASIS/results/decisions.psv) · [24 adverse cases](RESEARCH/SOLVABILITY-BASIS/results/failures.csv) |
| 18–43 | Statements and proofs, including sealed calibration and the later C5 extension | [Proofs](RESEARCH/SOLVABILITY-BASIS/results/) · [Scope clarifications](RESEARCH/SOLVABILITY-BASIS/results/clarifications.md) |
| 44–83 | Independent derivations, adversarial tests, proof audits and literature comparisons | [Review records](RESEARCH/SOLVABILITY-BASIS/agents/) · [Prior work](RESEARCH/SOLVABILITY-BASIS/PRIOR-WORK.md) |
| 84–96 | Protocols, independent comparisons, Lean checks and execution logs | [Replay instructions](RESEARCH/SOLVABILITY-BASIS/verification/README.md) · [Final replay](RESEARCH/solvability-volume/release-replay.log) |
| 97–168 | Reconstruction of 215 earlier records, X01–X28 evidence, original proposals and research history | [Reconstruction](RESEARCH/SOLVABILITY-BASIS/sources/README.md) · [Study register](RESEARCH/SOLVABILITY-BASIS/sources/studies.csv) · [Chronology](RESEARCH/SOLVABILITY-BASIS/Path.md) |

The 32 decisions include variants and adaptations of earlier work. Acceptance is limited to each recorded domain and does not establish novelty. C5 arose after disclosure of the sealed problem. The source history leaves T0 and the earlier separate extension charter unresolved.

## Reproduction and integrity

All eight finite comparison blocks passed. The two methods agreed on 14,004 calibration judgments. In the later C5 comparison they agreed on all 3,992 cases. Direct substitution lost more than the spread of compatible prices in 1,286 cases. The 13 Lean declarations check selected arguments. The full replay also ran the pinned 74-command historical suite and the additional X14, X16 and X17 checks.

Open the PDF’s attachments pane to extract the same [original ZIP](RESEARCH/SOLVABILITY-BASIS/PC-X-Solvability-Basis.zip) published on this branch. It contains the 124 files listed in the [manifest](RESEARCH/SOLVABILITY-BASIS/ARTIFACTS.sha256) and the manifest itself. A full research replay uses the pinned Git history, including the separate EXP-X16 branch.

[Build and verify the PDF](RESEARCH/solvability-volume/README.md) · [PDF and ZIP checksums](RESEARCH/solvability-volume/verification.json) · [Complete campaign](RESEARCH/SOLVABILITY-BASIS/)

## Earlier PC-X publications

[Control under partial observation, T31–T40 and EXP-X18–X28](RESEARCH/output/pdf/PC-X-T31-T40.pdf) · [Earlier volume guide](https://github.com/Perceptive-Closure/PC-X/blob/0f6c6398cb3c00e9910515c3158b5bf12d33b470/README.md) · [Original manuscript](PAPER/README.md)
