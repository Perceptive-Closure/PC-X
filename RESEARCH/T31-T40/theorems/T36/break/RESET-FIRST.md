# RESET blind attack | G0, P3 and R
2026-12-18 UTC. Question SHA256
7442973b92321620c04c18b20a2c90c9aa7cd2ade27d77a148b8117546a2373c.

**Cutoff.** Iterate safe forced first reset into a target set of diagonal
beliefs, starting with all nonempty beliefs. Each strict step deletes at
least one of m=2^n-1 endpoints. An equality persists. Even m strict
deletions leave the empty fixed point, so surviving m resets suffices.
There are m+1 boundaries including the start. Repetition on one chosen
path would not prove this for a branching adversary.

**Sharp.** Blind safe states numbered 0 through n-1. Start at singleton
zero. Act i sends i silently to every state. Each j different from i
delivers and goes to i or, if j>i, optionally j. If i belongs to the
current diagonal support, all states now owe and remain owing forever.
Otherwise reset immediately to the mask obtained by clearing bits below
i and setting i. Its integer strictly increases. Always choosing the
least absent bit visits masks 1 through m, hence m-1 resets, before
permanent failure. At n=1 the guaranteed count is zero.

**Alphabet test.** Run python reset.py. Output reset-trace.txt. Enumerate
total blind safe tables, merging duplicate lit edges when a dark edge
has the same destination. Of 4096 two-state binary tables, 16 attain
two finite resets. No unary table does. The construction checks to n=8.

For three states six finite resets force seven distinct finite values
along an optimal word, one per nonempty belief. Fewer states in the
belief cannot hurt. Every action can only move forward or stay in this
order since any subsequent reset strategy works after it. Each consecutive
pair must be bridged by one action. Enumerate inclusion orders modulo
renaming, then pairs of successor relations covering all bridges. Equal
relations cannot suffice. A support self-loop must retain some dark
edge to avoid immediate repeatable reset. All 49 relation pairs and
49,992 surviving dark labelings fail sharpness. Three actions are minimal
here. This is no general alphabet lower bound.
