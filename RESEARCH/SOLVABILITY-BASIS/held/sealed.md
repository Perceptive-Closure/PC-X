# Sealed challenge v1 | A common setting for tolerance bands

A calibration dial can be set anywhere on [L,U] with L,U integers and L < U. Instrument i has a nonempty closed tolerance interval [a_i,b_i] with integer endpoints inside the dial range. Its adjustment at setting x is the shortest distance to that interval. The same x serves every instrument. There are n >= 1 instruments and repeated bands count separately. For a nonnegative rational cap B, can total adjustment be kept at most B?

## Fixed target

For the full family derive a sharp bound from the raw endpoints, prove it for every real setting, and exhibit a setting attaining it. Give the budget verdict including equality and the condition for attaining all individual minima. Produce a finite checkable lower-bound argument for rejected budgets. Account for arithmetic, input size and output precision. Any correct explicit finite construction with a proved global bound qualifies. An exhaustive search without a proof covering the continuum does not.

## Prior baseline

Independent adjustment minimizes each term separately and sums these minima as a lower bound. A second baseline directly checks the intersection of the bands for zero total adjustment. Compare what each decides with the full positive-budget question. The native reference method for independent review is to partition the dial at all the band endpoints and use affine interpolation on each resulting closed segment. Count evaluation costs. A recovery of this elementary fact provides coverage only. Claim an improvement only for a proved additional conclusion or resource comparison.

## Deterministic finite checks

Use each row at every listed cap. The notation [t] means [t,t]. The tests supply no labels.

| ID | Dial | Bands in input order | Caps |
| --- | --- | --- | --- |
| A | [-5,6] | [1,5], [-4,2], [0,3] | 0, 1/2 |
| B | [-4,7] | [2,7], [-4,2], [2] | 0 |
| C | [0,9] | [7,9], [0,2] | 0, 9/2, 5, 11/2 |
| D | [-8,8] | [-6], [4,8], [-6], [-8,8] | 9, 10 |
| E | [0,10] | [9,10], [0,1], [7,8], [2,3] | 8, 23/2, 12 |
| F | [0,10] | [0,1], [7,8], [9,10], [2,3], [4,6] | 11, 12 |
| G | [0,6] | [6], [0], [0], [0,6] | 5, 6 |
| H | [-1000000000,1000000000] | [1000000000], [-1000000000] | 1999999999, 2000000000 |

Also enumerate ordered lists of lengths 1 through 4 over all six nonempty closed integer-ended bands in [0,2], lexicographically by (a,b) with repetition. Test caps k/2 for integers k from 0 through 8. This gives 1,554 lists and 13,986 budget judgments. No random generation. Limit the comparison to those lists and the eight rows above, 30 seconds of CPU time and 256 MiB per implementation. A cap overrun leaves the check incomplete.

## Pass and falsification

Freeze the native theorem and the definitions used to derive it before disclosure. Score the unmodified theorem against the full target. Support its transfer by a proof and commission an independent native proof or counterexample. For finite verification, independently evaluate the objective at each distinct partition endpoint, including L and U, using exact rational arithmetic. Compare minimum values and budget verdicts, then evaluate the proposed attaining setting directly. Ties admit any attaining setting. Expect the separate-minima baseline to be insufficient on separated bands and simple intersection alone to miss some feasible positive caps. Any wrong value, false verdict, invalid attaining setting or false lower bound falsifies the corresponding claim. Record the first discrepancy and minimize by list length, endpoint tuple and cap on the small grid. A discrepancy in a checker alone calls for a corrected rerun. Keep later revisions separate. Agreement on finite tests never proves the general theorem.
