/- T31. Public-history tree after forming exact information sets.
   X includes clock, phase and all remaining accounts. A forced node can have
   just one admissible action. "available" includes all immediate tests,
   nonempty support and being live. "record" selects genuine children. -/
import Init
set_option autoImplicit false

namespace T31

structure Game (X A Y : Type) where
  stopOK : X → Prop
  available : X → A → Prop
  record : X → A → Y → Prop
  child : X → A → Y → X

inductive Plan (A Y : Type) where
  | stop
  | issue (action : A) (after : Y → Plan A Y)

variable {X A Y : Type} (g : Game X A Y)

def good : Nat → X → Plan A Y → Prop
  | _, x, .stop => g.stopOK x
  | 0, _, .issue _ _ => False
  | n+1, x, .issue a f =>
      g.available x a ∧ ∀ y, g.record x a y → good n (g.child x a y) (f y)

def K (n : Nat) (x : X) (a : A) : Prop :=
  g.available x a ∧ ∀ y, g.record x a y → ∃ q, good g n (g.child x a y) q

theorem first (n : Nat) (x : X) (a : A) :
    K g n x a ↔ ∃ f, good g (n+1) x (.issue a f) := by
  classical
  constructor
  · rintro ⟨ha, h⟩
    let f := fun y => if hy : g.record x a y then Classical.choose (h y hy) else Plan.stop
    refine ⟨f, ha, ?_⟩
    intro y hy
    dsimp [f]
    rw [dif_pos hy]
    exact Classical.choose_spec (h y hy)
  · rintro ⟨f, ha, h⟩
    exact ⟨ha, fun y hy => ⟨f y, h y hy⟩⟩

def follows : Nat → X → Plan A Y → Prop
  | _, x, .stop => g.stopOK x
  | 0, _, .issue _ _ => False
  | n+1, x, .issue a f =>
      K g n x a ∧ ∀ y, g.record x a y → follows n (g.child x a y) (f y)

theorem switching (n : Nat) (x : X) (p : Plan A Y) :
    good g n x p ↔ follows g n x p := by
  induction n generalizing x p with
  | zero => cases p <;> rfl
  | succ n ih =>
    cases p with
    | stop => rfl
    | issue a f =>
      constructor
      · intro hg
        exact ⟨(first g n x a).mpr ⟨f, hg⟩,
          fun y hy => (ih _ _).mp (hg.2 y hy)⟩
      · rintro ⟨hk, hf⟩
        exact ⟨hk.1, fun y hy => (ih _ _).mpr (hf y hy)⟩

#print axioms first
#print axioms switching

end T31
