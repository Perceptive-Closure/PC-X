import Std

/- R4. A conditional row represents N equiprobable complete inputs with
   the same past observations. Q is q^a, the marginal price at depth a.
   Layer charges count queries across the N inputs. Layer hits count newly
   queried path coordinates across those inputs. This checks deterministic
   incidence inequalities and their aggregation, not the simulator. -/
namespace Rounds

def size (q : Nat) : Nat → Nat
  | 0 => 0
  | a+1 => size q a + q^a

inductive Row (q Q N : Nat) : Nat → Nat → Nat → Prop where
  | nil : Row q Q N 0 0 0
  | deep {j h c x y : Nat} :
      Row q Q N 0 x y → Q ≤ q^j → h * q^j ≤ c →
      Row q Q N 0 (x+h) (y+c)
  | upper {j h c x y : Nat} :
      Row q Q N j x y → q^j ≤ Q → h ≤ N → h * q^j ≤ c →
      Row q Q N (j+1) (x+h) (y+c)

theorem rowBound {q Q N k x y : Nat} (p : Row q Q N k x y) :
    x * Q + size q k * N ≤ y + k * Q * N := by
  induction p with
  | nil => simp [size]
  | @deep j h c x y prev le charge ih =>
      have aux := Nat.mul_le_mul_left h le
      simp only [size, Nat.zero_mul, Nat.add_zero, Nat.add_mul] at ih ⊢
      omega
  | @upper j h c x y prev le bound charge ih =>
      have aux := Nat.mul_le_mul_right (Q - q^j) bound
      rw [Nat.mul_sub, Nat.mul_sub] at aux
      have hh := Nat.mul_le_mul_left h le
      have nn := Nat.mul_le_mul_left N le
      rw [size, Nat.add_mul, Nat.add_mul, Nat.add_mul, Nat.one_mul, Nat.add_mul]
      rw [Nat.mul_comm (q^j) N, Nat.mul_comm Q N]
      omega

/- Group all rounds and all prefix classes. The mass sums to r times
   the number of complete inputs, including rows after early stops. -/
inductive Ledger (q a : Nat) : Nat → Nat → Nat → Prop where
  | nil : Ledger q a 0 0 0
  | add {n h c N x y : Nat} :
      Ledger q a n h c → Row q (q^a) N a x y →
      Ledger q a (n+N) (h+x) (c+y)

theorem sumBound {q a n h c : Nat} (p : Ledger q a n h c) :
    h * q^a + size q a * n ≤ c + a * q^a * n := by
  induction p with
  | nil => simp
  | add prev next ih =>
      have r := rowBound next
      simp only [Nat.add_mul, Nat.mul_add]
      omega

theorem price {q a r b N cost : Nat}
    (p : Ledger q a (r*N) ((r*a+b)*N) cost) :
    (r * size q a + b * q^a) * N ≤ cost := by
  have h := sumBound p
  rw [Nat.add_mul, Nat.add_mul] at h
  have e1 : r*a*N*q^a = a*q^a*(r*N) := by ac_rfl
  have e2 : size q a*(r*N) = r*size q a*N := by ac_rfl
  have e3 : b*N*q^a = b*q^a*N := by ac_rfl
  rw [e1,e2,e3] at h
  rw [Nat.add_mul]
  omega

#print axioms Rounds.rowBound
#print axioms Rounds.price
end Rounds
