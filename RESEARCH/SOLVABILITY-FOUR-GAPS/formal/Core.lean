import Std
namespace Gaps

variable {X I P B : Type}
def patternWitness (pat : I → X → P) (s : X → B → Prop) (i : I) (x : X) (b : B) :=
  ∃ y, pat i y = pat i x ∧ s y b

def visible (pat : I → X → P) (s : X → B → Prop) :=
  ∀ x b, ¬ s x b → ∃ i, ¬ patternWitness pat s i x b

theorem local_iff (pat : I → X → P) (s : X → B → Prop) :
    visible pat s ↔ ∃ g : I → P → B → Prop, ∀ x b, s x b ↔ ∀ i, g i (pat i x) b := by
  classical
  constructor
  · intro v
    refine ⟨fun i p b => ∃ y, pat i y = p ∧ s y b, ?_⟩
    intro x b
    constructor
    · exact fun h _ => ⟨x,rfl,h⟩
    · intro h
      apply Classical.byContradiction
      intro hn
      obtain ⟨i,f⟩ := v x b hn
      exact f (h i)
  · rintro ⟨g,h⟩ x b hn
    apply Classical.byContradiction
    intro no
    apply hn
    apply (h x b).mpr
    intro i
    have m : patternWitness pat s i x b := Classical.byContradiction (fun f => no ⟨i,f⟩)
    obtain ⟨y,e,a⟩ := m
    rw [← e]
    exact (h y b).mp a i

def up (r : (I → Nat) → Prop) (b : I → Nat) :=
  ∃ a, r a ∧ ∀ i, a i ≤ b i

def joint (p q : (I → Nat) → Prop) (b : I → Nat) :=
  ∃ x y, p x ∧ q y ∧ ∀ i, x i + y i ≤ b i

theorem compose (p q : (I → Nat) → Prop) (b : I → Nat) :
    joint p q b ↔ joint (up p) (up q) b := by
  constructor
  · rintro ⟨x,y,a,c,h⟩
    exact ⟨x,y,⟨x,a,fun _ => Nat.le_refl _⟩,⟨y,c,fun _ => Nat.le_refl _⟩,h⟩
  · rintro ⟨x,y,⟨s,a,m⟩,⟨t,c,n⟩,h⟩
    exact ⟨s,t,a,c,fun i => Nat.le_trans (Nat.add_le_add (m i) (n i)) (h i)⟩

theorem probe (x b : I → Nat) (M : Nat) (h : ∀ i, b i ≤ M) :
    (∀ i, x i + (M - b i) ≤ M) ↔ (∀ i, x i ≤ b i) := by
  constructor <;> intro p i <;> specialize p i <;> specialize h i <;> omega

theorem jointEscape (c : Prop) :
    ((c ∨ ∃ j : Nat, j % 2 = 0 ∧ j % 2 = 1) ↔ c) := by
  constructor
  · rintro (h|⟨j,a,b⟩)
    · exact h
    · omega
  · exact Or.inl

theorem horizon (full : Prop) (viable : Nat → Prop) (m : Nat)
    (necessary : ∀ t, full → viable t)
    (cut : ¬full → ¬viable m) : full ↔ viable m := by
  exact ⟨necessary m,fun v => Classical.byContradiction (fun n => cut n v)⟩

-- Integer masses in units of a common positive rational denominator.
theorem align (a b x n : Nat) (tight : a + b + x = n) :
    a = n - b - x ∧ a + x = n - b := by omega
theorem noBlock (a b x n t : Nat) (stab : n ≤ a + b + x)
    (leftWorse : a + x ≤ t) (rightWorse : t + b + x < n) : False := by omega

theorem lowerTranscript (ask : I → Prop) (real : I → Prop)
    (miss : ∀ i, ¬ask i → real i) (correct : ∀ i, ¬real i) : ∀ i, ask i :=
  fun i => Classical.byContradiction (fun h => correct i (miss i h))

#print axioms local_iff
#print axioms compose
#print axioms probe
#print axioms jointEscape
#print axioms horizon
#print axioms align
#print axioms noBlock
#print axioms lowerTranscript
end Gaps
