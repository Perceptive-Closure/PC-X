import Init
set_option autoImplicit false

/- Answer-adaptive feasibility and answer-independent selection on the
   answer-erased tree. Each terminal stores its entire path guard, feasible
   hidden set and demanded output. Pad unequal arities with duplicates. -/
namespace T40

inductive Tree (X R Y A E : Type) where
  | leaf (ok : Prop) (on : X → Prop) (want : X → Y)
  | node (k : A → E → Tree X R Y A E)
         (m : A → E → X → R) (ref : A → E → R)

variable {X R Y A E : Type}

-- S encodes the received answers. The leaf test is vacuous only for an
-- impossible transcript. Every skeleton leaf itself has an anchor below.
def adaptive : Tree X R Y A E → (X → Prop) → Prop
  | .leaf ok on w, S => ∃ y, ∀ x, on x → S x → ok ∧ w x = y
  | .node k m _, S => ∃ a, ∀ e r, adaptive (k a e) (fun x => S x ∧ m a e x = r)

-- D encodes equality of all measurements made so far.
def fixed : Tree X R Y A E → (X → X → Prop) → Prop
  | .leaf ok on w, D => ok ∧ ∀ u v, on u → on v → D u v → w u = w v
  | .node k m _, D => ∃ a, ∀ e, fixed (k a e) (fun u v => D u v ∧ m a e u = m a e v)

-- For affine leaves z is x + u - v. The last implication follows by
-- cancellation. The synthetic answers can differ on different edges.
def anchored : Tree X R Y A E → (X → Prop) → (X → X → Prop) → Prop
  | .leaf _ on w, S, D =>
      ∃ x, on x ∧ S x ∧ ∀ u v, on u → on v → D u v →
        ∃ z, on z ∧ S z ∧ (w z = w x → w u = w v)
  | .node k m ref, S, D =>
      ∀ a e, anchored (k a e) (fun x => S x ∧ m a e x = ref a e)
        (fun u v => D u v ∧ m a e u = m a e v)

theorem extract (t : Tree X R Y A E) (S : X → Prop) (D : X → X → Prop)
    (h : anchored t S D) (p : adaptive t S) : fixed t D := by
  induction t generalizing S D with
  | leaf ok on w =>
      obtain ⟨x, hx, sx, lift⟩ := h
      obtain ⟨y, f⟩ := p
      refine ⟨(f x hx sx).1, ?_⟩
      intro u v hu hv d
      obtain ⟨z, hz, sz, g⟩ := lift u v hu hv d
      exact g ((f z hz sz).2.trans (f x hx sx).2.symm)
  | node k m ref ih =>
      obtain ⟨a, f⟩ := p
      exact ⟨a, fun e => ih a e _ _ (h a e) (f e (ref a e))⟩

theorem restore [Nonempty Y] (t : Tree X R Y A E) (S : X → Prop) (D : X → X → Prop)
    (h : ∀ u v, S u → S v → D u v) (p : fixed t D) : adaptive t S := by
  induction t generalizing S D with
  | leaf ok on w =>
      obtain ⟨valid, f⟩ := p
      by_cases hx : ∃ x, on x ∧ S x
      · obtain ⟨x, ox, sx⟩ := hx
        exact ⟨w x, fun u ou su => ⟨valid, f u x ou ox (h u x su sx)⟩⟩
      · obtain ⟨y⟩ := (inferInstance : Nonempty Y)
        exact ⟨y, fun u ou su => False.elim (hx ⟨u, ou, su⟩)⟩
  | node k m ref ih =>
      obtain ⟨a, f⟩ := p
      refine ⟨a, fun e r => ih a e _ _ ?_ (f e)⟩
      intro u v su sv
      exact ⟨h u v su.1 sv.1, su.2.trans sv.2.symm⟩

theorem criterion [Nonempty Y] (t : Tree X R Y A E)
    (h : anchored t (fun _ => True) (fun _ _ => True)) :
    adaptive t (fun _ => True) ↔ fixed t (fun _ _ => True) :=
  ⟨extract t _ _ h, restore t _ _ (fun _ _ _ _ => True.intro)⟩

#print axioms criterion
end T40
