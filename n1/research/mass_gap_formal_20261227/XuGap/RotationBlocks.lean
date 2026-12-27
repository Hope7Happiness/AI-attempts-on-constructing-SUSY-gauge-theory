import XuGap.RotationAlgebra

/-!
# Symmetric stress tensor and the mixed trace, Xu Appendix B.1

Use the common proportionality in the multiplet Ward identity. In pairs
of spinor slots the metric is ε ⊗ ε, so only the two mixed blocks have
a metric trace. The second is the transpose of the first.
-/
noncomputable section
namespace XuGap
variable {V W : Type*} [AddCommGroup V] [Module ℂ V] [AddCommGroup W] [Module ℂ W]
  (R : RotationFields V) (π : V →ₗ[ℂ] W) (hq : ∀ v, π (R.q v) = 0)

def spinEpsilon (i k : Fin 2) : ℂ :=
  if i = k then 0 else if i = 0 then 1 else -1

def RotationFields.Tpp (i k : Fin 2) : V :=
  (1/2:ℂ) • ((R.A i k - R.p k (R.j i)) + (R.A k i - R.p i (R.j k)))

def RotationFields.Tmm (i k : Fin 2) : V :=
  (1/2:ℂ) • ((R.Q k (R.q (R.l i)) - R.d k (R.l i)) +
    (R.Q i (R.q (R.l k)) - R.d i (R.l k)))

/-- Mixed block of the symmetric part, before the trace subtraction. -/
def RotationFields.mixed (i k : Fin 2) : V :=
  (1/2:ℂ) • ((R.Q k (R.q (R.j i)) - R.d k (R.j i)) +
    (R.Q i (R.q' (R.l k)) - R.p i (R.l k)))

def RotationFields.metricTrace : V := (2:ℂ) • (R.mixed 0 1 - R.mixed 1 0)

def RotationFields.Tpm (i k : Fin 2) : V :=
  R.mixed i k - spinEpsilon i k • R.metricTrace

def RotationFields.L (i k : Fin 2) : V :=
  (3/4:ℂ) • (R.d i (R.j k) + R.d k (R.j i)) -
  (1/4:ℂ) • (R.p i (R.l k) + R.p k (R.l i))

theorem RotationFields.pp_block (i k : Fin 2) :
    R.Tpp i k = R.A i k + (1/2:ℂ) • R.p i (R.j k) - (3/2:ℂ) • R.p k (R.j i) := by
  have hi : i = 0 ∨ i = 1 := by omega
  have hk : k = 0 ∨ k = 1 := by omega
  unfold RotationFields.Tpp
  rcases hi with rfl | rfl <;> rcases hk with rfl | rfl
  · module
  · linear_combination (norm := module) (-1/2:ℂ) • R.trace_A
  · linear_combination (norm := module) (1/2:ℂ) • R.trace_A
  · module

theorem RotationFields.L_swap (i k : Fin 2) : R.L k i = R.L i k := by
  unfold RotationFields.L
  module

include hq

theorem RotationFields.mm_block (i k : Fin 2) :
    π (R.Tmm i k) = (1/2:ℂ) • (π (R.d i (R.l k)) + π (R.d k (R.l i))) := by
  simp only [RotationFields.Tmm, map_smul, map_add, map_sub, R.q_reduction π hq]
  module

theorem RotationFields.QQ_X (i k : Fin 2) :
    π (R.Q i (R.Q k R.X)) = -spinEpsilon i k • π R.v₀ := by
  have hi : i = 0 ∨ i = 1 := by omega
  have hk : k = 0 ∨ k = 1 := by omega
  rcases hi with rfl | rfl <;> rcases hk with rfl | rfl
  · simp [R.Q_square, spinEpsilon]
  · simp [R.anomaly_twice, hq, spinEpsilon]
  · rw [eq_neg_of_add_eq_zero_left (R.QQ 1 0 R.X)]
    simp [R.anomaly_twice, hq, spinEpsilon]
  · simp [R.Q_square, spinEpsilon]

theorem RotationFields.pretrace (i k : Fin 2) :
    π (R.mixed i k) = π (R.L i k) + (1/4:ℂ) • spinEpsilon i k • π R.v₀ := by
  have e : R.q' (R.l k) = R.q (R.j k) - R.Q k R.X := by
    rw [← R.anomaly k]
    abel
  simp only [RotationFields.mixed, RotationFields.L, e, map_smul, map_add, map_sub,
    R.q_reduction π hq, R.QQ_X π hq]
  have hi : i = 0 ∨ i = 1 := by omega
  have hk : k = 0 ∨ k = 1 := by omega
  rcases hi with rfl | rfl <;> rcases hk with rfl | rfl <;>
    simp [spinEpsilon, RotationFields.v₀] <;> module

theorem RotationFields.trace_reduction : π R.metricTrace = π R.v₀ := by
  rw [RotationFields.metricTrace, map_smul, map_sub, R.pretrace π hq, R.pretrace π hq,
    R.L_swap 0 1]
  simp [spinEpsilon]
  module

theorem RotationFields.pm_block (i k : Fin 2) :
    π (R.Tpm i k) = π (R.L i k) - (3/4:ℂ) • spinEpsilon i k • π R.v₀ := by
  rw [RotationFields.Tpm, map_sub, map_smul, R.trace_reduction π hq, R.pretrace π hq]
  module

theorem RotationFields.mp_block (i k : Fin 2) :
    π (R.Tpm k i) = π (R.L i k) + (3/4:ℂ) • spinEpsilon i k • π R.v₀ := by
  have e : spinEpsilon k i = -spinEpsilon i k := by
    have hi : i = 0 ∨ i = 1 := by omega
    have hk : k = 0 ∨ k = 1 := by omega
    rcases hi with rfl | rfl <;> rcases hk with rfl | rfl <;> simp [spinEpsilon]
  rw [R.pm_block π hq, R.L_swap i k, e]
  module

#print axioms XuGap.RotationFields.pp_block
#print axioms XuGap.RotationFields.L_swap
#print axioms XuGap.RotationFields.mm_block
#print axioms XuGap.RotationFields.QQ_X
#print axioms XuGap.RotationFields.pretrace
#print axioms XuGap.RotationFields.trace_reduction
#print axioms XuGap.RotationFields.pm_block
#print axioms XuGap.RotationFields.mp_block

end XuGap
