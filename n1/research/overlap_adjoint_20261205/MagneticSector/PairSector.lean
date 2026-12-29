import PairExact

/-!
# Full four-mode sector of the original magnetic coefficient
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

theorem unrestricted_loops (U : Config n) :
    loops U ((2*(n:ℝ)^2)*(n:ℝ)⁻¹^2) := by
  have e : (2*(n:ℝ)^2)*(n:ℝ)⁻¹^2 = 2 := by field_simp
  rw [e]
  intro x s t
  refine (norm_sub_le _ _).trans ?_
  rw [norm_one]
  have h : ‖around U x s t‖ ≤ 1 :=
    XuGap.ActualNativeFinitePath.gridPath_norm n _ (native_norm U) x _
  linarith only [h]

omit [NeZero n] in
theorem four_rank (h : finrank ℂ P + 4 = 6*n^4)
    (j : Function.Injective (plusRead (physicalPlus n) P)) :
    finrank ℂ ↥(Pᗮ ⊓ physicalPlus n) = 4 := by
  have x := finrank_add_inf_finrank_orthogonal (read_into (physicalPlus n) P)
  rw [read_complement,physicalPlus_rank] at x
  have b := (plusRead (physicalPlus n) P).finrank_range_add_finrank_ker
  rw [LinearMap.ker_eq_bot.mpr j,finrank_bot,add_zero] at b
  rw [b] at x
  exact Nat.add_left_cancel (x.trans h.symm)

theorem sector_pair (t : twistedGauge β U ≠ 0)
    (h : finrank ℂ (periodicSpace U) + 4 = 6*n^4)
    (j : Function.Injective (plusRead (physicalPlus n) (periodicSpace U))) :
    ∃ z : ℝ, 0 < z ∧ z ≤ 1 ∧
    ∀ u ∈ (periodicSpace U)ᗮ ⊓ physicalPlus n, ∀ v ∈ (periodicSpace U)ᗮ ⊓ physicalPlus n,
    ‖u‖ = 1 → ‖v‖ = 1 → ⟪v,u⟫_ℂ = 0 → ⟪v,gridJ physicalJ u⟫_ℂ = 0 →
    ∀ (f g : Site n → ℝ) (c : ℝ),
    barePair (plusKet n) (fineKet U) f g c =
      (c:ℂ)^2*((z:ℂ) * slotPair f g (asSite u) (asSite (gridJ physicalJ u))
        (asSite v) (asSite (gridJ physicalJ v))) := by
  let d := fineBand t (by positivity) (unrestricted_loops (seam U))
  have e : d.F = d.H := by
    rw [Band.F,show d.C₀ = 0 from rfl,empty_graph _ d.hH d.hh]
  have r : Function.Injective (plusRead (physicalPlus n) (occupied d.F)) := by rw [e]; exact j
  have l : finrank ℂ (occupied d.F) + 4 = 6*n^4 := by rw [e]; exact h
  obtain ⟨i,Z,⟨o⟩⟩ := reading_exists d r (fine_transport U)
  have p := injective_det Z r
  have y : missing d.F = (periodicSpace U)ᗮ ⊓ physicalPlus n := by rw [missing,e];rfl
  refine ⟨‖Z.D.det‖,norm_pos_iff.mpr p,bare_det_le o rfl,?_⟩
  rw [←y,←reading_sign Z o]
  intro u hu v hv nu nv x b f g c
  obtain ⟨T⟩ := slope_exists r
  obtain ⟨_,a,ea⟩ := plus_choice n
  obtain ⟨_,w,ew⟩ := fine_choice U
  rw [reading_size d Z] at l
  rw [ea,ew]
  exact exact_pair o rfl T a w l p hu hv nu nv x b f g c

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.unrestricted_loops
#print axioms XuGap.MagneticGrid.four_rank
#print axioms XuGap.MagneticGrid.sector_pair
