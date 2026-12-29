import TopWedge

/-!
# Lift the inverse of an ordered compression to the actual occupied subspace
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators ComplexConjugate
set_option maxHeartbeats 1350000
set_option synthInstance.maxHeartbeats 180000
set_option maxRecDepth 5000

open Finset Submodule Module
open XuGap.MagneticFock947
open XuGap.ActualFiniteSU2OverlapU01 (Site Slot Op Config)
variable {n m k r K : ℕ} {P : Submodule ℂ (Fields n)}
variable {u v w t : Fields n} {f g : Site n → ℝ}

variable [NeZero n] {U : Config n} {B D β : ℝ} {s : Selection}
variable {d : Band U B} {T : BandSlope d}
open Matrix
variable {Z : Reading d m} {c : ℝ}
variable {C : ℝ}

def readingInverse (Z : Reading d m) :=
  (onFields (d.H+d.C₀)).comp (Z.L.comp Z.D⁻¹.mulVecLin)

theorem lifted_inverse_mem (Z : Reading d m) (x : Fin m → ℂ) :
    readingInverse Z x ∈ occupied d.F := by
  rw [(band_graph d).2.1]
  exact LinearMap.mem_range_self (onFields (d.H+d.C₀)) (Z.L (Z.D⁻¹ *ᵥ x))

theorem lifted_inverse_read (a : Z.D.det ≠ 0) (x : Fin m → ℂ) :
    plusProjection n (readingInverse Z x) = Z.R x := by
  have h := Z.read (Z.D⁻¹ *ᵥ x)
  rw [mulVec_mulVec,mul_nonsing_inv _ (isUnit_iff_ne_zero.mpr a),one_mulVec] at h
  exact h.symm

theorem occupied_dirac (d : Band U B) (h : u ∈ occupied d.F) :
    u ∈ (missing d.F)ᗮ ∧ ‖bandDirac d.F u‖ = ‖plusProjection n u‖ := by
  constructor
  · exact (mem_orthogonal' _ _).mpr fun v hv => ((occupied d.F).mem_orthogonal v).mp hv.1 u h
  · rw [band_action,LinearIsometryEquiv.norm_map,← (band_graph d).1,
      orthogonalProjection_eq_self_iff.mpr h,sub_sub_cancel]

theorem inverse_graph_sum (o : Ordered Z) (a : Z.D.det ≠ 0)
    (b : ∀ u ∈ (missing d.F)ᗮ, ∀ x, ‖u x‖ ≤ C*‖bandDirac d.F u‖) :
    ∑ i, ‖Z.R (fun j => Z.D⁻¹ j i)‖^2 ≤ 12*(n:ℝ)^4 * C^2 := by
  refine le_trans ?_ (inverse_volume o (readingInverse Z) ?_)
  · apply Finset.sum_le_sum
    intro i _
    change _ ≤ ‖onFields (d.H+d.C₀) (Z.L (Z.D⁻¹ *ᵥ Pi.single i 1))‖^2
    rw [mulVec_single_one,Z.same]
    apply pow_le_pow_left₀ (norm_nonneg _)
    apply graph_gain _ _ d.hh d.hH d.hc
    rw [←Z.source]
    exact LinearMap.mem_range_self _ _
  intro x i
  obtain ⟨z,e⟩ := occupied_dirac d (lifted_inverse_mem Z x)
  refine (slot_site _ i).trans ((b _ z i.1).trans_eq ?_)
  rw [e,lifted_inverse_read a]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.lifted_inverse_mem
#print axioms XuGap.MagneticGrid.lifted_inverse_read
#print axioms XuGap.MagneticGrid.occupied_dirac
#print axioms XuGap.MagneticGrid.inverse_graph_sum
