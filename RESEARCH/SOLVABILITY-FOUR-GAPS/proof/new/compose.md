# Independent composition proofs

Inputs read 2026-12-21T11:01:47.3460832Z, SHA-256. locks/native.md A027B83A3BABFA6F447E7D81D27392CE557A51C94EFB5DC08C6DA506409DA93C.
locks/compose.md 2487CE989D882AA9EB0227C78AFF83358A53DEACC9D23988EADE8BF76BFFE8A4.

## C1a | Soundness, completeness, reduction

At each exported assignment z let P(z) be the finite set of successful demands, retaining a producing record for each vector. With fixed common script coordinates, compatible matching assignments and disjoint private fields, joining gives all coordinate sums and hiding takes unions over extensions. Any two matching records supply their compatible joint witness. Conversely a joint witness restricts to the two records. For interactions this uses complete causal tables. Induction in time or topological order forces each next state and public observation using the script and selected policy on the reached key. Check statuses conditional on activation before declaring required failures. A preselected script may specify different reactions at different histories. Independent Cartesian modes cannot be substituted for correlated modes.

Every member of a finite set dominates a minimal member. Replacing a record by a cheaper one at identical exposed data preserves compatibility and weakly decreases any joined sum. This proves equality of final minima before and after intermediate reductions, since reduced witnesses are also real and every raw witness has a reduced substitute. The same proof works for projection by union. Joining commutes with projecting away only fields no longer observed. Projecting a shared bit early accepts a left requirement zero and right requirement one. Backpointers recover an attaining record, with no claim to preserve all ties.

## C1b | Examples

Two correlated script costs (1,0) and (0,1) sum to robust one versus separate maxima totaling two. A common setup needed by either module costs one on the OR of two flags, charged once by its factor, versus twice when separately billed. A first component writes state zero and a second requires one, so isolated feasibility is misleading. If nature emits bit b publicly and a second decision must copy it, a table on the two histories succeeds where one fixed action fails. If b is hidden the two keys coincide and no table succeeds. Conditional costs one on b=0 upstream and one on b=1 downstream again have robust sum one. These use ordinary causal evaluation and explicit fields.

## C2a | Contexts, both directions

Equal antichains at every z imply equal budget behavior by C1a through all allowed contexts. Conversely unequal finite antichains have unequal upward closures because the minimal elements of each closure recover its antichain. Take a differing point b from one antichain outside the other's closure and force its z with that cap. This distinguishes, including empty fibers. With scalar robust cap and arbitrary coordinate surcharges, take H=max_i b_i and surcharge H-b_i on coordinate i, testing max_i(d_i+H-b_i)<=H. If surcharges only distinguish modes, this proves the claim for one scalar per mode, not for inaccessible resource coordinates (swapping two resource costs with the same maximum is invisible).

## C2b | Limits

Identical exported cost zero with different hidden actions is indistinguishable until an intervention forbids one, so hidden interventions require re-audit or additional exposed data. Likewise a hidden tie disappears under one representative, and a numerical summary lacks action recovery without stored witnesses. Lifting modes, freezing actions or assigning rights must operate on exposed data before its elimination.

## C3 | Bits in both directions

At each of q keys enumerate one allowed private index per chosen grid antidiagonal point, rejecting unused indices. Distinct subsets give distinct minimal sets and C2a separates them. There are 2^(q(M+1)) possibilities, requiring at least q(M+1) worst-case bits even with variable-length binary words (count all shorter words). For a full grid upward set write the minimum second coordinate for each first coordinate, sentinel M+1 for none. This nonincreasing sequence is encoded by unit downward steps from M+1 and one output marker at each first coordinate. At most 2(M+1) bits per key suffice, excluding witness data and the known indexing scheme.

## C4a | Elimination, rejection and cost

Assign each local factor to a covering bag once. Root the supplied tree. For each bag assignment compute local sums and failure. For each child use its message at the matching separator assignment and add possible child demands. Combine one child at a time. Project by taking the union over bag extensions for each parent separator. The running intersection property ensures the only overlap with the exterior is the separator. Induction gives exactly all attainable sums before reduction, then C1a applies. Store split choices, assignments and child pointers for reconstruction. Empty or unaffordable root tables certify rejection with all recurrences checkable by rescanning.

For caps through B discard excess by nonnegativity, or saturate each coordinate at B+1 to mark overflow. With L=(B+2)^k use dense exact sum tables and at most L^2 pairs per fold. Upward closure by coordinate scans costs O(kL) per table and equivalently combines by existence of a budget split, never by giving both children the whole cap. At most h a^w bag assignments and (h-1)a^w child folds give O(h a^w k L^2) elementary coordinate operations plus explicit factor evaluations, separator indexing and projections, bag validation, pointer costs and integer bit arithmetic. Storage O(h a^w L) entries including intermediate folds, plus input, with assignments and pointer sizes charged. This is not polynomial in binary log B. No decomposition search is included.

## C4b | Signed scalar

Keep just the minimum finite signed total per separator with infinity for failure. A lower subtotal remains better after identical extensions regardless of sign. The same induction and witness tracing hold with one addition and comparison per alternative, no L factor. A subtotal exceeding the budget may be repaired by later negative terms, so early clipping is unsound. Charge the bit length of sums up to total absolute input bills.

## C5a | Envelope and fixed tariff

In a compact metric setting proper nonnegative lower semicontinuous f attains the finite envelope minimum for finite r>=0. Triangle inequality makes E_r f r-Lipschitz, diagonal choice gives E_r f<=f, and every r-Lipschitz minorant is below E_r f by applying its inequality at every x. Thus equality is equivalent to an r-Lipschitz bill. Independent additive matching uses a common setting and infimum of sums as in F2a. A penalty instead permits different settings. For a finite continuous tariff T, sup_f [min_x(f(x)+T(x))-min_{x,z}(f(x)+r d(x,z)+T(z))] equals max_{x,z}(T(x)-T(z)-r d(x,z)). The upper bound evaluates the hard choice at a relaxed minimizing x. For equality take f zero at the maximizing x and infinite elsewhere. Without continuity replace maxima by appropriate suprema where defined. For example T(x)=x on [0,1) and T(1)=0 is lower semicontinuous but lacks a maximum at r=0.

## C5b | Slopes and limits

If both bills are Lipschitz, replacing either endpoint by its partner gives loss at most max(0,min(L_f,L_T)-r) times diameter. Two points at that diameter with opposing linear costs attain the bound. At r equal to the smaller slope the value is exact but a mismatched optimizer may tie. Strict excess forces equality of settings. On a finite integer band the least integer slope recovering all values of a finite bill is ceil(max_{x!=z} positive_part(f(x)-f(z))/d(x,z)), zero for a singleton, by the envelope test. On a consecutive unit grid adjacent absolute differences suffice by telescoping. If bills range over integers 0..M, slope M recovers them on that grid, sharp on two adjacent endpoints. Price agreement alone does not enforce an allowed action, correct history or prefix safety. A zero-cost harmful action can tie a safe action unless its failure is encoded. Scalar tariff observations are narrower than C2a's full assignment and coordinate tests.
