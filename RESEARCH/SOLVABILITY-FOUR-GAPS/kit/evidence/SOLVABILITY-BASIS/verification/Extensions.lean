import Std

namespace Limits

-- Every selector in the represented class has some total code.
theorem diagonal (run : Nat → Nat → Nat → Option Bool)
    (s : Nat → Bool)
    (coded : ∃ e, ∀ x, ∃ t, run e x t = some (s x))
    (meets : ∀ e t b, run e e t = some b → s e ≠ b) : False := by
  obtain ⟨e,h⟩ := coded
  obtain ⟨t,p⟩ := h e
  exact meets e t (s e) p rfl

-- A fixed-tariff witness pair for unrestricted integer dial components.
theorem sameSummary {X : Type} (a b : X) (cost : Int)
    (pen : X → X → Int)
    (tri : ∀ i j k, pen i k ≤ pen i j + pen j k)
    (cover : pen a b ≤ cost) (z : X) :
    min (pen a z) (cost + pen b z) = pen a z := by
  have h := tri a b z
  omega

-- Two possible true values with a common observation force a radius.
theorem lowerRadius (low high guess error : Int)
    (h1 : guess - low ≤ error) (h2 : high - guess ≤ error) :
    high - low ≤ 2*error := by omega

-- An integer point cannot evade the gap between opposite closed bands.
def loss (a b x : Int) : Int := max 0 (max (a-x) (x-b))
theorem bandGap (a b c d x : Int) :
    c-b ≤ loss a b x + loss c d x := by
  unfold loss
  omega
theorem bandExact (a b c d x : Int) (ab : a ≤ b) (bx : b ≤ x)
    (xc : x ≤ c) (cd : c ≤ d) :
    c-b = loss a b x + loss c d x := by
  unfold loss
  omega

-- C1 reconstructs the coordinates with permitted cones. Generic scales.
theorem separate {X F H : Type} (K : F → H → Nat) (cone : X → H)
    (env : F → X → Nat) (probe : ∀ f z, K f (cone z) = env f z)
    (f g : F) (eq : ∀ h, K f h = K g h) : ∀ x, env f x = env g x := by
  intro x
  rw [← probe, ← probe, eq]

#print axioms diagonal
#print axioms sameSummary
#print axioms lowerRadius
#print axioms bandGap
#print axioms bandExact
#print axioms separate
end Limits
