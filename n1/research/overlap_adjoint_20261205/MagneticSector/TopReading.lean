import TopScale

/-!
# Small-loop patches for the original microscopic readings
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

theorem empty_on_patch (h : twistedGauge β U ≠ 0)
    (q : U ∈ patch 1 ((n:ℝ)⁻¹^2)) (t : flatLate (fineCost*vacuumD) vacuumPath n) :
    (2*(2*pointCost vacuumD))⁻¹^(6*n^4) ≤ emptyRead U := by
  let d := fineBand h vacuumD_pos.le (flat_loops.choose_spec.2 n U q)
  have hf : VacuumFloor d := flat_gap t vacuum_path q d
  obtain ⟨j,Z,⟨o⟩⟩ := reading_exists d (flat_inj hf) (fine_transport U)
  obtain ⟨_,a,ea⟩ := plus_choice n
  obtain ⟨_,b,eb⟩ := fine_choice U
  rw [emptyRead,ea,eb]
  have z := flat_control t vacuum_path q vacuumD_pos.le (flat_loops.choose_spec.2 n U q) d
  have l := (flat_ordered hf o).1
  have ne := (flat_volume_pos n).trans_le (flat_det hf Z)
  rw [←l]
  have h₀ : 0 < 2*pointCost vacuumD := mul_pos (by norm_num) (pointCost_pos vacuumD_pos.le)
  refine le_trans ?_ (vacuum_compression (d:=d) rfl a b hf o)
  exact point_det o (norm_pos_iff.mp ne) h₀ (fun u _ => z.site u) (by omega)

theorem double_on_patch (p : PatchChoice) (hn : 8 ≤ n) (h : twistedGauge β U ≠ 0)
    (q : U ∈ patch (reference p.s.ε n) ((n:ℝ)⁻¹^4))
    (t : ready p.s (fineCost*p.D) n (3^p.j)) (l : ℝ) :
    l^2*((2*complementCost p.D p.s)⁻¹^(6*n^4-4)*(1/32)) ≤ doubleRead (3^p.j) l U := by
  let d := fineBand h p.p.le (p.loops n U q)
  obtain ⟨j,Z,⟨o⟩⟩ := reading_exists d (native_pair p.s t d q).2.2.2.1 (fine_transport U)
  obtain ⟨_,a,ea⟩ := plus_choice n
  obtain ⟨_,b,eb⟩ := fine_choice U
  rw [doubleRead,ea,eb]
  have y := native_pair p.s t d q
  have r := y.2.1
  rw [reading_size d Z] at r
  have ne : Z.D.det ≠ 0 := by
    have x := (band_volume d p.s t q p.hc p.small Z).2.2.2
    exact norm_pos_iff.mp (lt_of_lt_of_le (pow_pos (div_pos p.hc (by positivity)) _) x)
  have b₀ := point_complement hn p.p.le (p.loops n U q) t d q
  have c₀ : 16 ≤ n^4 := Nat.pow_le_pow_left (show 2 ≤ n by omega) 4
  have g := point_det o ne (complementCost_pos p.p.le p.s) b₀ (by omega)
  rw [show 6*n^4-4 = j by omega]
  exact (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right g (by norm_num : (0:ℝ) ≤ 1/32))
    (sq_nonneg l)).trans (pair_compression (d:=d) rfl a b o y.2.1 y.2.2.2.1 y.2.2.2.2.2.2.1 l)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.empty_on_patch
#print axioms XuGap.MagneticGrid.double_on_patch
