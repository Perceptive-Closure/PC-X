# Direct solution of the tolerance-band challenge

For a band [a,b] write its adjustment as d(x) = max(a-x, 0, x-b). In
particular this vanishes exactly on the band. Write F for the sum of the n
adjustments, with one term per occurrence. Sort the distinct members of

    {L,U} union {a_i,b_i for each i}

as e_0 < ... < e_(m-1). Form the following integer from the raw data.

    M = min over j of sum over i of max(a_i-e_j, 0, e_j-b_i).

Choose the first e_j giving M. This setting is feasible precisely when the
budget is at least M, and no other setting can make a smaller budget feasible.

Indeed, on the open gap between consecutive e_j and e_(j+1), each band lies to
the left, lies to the right, or contains the gap. Its adjustment is respectively
x-b, a-x, or zero there. The same expression holds at the ends by continuity,
even for a point band at one end. Thus for any real t in [0,1],

    F((1-t)e_j + t e_(j+1)) = (1-t)F(e_j) + t F(e_(j+1)) >= M.

These closed segments cover the dial. The chosen endpoint attains M by
construction. In fact the minimizers are the minimizing endpoints together
with the segments whose two ends both minimize.

For a cap P/Q with integers P >= 0 and Q > 0, accept iff Q M <= P, including
equality. To certify rejection, supply the sorted endpoint table with each
F(e_j). The verifier reconstructs the partition from the input, recomputes
each row and checks Q F(e_j) > P at every row. The interpolation argument
extends these finitely many strict inequalities to the whole dial. The table
can also be regenerated given just the input.

All individual minima are zero. They can be attained simultaneously exactly
when max_i a_i <= min_i b_i, since then the largest left endpoint belongs to
every band and conversely a common setting must lie between those extrema.
The sum of independent minima merely gives the lower bound zero and cannot
reject any allowed cap. Intersection settles zero cost and a nonempty
intersection suffices for every allowed cap. With empty intersection one
still needs a positive threshold. On [0,9] the bands [0,2] and [7,9] have
empty intersection and price 5, so 9/2 fails and 5 succeeds.

There are m <= 2n+2 partition points. Comparison sorting uses O(n log(n+1))
comparisons. The scan makes m objective evaluations, exactly mn single-band
evaluations, and O(mn) additions and comparisons. Rechecking the chosen
setting costs another n single-band evaluations. If the largest signed input
coordinate needs w bits, each distance is at most U-L and totals are at most
n(U-L). Coordinates, indices and running sums fit in W = O(w + log(n+1))
bits. With p and q the bit lengths of P and Q, the binary input has size at
most O(nw + log(n+1) + p + q) bits under ordinary length-delimited integer
coding. Reading, sorting, scanning and deciding one budget take
O((n log(n+1) + mn) W + W q + p + q) bit operations with ordinary integer
arithmetic and schoolbook multiplication. A verifier checking a separate
product per row pays the final comparison cost m times. Storage for the
input, partition and optional table is O(nW + p + q) bits. Both the setting
and M are exact integers of at most W bits each. No real approximation or
dependence on the number of dial ticks is needed. This is the specified
elementary partition method and claims no speedup.
