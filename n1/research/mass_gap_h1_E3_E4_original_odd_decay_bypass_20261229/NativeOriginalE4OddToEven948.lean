import XuGap.RootVariation
import XuGap.MultipletCurrents
import XuGap.NativeOriginalE1Packet948
import XuGap.NativeOriginalE3Direct948

/-! The compression with little-o decay of order five defines a linear
subspace. This allows detection on the two projected spinor components. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped ComplexConjugate
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F)

def nativeE4CurlDecay (x : V) : Prop :=
  Tendsto (fun E : ℝ => ‖C.full x E‖ / E^((9:ℝ)/2)) (𝓝[>] 0) (𝓝 0)

def nativeE4FifthSpace : Submodule ℂ V where
  carrier := {x | Tendsto (fun E : ℝ => ‖C.full x E‖ / E^5) (𝓝[>] 0) (𝓝 0)}
  zero_mem' := by simp
  add_mem' := by
    intro x y hx hy
    change Tendsto (fun E : ℝ => ‖C.full x E‖ / E^5) _ _ at hx
    change Tendsto (fun E : ℝ => ‖C.full y E‖ / E^5) _ _ at hy
    have h := hx.add hy
    rw [zero_add] at h
    refine squeeze_zero' ?_ ?_ h
    · filter_upwards [low_energy] with E he
      exact div_nonneg (norm_nonneg _) (pow_nonneg he.1.le _)
    filter_upwards [low_energy] with E he
    simp only [Pi.add_apply,map_add]
    rw [← add_div]
    exact div_le_div_of_nonneg_right (norm_add_le _ _) (pow_nonneg he.1.le _)
  smul_mem' := by
    intro c x hx
    change Tendsto (fun E : ℝ => ‖C.full x E‖ / E^5) _ _ at hx
    have h := hx.const_mul ‖c‖
    rw [mul_zero] at h
    refine h.congr' (Eventually.of_forall fun E => ?_)
    change ‖c‖ * (‖C.full x E‖ / E^5) = ‖C.full (c • x) E‖ / E^5
    rw [map_smul,Pi.smul_apply,norm_smul c (C.full x E),mul_div_assoc]

theorem nativeE4FifthAction {x y : V} (hx : nativeE4CurlDecay C x)
    (Q : ℝ → H →L[ℂ] H) (hq : ∀ E : ℝ, 0 < E → ‖Q E‖ ≤ 2*√E)
    (ha : ∀ E : ℝ, 0 < E → C.full y E = bandAct (Q E) true (C.full x E)) :
    y ∈ nativeE4FifthSpace C := by
  unfold nativeE4CurlDecay at hx
  have h := hx.const_mul 4
  rw [mul_zero] at h
  refine squeeze_zero' ?_ ?_ h
  · filter_upwards [low_energy] with E he
    exact div_nonneg (norm_nonneg _) (pow_nonneg he.1.le _)
  filter_upwards [low_energy] with E he
  have hp := he.1
  change ‖C.full y E‖ / E^5 ≤ 4 * (‖C.full x E‖ / E^((9:ℝ)/2))
  rw [ha E hp]
  calc
    _ ≤ (2 * (2*√E) * ‖C.full x E‖) / E^5 := by
      apply div_le_div_of_nonneg_right _ (by positivity)
      refine (rotated_norm _ _ _).trans ?_
      gcongr
      exact hq E hp
    _ = _ := by
      have k : E^5 = √E * E^((9:ℝ)/2) := by
        rw [Real.sqrt_eq_rpow,← Real.rpow_add hp]
        rw [show (1:ℝ)/2 + 9/2 = ((5:ℕ):ℝ) by norm_num,Real.rpow_natCast]
      rw [k]
      field_simp
      ring


variable {M : V →ₛₗ[starRingEnd ℂ] V} (h : FieldDagger F M)
include h in
theorem nativeE4CartesianFifth
    (hr : ∀ z : WeylPair, nativeE4CurlDecay C (F.rightHook.currentCurl z))
    (hl : ∀ z : WeylPair, nativeE4CurlDecay C (F.leftHook.currentCurl z))
    (μ ν ρ : Fin 4) :
    cartesian (F.tensor (fzStress F 2) 2 Complex.I) μ ν ρ ∈ nativeE4FifthSpace C := by
  let L := (nativeE4FifthSpace C).mkQ
  apply (Submodule.Quotient.mk_eq_zero (nativeE4FifthSpace C)).mp
  apply cartesian_zero L (F.tensor (fzStress F 2) 2 Complex.I) _ μ ν ρ
  intro x y z
  apply (h.both (fz_dagger h 2) (κ:=2) (by norm_num) (fz_identity F (κ:=2) (by norm_num))).detects (Or.inl rfl) L _ _ x y z
  · intro i u
    apply (Submodule.Quotient.mk_eq_zero (nativeE4FifthSpace C)).mpr
    exact nativeE4FifthAction C (hr u) (Z.fields.susy.bandQ Z.energy i)
      (fun _ he => (Z.jointInterior.charge_actions _ Z.ground_energy i he).1.1)
      (fun _ he => C.oddQ he.le i (F.right_odd u))
  intro i u
  apply (Submodule.Quotient.mk_eq_zero (nativeE4FifthSpace C)).mpr
  exact nativeE4FifthAction C (hl u) (Z.fields.susy.bandBar Z.energy i)
    (fun _ he => (Z.jointInterior.charge_actions _ Z.ground_energy i he).2.1)
    (fun _ he => C.oddBar he.le i (F.left_odd u))

variable (i : TripleIndex → ι) (Q : NativeE1SourcePacket C i)
include Q in
theorem nativeE4OddToDirectPoint
    (hr : ∀ z : WeylPair, nativeE4CurlDecay C (F.rightHook.currentCurl z))
    (hl : ∀ z : WeylPair, nativeE4CurlDecay C (F.leftHook.currentCurl z)) :
    OriginalD6PointDecay Z i := by
  intro p
  have h := nativeE4CartesianFifth C Q.law hr hl p.1 p.2.1 p.2.2
  change Tendsto (fun E : ℝ => ‖C.full (stressReading F 2 Complex.I p) E‖ / E^5) (𝓝[>] 0) (𝓝 0) at h
  rw [C.read_origin (Q.test p)] at h
  exact h

#print axioms XuGap.NativeSchwartz.nativeE4FifthSpace
#print axioms XuGap.NativeSchwartz.nativeE4FifthAction
#print axioms XuGap.NativeSchwartz.nativeE4CartesianFifth
#print axioms XuGap.NativeSchwartz.nativeE4OddToDirectPoint
end XuGap.NativeSchwartz
