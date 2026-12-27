import XuGap.CurlPrimitive

/-!
# Left rotation on the local multiplet, Xu Appendix B.1

V is the graded vector space of point fields. Each charge is the
linear action on that space, with the graded signs already included.
The mixed brackets use the phase of WeylActions. π below can be any
linear map annihilating q-exact fields. It need not commute with Q.
-/
noncomputable section
namespace XuGap

/-- Physical field identities before testing or passing to cohomology.
The representative B for the curl of q' j includes the factor −2 c_X. -/
structure RotationFields (V : Type*) [AddCommGroup V] [Module ℂ V] where
  Q : Fin 2 → Module.End ℂ V
  q : Module.End ℂ V
  q' : Module.End ℂ V
  p : Fin 2 → Module.End ℂ V
  d : Fin 2 → Module.End ℂ V
  j : Fin 2 → V
  l : Fin 2 → V
  X : V
  Xstar : V
  B : V
  QQ : ∀ i k v, Q i (Q k v) + Q k (Q i v) = 0
  qq' : ∀ v, q (q' v) + q' (q v) = 0
  sq : ∀ v, q' (q' v) = 0
  qQ : ∀ i v, q (Q i v) + Q i (q v) = (2:ℂ) • d i v
  q'Q : ∀ i v, q' (Q i v) + Q i (q' v) = (2:ℂ) • p i v
  Qp : ∀ i k v, Q i (p k v) = p k (Q i v)
  qp : ∀ i v, q (p i v) = p i (q v)
  dQ : ∀ i k v, d i (Q k v) = Q k (d i v)
  chiral : q' X = 0
  anomaly : ∀ i, q (j i) - q' (l i) = Q i X
  adj_j : Q 1 (j 0) - Q 0 (j 1) = q' Xstar
  adj_l : Q 1 (l 0) - Q 0 (l 1) = q Xstar
  special : p 1 (q' (j 0)) - p 0 (q' (j 1)) = q B

variable {V W : Type*} [AddCommGroup V] [Module ℂ V] [AddCommGroup W] [Module ℂ W]
  (R : RotationFields V) (π : V →ₗ[ℂ] W) (hq : ∀ v, π (R.q v) = 0)

def RotationFields.A (i k : Fin 2) : V := R.Q k (R.q' (R.j i))

def RotationFields.v₀ : V := (R.d 1 (R.j 0) - R.d 0 (R.j 1)) -
  (R.p 1 (R.l 0) - R.p 0 (R.l 1))

theorem RotationFields.qq_j (i : Fin 2) : R.q (R.q' (R.j i)) = (-2:ℂ) • R.p i R.X := by
  have h := congrArg R.q' (R.anomaly i)
  rw [map_sub, R.sq, sub_zero] at h
  have a := R.q'Q i R.X
  rw [R.chiral, map_zero, add_zero] at a
  rw [eq_neg_of_add_eq_zero_left (R.qq' _), h, a, neg_smul]

theorem RotationFields.trace_A : R.A 0 1 - R.A 1 0 =
    (2:ℂ) • (R.p 1 (R.j 0) - R.p 0 (R.j 1)) := by
  have e := congrArg R.q' R.adj_j
  rw [map_sub, R.sq] at e
  unfold RotationFields.A
  linear_combination (norm := module) R.q'Q 1 (R.j 0) - R.q'Q 0 (R.j 1) - e

theorem RotationFields.Q_square (i : Fin 2) (x : V) : R.Q i (R.Q i x) = 0 := by
  have h := R.QQ i i x
  rw [← two_smul ℂ] at h
  exact (smul_eq_zero.mp h).resolve_left two_ne_zero

theorem RotationFields.anomaly_twice :
    R.Q 0 (R.Q 1 R.X) = -R.v₀ + R.q (R.q' R.Xstar) := by
  have a := congrArg (R.Q 0) (R.anomaly 1)
  have b := congrArg (R.Q 1) (R.anomaly 0)
  have c := congrArg R.q R.adj_j
  have e := congrArg R.q' R.adj_l
  simp only [map_sub] at a b c e
  unfold RotationFields.v₀
  linear_combination (norm := module)
    (1/2:ℂ) • (-a + b + c - e - R.qq' R.Xstar + R.QQ 0 1 R.X +
      R.qQ 0 (R.j 1) - R.q'Q 0 (R.l 1) - R.qQ 1 (R.j 0) + R.q'Q 1 (R.l 0))

theorem RotationFields.q_commutator (v : V) :
    R.d 1 (R.Q 0 v) - R.d 0 (R.Q 1 v) =
      (1/2:ℂ) • (R.Q 0 (R.Q 1 (R.q v)) - R.q (R.Q 0 (R.Q 1 v))) := by
  have e := congrArg (R.Q 0) (R.qQ 1 v)
  rw [map_add, map_smul, ← R.dQ] at e
  linear_combination (norm := module) (1/2:ℂ) • (R.qQ 0 (R.Q 1 v) - e)

include hq

theorem RotationFields.q_reduction (i : Fin 2) (v : V) :
    π (R.Q i (R.q v)) = (2:ℂ) • π (R.d i v) := by
  have e := congrArg π (R.qQ i v)
  rwa [map_add, hq, zero_add, map_smul] at e

theorem RotationFields.dA (i : Fin 2) :
    π (R.d 1 (R.A i 0)) - π (R.d 0 (R.A i 1)) = π (R.p i R.v₀) := by
  rw [← map_sub, RotationFields.A, RotationFields.A, R.q_commutator, R.qq_j,
    map_smul, map_sub, hq, sub_zero, map_smul, map_smul, R.Qp, R.Qp, R.anomaly_twice,
    map_add, map_neg, ← R.qp, map_smul, map_add, map_neg, hq]
  module

theorem RotationFields.pA (i : Fin 2) :
    π (R.p 1 (R.A 0 i)) - π (R.p 0 (R.A 1 i)) = (2:ℂ) • π (R.d i R.B) := by
  rw [← map_sub, RotationFields.A, RotationFields.A, ← R.Qp, ← R.Qp, ← map_sub,
    R.special, R.q_reduction π hq]

#print axioms XuGap.RotationFields.qq_j
#print axioms XuGap.RotationFields.trace_A
#print axioms XuGap.RotationFields.Q_square
#print axioms XuGap.RotationFields.anomaly_twice
#print axioms XuGap.RotationFields.q_commutator
#print axioms XuGap.RotationFields.q_reduction
#print axioms XuGap.RotationFields.dA
#print axioms XuGap.RotationFields.pA

end XuGap
