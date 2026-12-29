import PairFrame

/-!
# One common phase for all real profile pairs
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

theorem end_phase (o : Ordered Z) (e : d.C₀ = 0) (T : BandSlope d)
    (a : Roster (physicalPlus n) k) (b : Roster (occupied d.H) r)
    (h : m + 4 = 6*n^4) (p : Z.D.det ≠ 0)
    (hu : u ∈ missing d.F) (hv : v ∈ missing d.F) (nu : ‖u‖ = 1) (nv : ‖v‖ = 1)
    (x : ⟪v,u⟫_ℂ = 0) (y : ⟪v,gridJ physicalJ u⟫_ℂ = 0) :
    ∃ z : ℂ, ‖z‖ = 1 ∧ ∀ (f g : Site n → ℝ) (c : ℝ),
    z * barePair a.ket b.ket f g c =
      (c:ℂ)^2*(Z.D.det * slotPair f g (asSite u) (asSite (gridJ physicalJ u))
        (asSite v) (asSite (gridJ physicalJ v))) := by
  obtain ⟨z,_,r⟩ := bare_columns o e b
  obtain ⟨w,_,s⟩ := bare_end o a (fourColumns u v)
    (by simp [fourColumns,pair_plus _ hu.2,pair_plus _ hv.2]; exact ⟨hu.2,hv.2⟩)
    (by simp [fourColumns,nu,nv,fieldJ_norm])
    (by simpa [fourColumns,add_comm] using h)
  have l := left_filled o e
  have u₁ := right_complete o p hu hv nu nv x y
  rw [r,norm_smul,roster_norm,mul_one] at l
  rw [s,norm_smul,roster_norm,mul_one] at u₁
  have t : saturated d (filled (graphColumns Z)) := by
    intro v hv
    rw [r,map_smul,roster_full b hv,smul_zero]
  refine ⟨conj w * z,by rw [norm_mul,Complex.norm_conj,l,u₁,one_mul],?_⟩
  intro f g c
  unfold fourColumns at s
  rw [←top_creation o T e hu hv,bare_marked Z t,r,s,pair_scalars]

omit [NeZero n] in
theorem fixed_phase {s x z : ℂ} (p : 0 ≤ x.re) (q : x.im = 0)
    (nz : s ≠ 0) (u : s = (‖s‖:ℂ)) (w : ‖z‖ = 1) (h : z*x = s*2) : z = 1 := by
  have h₁ := congrArg norm h
  rw [norm_mul,w,one_mul,norm_mul,Complex.norm_ofNat] at h₁
  have r : x = s*2 := by
    calc
      x = (x.re:ℂ) := Complex.ext rfl (by simp [q])
      _ = (‖x‖:ℂ) := by rw [re_of_positive p q]
      _ = (‖s‖:ℂ)*2 := by rw [h₁];push_cast;rfl
      _ = s*2 := by rw [←u]
  rw [r] at h
  exact mul_right_cancel₀ (mul_ne_zero nz (by norm_num)) (h.trans (one_mul _).symm)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.end_phase
#print axioms XuGap.MagneticGrid.fixed_phase
