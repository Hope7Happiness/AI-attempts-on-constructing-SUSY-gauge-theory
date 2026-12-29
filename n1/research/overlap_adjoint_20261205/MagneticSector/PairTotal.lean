import PairSector

/-!
# Exact normalization and support without a magnetic chart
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

def fourWeight (U : Config n) : ℝ :=
  (barePair (plusKet n) (fineKet U) 1 1 1).re/2

theorem four_positive (U : Config n) : 0 ≤ fourWeight U := by
  obtain ⟨_,a,e⟩ := plus_choice n
  obtain ⟨_,b,r⟩ := fine_choice U
  rw [fourWeight,e,r]
  exact div_nonneg (bare_positive a b (fun _ => zero_le_one) (fun _ => zero_le_one) 1).1
    (by norm_num)

theorem sector_frames (t : twistedGauge β U ≠ 0)
    (h : finrank ℂ (periodicSpace U) + 4 = 6*n^4)
    (j : Function.Injective (plusRead (physicalPlus n) (periodicSpace U))) :
    ∃ u ∈ (periodicSpace U)ᗮ ⊓ physicalPlus n, ∃ v ∈ (periodicSpace U)ᗮ ⊓ physicalPlus n,
    ‖u‖ = 1 ∧ ‖v‖ = 1 ∧ ⟪v,u⟫_ℂ = 0 ∧ ⟪v,gridJ physicalJ u⟫_ℂ = 0 := by
  let d := fineBand t (by positivity) (unrestricted_loops (seam U))
  have e : missing d.F = (periodicSpace U)ᗮ ⊓ physicalPlus n := by
    rw [missing,Band.F,show d.C₀ = 0 from rfl,empty_graph _ d.hH d.hh]; rfl
  apply two_lines _ (four_rank h j)
  rw [←e]
  exact fun _ => graph_partner d

theorem four_sector (t : twistedGauge β U ≠ 0)
    (h : finrank ℂ (periodicSpace U) + 4 = 6*n^4)
    (j : Function.Injective (plusRead (physicalPlus n) (periodicSpace U))) :
    0 < fourWeight U ∧ fourWeight U ≤ 1 ∧
    ∀ u ∈ (periodicSpace U)ᗮ ⊓ physicalPlus n, ∀ v ∈ (periodicSpace U)ᗮ ⊓ physicalPlus n,
    ‖u‖ = 1 → ‖v‖ = 1 → ⟪v,u⟫_ℂ = 0 → ⟪v,gridJ physicalJ u⟫_ℂ = 0 →
    ∀ (f g : Site n → ℝ) (c : ℝ),
    barePair (plusKet n) (fineKet U) f g c =
      (c:ℂ)^2*((fourWeight U:ℂ) * slotPair f g (asSite u) (asSite (gridJ physicalJ u))
        (asSite v) (asSite (gridJ physicalJ v))) := by
  obtain ⟨u,hu,v,hv,nu,nv,x,y⟩ := sector_frames t h j
  obtain ⟨z,a,b,e⟩ := sector_pair t h j
  have g : fourWeight U = z := by
    rw [fourWeight,e u hu v hv nu nv x y,slot_one nu nv x y]
    simp
  rw [g]
  exact ⟨a,b,e⟩

theorem four_support (t : twistedGauge β U ≠ 0) :
    0 < fourWeight U ↔ finrank ℂ (periodicSpace U) + 4 = 6*n^4 ∧
    Function.Injective (plusRead (physicalPlus n) (periodicSpace U)) := by
  refine ⟨fun p => ?_,fun h => (four_sector t h.1 h.2).1⟩
  obtain ⟨_,a,e⟩ := plus_choice n
  obtain ⟨_,b,r⟩ := fine_choice U
  rw [fourWeight,e,r] at p
  have z := pair_sector a b (f:=1) (g:=1) (c:=1) (fun h => by simp [h] at p)
  exact ⟨z.1,z.2.1⟩

theorem four_ceiling (t : twistedGauge β U ≠ 0) : fourWeight U ≤ 1 := by
  rcases lt_or_ge 0 (fourWeight U) with p|p
  · obtain ⟨a,b⟩ := (four_support t).mp p
    exact (four_sector t a b).2.1
  exact p.trans zero_le_one

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.four_positive
#print axioms XuGap.MagneticGrid.sector_frames
#print axioms XuGap.MagneticGrid.four_sector
#print axioms XuGap.MagneticGrid.four_support
#print axioms XuGap.MagneticGrid.four_ceiling
