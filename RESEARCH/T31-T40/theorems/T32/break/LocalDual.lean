import Init

/- A is the public command menu (or Unit for a compulsory wait).
   S lists all immediately guarded prefixes. For a command and released
   letter, reach describes all compatible child prefixes. K o can be empty.
   Legality, nonempty rows and initial validity are external premises. -/
namespace BreakT32

variable {A S O P : Type}
variable (K : O → Type) (guard : A → S → Prop) (reach : A → O → P → Prop)
         (covers : (o : O) → K o → P → Prop)

def common : Prop :=
  ∃ a, (∀ s, guard a s) ∧
    ∃ f : (o : O) → (∃ p, reach a o p) → K o,
      ∀ o live p, reach a o p → covers o (f o live) p

def refute : Prop :=
  ∀ a, (∃ s, ¬ guard a s) ∨
    ∃ o, (∃ p, reach a o p) ∧
      ∀ k, ∃ p, reach a o p ∧ ¬ covers o k p

theorem dual : ¬ common K guard reach covers ↔ refute K guard reach covers := by
  classical
  constructor
  · intro failure a
    by_cases ok : ∀ s, guard a s
    · right
      apply Classical.byContradiction
      intro noLetter
      have wins : ∀ o, (∃ p, reach a o p) →
          ∃ k, ∀ p, reach a o p → covers o k p := by
        intro o live
        apply Classical.byContradiction
        intro impossible
        apply noLetter
        refine ⟨o, live, ?_⟩
        intro k
        apply Classical.byContradiction
        intro noPrefix
        apply impossible
        refine ⟨k, ?_⟩
        intro p hp
        apply Classical.byContradiction
        intro fault
        exact noPrefix ⟨p, hp, fault⟩
      exact failure ⟨a, ok, fun o live => Classical.choose (wins o live),
        fun o live => Classical.choose_spec (wins o live)⟩
    · left
      apply Classical.byContradiction
      intro noGuardFailure
      apply ok
      intro s
      apply Classical.byContradiction
      intro fault
      exact noGuardFailure ⟨s, fault⟩
  · intro bad good
    obtain ⟨a, ok, f, coversAll⟩ := good
    rcases bad a with ⟨s, fault⟩ | ⟨o, live, lose⟩
    · exact fault (ok s)
    · obtain ⟨p, hp, fault⟩ := lose (f o live)
      exact fault (coversAll o live p hp)

#print axioms dual

end BreakT32
