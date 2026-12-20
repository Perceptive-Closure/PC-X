import Std

namespace Shared

variable {U V X : Type}
def lawful (p : U → X) (q : V → X) (J : U → V → Prop) :=
  ∀ u v, J u v → p u = q v
def glue (p : U → X) (q : V → X) (J : U → V → Prop) :=
  ∀ u v, p u = q v → J u v
def charge (a : U → Nat) (b : V → Nat) (J : U → V → Prop) (c : U → V → Nat) :=
  ∀ u v, J u v → c u v = a u + b v

theorem install (p : U → X) (q : V → X) (J : U → V → Prop)
    (a : U → Nat) (b : V → Nat) (c : U → V → Nat) (t : Nat)
    (h : lawful p q J) (g : glue p q J) (k : charge a b J c) :
    (∃ u v, J u v ∧ c u v ≤ t) ↔
    (∃ u v, p u = q v ∧ a u + b v ≤ t) := by
  constructor
  · rintro ⟨u,v,w,d⟩
    exact ⟨u,v,h u v w, (k u v w) ▸ d⟩
  · rintro ⟨u,v,e,d⟩
    have w := g u v e
    exact ⟨u,v,w,by rw [k u v w]; exact d⟩

def keep (x y : Bool) := x = y
def one (x y : Bool) := x = true ∧ y = true
def bill (x : Bool) := if x then 1 else 0
def nonePaid (_ : Bool) := 0
def correct (x y : Bool) := bill x + bill y
def over (x y : Bool) := correct x y + 1

theorem full : lawful id id keep ∧ glue id id keep ∧ charge bill bill keep correct := by
  unfold lawful glue charge keep correct
  decide
theorem noPaste : lawful id id one ∧ ¬glue id id one ∧ charge bill bill one correct ∧
    ¬ (∃ x y, one x y ∧ correct x y ≤ 0) := by
  unfold lawful glue charge one correct
  decide
theorem noSum : lawful id id keep ∧ glue id id keep ∧ ¬charge bill bill keep over ∧
    ¬ (∃ x y, keep x y ∧ over x y ≤ 0) := by
  unfold lawful glue charge keep over correct
  decide
theorem localZero : ∃ x y : Bool, x = y ∧ bill x + bill y ≤ 0 := by
  exact ⟨false,false,rfl,by decide⟩

-- Comparing minima through the original and relaxed pair relations.
theorem compression {T : Type} (f g : T → Int) (d : T → T → Int) (r Δ : Int)
    (diag : ∀ x, d x x = 0)
    (swing : ∀ x z, g x - g z ≤ r * d x z + Δ)
    (best x z : T)
    (opt : ∀ y, f best + g best ≤ f y + g y)
    (rel : ∀ i j, f x + r * d x z + g z ≤ f i + r * d i j + g j) :
    0 ≤ (f best + g best) - (f x + r * d x z + g z) ∧
    (f best + g best) - (f x + r * d x z + g z) ≤ Δ := by
  have h := rel best best
  rw [diag, Int.mul_zero] at h
  have a := opt x
  have b := swing x z
  omega

-- Sum of pairwise lower bounds on disjoint terms.
theorem sumBound (s : List (Int × Int)) (h : ∀ p ∈ s, p.1 ≤ p.2) :
    (s.map Prod.fst).sum ≤ (s.map Prod.snd).sum := by
  induction s with
  | nil => exact Int.le_refl _
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons]
    exact Int.add_le_add (h x (by simp)) (ih (fun p hp => h p (by simp [hp])))

#print axioms install
#print axioms full
#print axioms noPaste
#print axioms noSum
#print axioms localZero
#print axioms compression
#print axioms sumBound
end Shared
