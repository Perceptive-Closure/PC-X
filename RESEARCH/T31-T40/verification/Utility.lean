import Std

/- Exact certificate for cleared rational U1 endpoint triples. Every mass is
measured in a common unit. I and N are the constant decisions, including
possibly wasted purchases. L,H and R,S are the two favorable-only and the
two reversed-bit rules. Nonnegative costs may include wasted purchases.
The derivation of the endpoint model and extension by continuity to real
mixtures are separate paper arguments. -/
namespace Utility

theorem priceFaces (D X Y C I N L H R S : Nat)
    (total : D = I + N + L + H + R + S)
    (positive : 8*X = 8*I + 5*L + 6*H + 3*R + 2*S)
    (negative : 8*Y = 8*I + 3*L + 2*H + 5*R + 6*S)
    (charge : 3*(L+R) + 8*(H+S) ≤ 8*C)
    (falseIssue : 3*Y ≤ D) :
    11*X ≤ 4*C + 5*D ∧ 9*X ≤ 7*D := by
  constructor <;> omega

theorem exposure (D X Y Z : Nat)
    (affine : 4*Z + X = 5*Y)
    (floor : D ≤ 4*Z)
    (falseIssue : 3*Y ≤ D)
    (coverage : 2*D ≤ 3*X) :
    3*X = 2*D ∧ 3*Y = D ∧ 4*Z = D := by
  omega

theorem originalPrice (D L H C : Nat)
    (mass : L + H ≤ D)
    (classification : 4*D ≤ 3*(L+2*H))
    (charge : 3*L + 8*H ≤ 8*C) :
    7*D ≤ 12*C := by
  omega

#print axioms priceFaces
#print axioms exposure
#print axioms originalPrice

end Utility
