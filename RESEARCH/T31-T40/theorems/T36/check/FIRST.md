# check_t36 · blind reconstruction · G0/v0 and T36 R

2026-12-18 UTC. Inputs restricted to common instructions, definitions, assumptions, pins and the two questions. No other worker or supplement opened.

## Sharp threshold

I get `2^n−1` guaranteed resets (initialization excluded). At block boundaries only the current nonempty belief matters, because all pulse debts restart and the table and safety are Markov in the n states. A rule forcing this many resets gives a finitely branching prefix tree stopped there. It is finite by König's lemma, since a surviving infinite public branch would lift to an infinite physical run by a second prefix-tree argument. Every stopped path repeats a boundary belief, counting the start. Cut at the first repeat on each path and reuse the matching **ancestor's** subtree. Its actions cover every current hidden state. Each cycle crosses a reset, and each reset covers every actual path. Conversely, permanent recurrence forces arbitrarily many resets by König applied to the delivery-free extensions of each reachable boundary.

For a matching losing plant, label states by bit positions, starting at singleton bit zero. Use one letter and n actions. Command i at j=i gives no pulse and any state as successor. At j≠i it pulses and chooses i or, if j>i, j. With O=B, choosing a present bit makes both sets full, permanently preventing another reset under any word. Choosing an absent bit resets immediately and replaces the represented integer by its unchanged higher part plus 2^i. This strictly increases it. Choosing the least absent bit counts through all positive n-bit integers, forcing 2^n−2 resets. At full belief a perpetual no-pulse path exists for each fixed rule. All transitions safe. This includes n=1.

Physical counts fail already for three states. Initially P or Q. Wait loops in both, paying P only. Switch drops P into silent sink D and pays Q on a self-loop. D is absorbing under both. Wait k then switch k guarantees k payments by 2k, yet any first switch kills future P payments, and waiting forever starves Q.

## Core tests

Choose an increasing subsequence of horizon rules agreeing successively on every fixed public depth. Any safety failure of the limit has finite evidence shared eventually. A fixed response deadline also makes failure finitely witnessed. For recurring service use the finite (B,O) game with edge resets as Büchi marks. In the greatest region repeatedly forcing one mark back inside, take a least fixed point to force that mark, decreasing its rank on unmarked edges. At most 3^n−2^n normalized pairs require memory. For stochastic service, waiting moves bad to hidden good with probability 1/2, good persists, and one attempt irreversibly wins iff good. Success tends to one with chosen wait time, but any positive mass on any finite attempt still risks failure.
