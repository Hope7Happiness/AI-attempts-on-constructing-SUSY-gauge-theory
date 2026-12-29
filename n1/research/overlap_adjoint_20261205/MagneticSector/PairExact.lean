import PairPhase

/-!
# Signed factorization and normalization of all occupied compression readings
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

theorem exact_pair (o : Ordered Z) (e : d.C₀ = 0) (T : BandSlope d)
    (a : Roster (physicalPlus n) k) (b : Roster (occupied d.H) r)
    (h : m + 4 = 6*n^4) (p : Z.D.det ≠ 0)
    (hu : u ∈ missing d.F) (hv : v ∈ missing d.F) (nu : ‖u‖ = 1) (nv : ‖v‖ = 1)
    (x : ⟪v,u⟫_ℂ = 0) (y : ⟪v,gridJ physicalJ u⟫_ℂ = 0)
    (f g : Site n → ℝ) (c : ℝ) :
    barePair a.ket b.ket f g c =
      (c:ℂ)^2*(Z.D.det * slotPair f g (asSite u) (asSite (gridJ physicalJ u))
        (asSite v) (asSite (gridJ physicalJ v))) := by
  obtain ⟨z,w,t⟩ := end_phase o e T a b h p hu hv nu nv x y
  have q := t 1 1 1
  rw [Complex.ofReal_one,one_pow,one_mul,slot_one nu nv x y] at q
  have b₁ := bare_positive a b (f:=1) (g:=1) (fun _ => zero_le_one) (fun _ => zero_le_one) 1
  have r := fixed_phase b₁.1 b₁.2 p (reading_sign Z o) w q
  simpa only [r,one_mul] using t f g c

theorem bare_det_le (o : Ordered Z) (e : d.C₀ = 0) : ‖Z.D.det‖ ≤ 1 := by
  have h := filled_contraction (List.ofFn fun i => Z.R (fun j => Z.D j i))
  rw [slater_det,norm_smul,right_filled o,mul_one] at h
  apply h
  intro v hv
  obtain ⟨i,rfl⟩ := List.mem_ofFn.mp hv
  have a : Z.L (Pi.single i 1) ∈ occupied d.H := by
    rw [←Z.source]
    exact LinearMap.mem_range_self _ _
  have b : onFields d.H (Z.L (Pi.single i 1)) = Z.L (Pi.single i 1) := by
    obtain ⟨u,r⟩ := a
    rw [←r,onFields_mul,d.hh]
  have q := Z.read (Pi.single i 1)
  rw [mulVec_single_one,e,add_zero,b] at q
  change Z.R (fun j => Z.D j i) = _ at q
  rw [q]
  refine (projection_contraction (physicalPlus n) (Z.L (Pi.single i 1))).trans ?_
  rw [←Z.same,right_norm o]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.exact_pair
#print axioms XuGap.MagneticGrid.bare_det_le
