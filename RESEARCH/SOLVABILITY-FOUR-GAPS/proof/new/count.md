# C3 supplement | Independent proof

Read 2026-12-21T12:12:50.4388663Z. I previously proved C3's order bound.

- locks/count.md SHA256 3D0B17318C1AA72D982627C0E26A0C477C349878BB64A4864CA76641B3A2775C
- locks/compose.md SHA256 2487CE989D882AA9EB0227C78AFF83358A53DEACC9D23988EADE8BF76BFFE8A4

Put m=M+1. Each export determines an upward set of affordable grid caps. Its least affordable second coordinates at successive first coordinates form a weakly decreasing length-m sequence in 0,...,m, with m indicating absence. Every sequence defines such a set, including the all-m empty fiber. Multiplicities of the m+1 values sum to m, giving binom(2m,m) sequences by stars and bars.

Any q choices coexist in one table by accepting exactly the minimal points per export using private grid indices. Different tuples are distinguished by forcing a differing export and cap. Equal tuples permit mutual substitution since every feasible demand has a componentwise no-larger replacement, preserving nonnegative additions and existential hiding.

Thus N=binom(2m,m)^q classes require ceil(log2 N) fixed bits, sufficient by ranking tuples jointly. This excludes witness pointers and assumes known schema and unrestricted computation.

If word boundaries are free and empty words allowed, lengths through L give 2^(L+1)-1 words. Ranking by length then lexicographically achieves the exact worst-case floor(log2 N). For q=1,M=1 six classes need two versus three bits. For M=0 both lengths equal q, including one bit for q=1. Prefix-free words cannot improve the fixed bound since padding to maximum length preserves distinctness.\n