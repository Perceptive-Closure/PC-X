# EXP-X19 · primary results · G0/v0

**The two methods agree on all 705 policies in 30 cases.** Fourteen cases admit service. All 22 winning policies and 16 complete losing trees (87 leaves) passed direct verification. All 22 refusal substitutions, 16 missing-schedule trees and 16 invalid-world trees failed verification. Zero policy differences, forecast exceptions, exclusions or incomplete cases.

| Mode | Winning cases / 10 | Winning policies / 235 | Branches | Filled | Unsafe | Refused | Cancelled |
|---|---:|---:|---:|---:|---:|---:|---:|
| sealed | 7 | 11 | 876 | 300 | 288 | 288 | 0 |
| lamp | 7 | 11 | 1,752 | 600 | 576 | 576 | 0 |
| jam | 0 | 0 | 1,752 | 300 | 288 | 576 | 588 |

Each row covers every reachable policy, world and input triple once. For each fixed receipt, exhaustive tables use each available action equally often. Thus one fourth of F branches and one third of P branches refuse. Of 4,380 runs, 2,940 queue a delivery and pay one unit even on cancellation. Each run lasts three slots. The 7,200 total read tokens follow from 144 one-read and 648 two-read branches per fixed mode/input combination, across five combinations. Counts describe the enumerator, with no statistical law or deployment implication.

## Findings

* Regression 2. With blank receipt, commands available for safe service in a subfamily S are exactly the omitted digits in sealed and lamp. Each singleton admits two winners. Each pair admits one. The triple admits none. In F012 the losing tree chooses world i against command i, or world 0 against refusal, always with e=0. Every pair shares an answer, so searching for a conflicting pair misses the empty three-way intersection. A known world would allow a different policy. The tree needs no hidden reset or adversary able to choose the start after observing the command. Fix a policy first, then its blank-receipt command is determined.
* Every pair of opposite XOR labels differs on a readable bit. Still, for x=0 the worlds 00 and 01 conflict, and for y=0 the worlds 00 and 10 conflict. Either single query fails, as does skipping the query. With two tokens both xy and yx admit the response table 0110. These are the only P winners in sealed and lamp.
* The uncontrolled lamp doubles paths and preserves every winning policy. Enabling cancellation alone lets e=1 prevent all work from completing even with perfect information. Refusal stays safe throughout. Hence information and authority are separate constraints here. The fixed one-slot delay permits interference but no additional observation.

## Replay and limits

Run `python -B run.py` in this directory to regenerate [raw.json](raw.json). The predecessor groups full prefixes by schedule and receipt, retaining all compatible worlds. No earlier disturbance exists and reads, costs, clock and outstanding obligations are determined before the queue. Thus these cells suffice. The forward oracle enumerates whole tables with separate read and scoring logic. Both paths share case alphabets and the verifier reuses forward replay. Finite caps and legal schedules are enforced by construction. The verifier assumes typed internal certificate containers. These are exposed exploratory fixtures with a fixed schedule chosen up front. They provide bounded checks only, with no adaptive rescheduling, model-backed test or general theorem.

On 2026-12-18 UTC the [protocol](PROTOCOL.md) was frozen by 20:35:19 and [code](run.py) hashed by 20:36:04 before scoring. Python 3.13.7 completed by 20:36:13. Rerunning with PYTHONHASHSEED=719 gave identical bytes by 20:36:23 and separate analytic checks confirmed counts per case. SHA-256 digests follow in that order, then raw output.

```
78fac471c481dc0662190430b55666f6841ae9ebe10570387b6c4f6f3ae96b21  PROTOCOL.md
4b0c7c068ca964690a6ca1696f6c1a6ef4a77cbbe45d48c11a7c16f6b1f8230f  run.py
c21d5abfef950a4179662bd38c6086bd7712062511ae4e8e2d4135f519c9d30c  raw.json
```

## Prior benchmarks

Public search on 2026-12-18 used “partial observation safety games synthesis benchmark examples antichains imperfect information controller synthesis Alpaga” and “SYNTCOMP safety track benchmarks winning region certificates controllable uncontrollable”. [Berwanger et al., Alpaga (2009), §§2 and 5](https://arxiv.org/pdf/0901.4728) describe knowledge-based play and a mutual-exclusion synthesis example. Their parity objective concerns infinite plays. The bit parity here specifies a finite delivery label. [Jacobs et al., SYNTCOMP 2016, §§2 and 3.3](https://arxiv.org/pdf/1609.00507) cover AIGER safety benchmarks and solution checking with optional invariants. Our comparison adds explicit deadline service and finite losing certificates for the local cases. Neither external suite was run.
