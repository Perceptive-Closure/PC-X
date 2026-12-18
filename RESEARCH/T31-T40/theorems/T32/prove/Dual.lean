import Std

/- Finite public decision trees after exact expansion. Duplicate a supported
   child when commands yield different positive numbers of possible replies. -/
namespace T32

inductive Tree where
  | leaf (ok : Bool)
  | node (n m : Nat) (next : Fin (n + 1) → Fin (m + 1) → Tree)

def eval : Tree → Bool
  | .leaf ok => ok
  | .node n m k =>
      (List.finRange (n+1)).any fun a =>
        (List.finRange (m+1)).all fun o => eval (k a o)

def Policy : Tree → Prop
  | .leaf ok => ok = true
  | .node _ _ k => ∃ a, ∀ o, Policy (k a o)

def Refute : Tree → Prop
  | .leaf ok => ok = false
  | .node _ _ k => ∀ a, ∃ o, Refute (k a o)

theorem listed {n : Nat} (x : Fin n) : x ∈ List.finRange n := by
  apply List.mem_iff_get.mpr
  exact ⟨⟨x.val, by simp⟩, by simp⟩

theorem exactDual (t : Tree) :
    (Policy t ↔ eval t = true) ∧ (Refute t ↔ eval t = false) := by
  induction t with
  | leaf ok => simp [Policy, Refute, eval]
  | node n m k ih =>
    rw [Policy, Refute, eval, List.any_eq_true, List.any_eq_false]
    constructor
    · simp only [listed, true_and, List.all_eq_true, true_implies, fun a o => (ih a o).1]
    · simp only [listed, true_implies, ← Bool.eq_false_iff, List.all_eq_false,
                 true_and, fun a o => (ih a o).2]

#print axioms exactDual
end T32
