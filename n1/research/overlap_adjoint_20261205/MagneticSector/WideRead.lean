import WideBand

/-!
# Lower bounds with fixed bases on balls of radius inversely proportional to side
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
open scoped Matrix.L2OpNorm
open XuGap.NativePTransitions947 (Mat)
variable {A : Config n} {ρ : ℝ}

def markedFloor (p : PatchChoice) (n : ℕ) (l : ℝ) :=
  l^2*((2*complementCost p.D p.s)⁻¹^(6*n^4-4)*(1/32))

def emptyFloor (n : ℕ) := (2*(2*pointCost vacuumD))⁻¹^(6*n^4)

omit [NeZero n] in
theorem marked_floor_pos (p : PatchChoice) (n : ℕ) {l : ℝ} (a : 0 < l) :
    0 < markedFloor p n l := by
  have h := complementCost_pos p.p.le p.s
  unfold markedFloor
  positivity

omit [NeZero n] in
theorem empty_floor_pos (n : ℕ) : 0 < emptyFloor n := by
  have h := pointCost_pos vacuumD_pos.le
  unfold emptyFloor
  positivity

theorem flat_ball (r : 0 ≤ ρ) (h : twistedGauge β A ≠ 0)
    (q : A ∈ patch 1 (ρ/(n:ℝ))) (t : flatLate (meshCost 0 ρ n) vacuumPath n) :
    emptyFloor n ≤ emptyRead A := by
  let d := centeredFine h le_rfl r (flat_chart n) q
  have hn : 0 < (n:ℝ) := by exact_mod_cast NeZero.pos n
  have y := own_center (1:Config n) (by positivity : 0 < (n:ℝ)⁻¹^2)
  have z := flat_control t vacuum_path y vacuumD_pos.le (flat_loops.choose_spec.2 n _ y) d
  obtain ⟨j,Z,⟨o⟩⟩ := reading_exists d (flat_inj z.floor) (fine_transport A)
  obtain ⟨_,a,ea⟩ := plus_choice n
  obtain ⟨_,b,eb⟩ := fine_choice A
  have l := (flat_ordered z.floor o).1
  rw [emptyRead,ea,eb,emptyFloor,←l]
  refine le_trans ?_ (vacuum_compression (d:=d) rfl a b z.floor o)
  exact point_det o (injective_det Z (flat_inj z.floor))
    (mul_pos (by norm_num) (pointCost_pos vacuumD_pos.le)) (fun u _ => z.site u) (by omega)

theorem marked_ball (p : PatchChoice) (r : 0 ≤ ρ) (h : twistedGauge β A ≠ 0)
    (q : A ∈ patch (reference p.s.ε n) (ρ/(n:ℝ)))
    (t : wideTime p.s (meshCost (chartPrice p.s) ρ n) n (3^p.j)) (l : ℝ) :
    markedFloor p n l ≤ doubleRead (3^p.j) l A := by
  let d := centeredFine h (chart_positive p.s).le r (reference_chart p.s n) q
  have hn : 0 < (n:ℝ) := by exact_mod_cast NeZero.pos n
  have y := own_center (reference p.s.ε n) (by positivity : 0 < (n:ℝ)⁻¹^4)
  obtain ⟨size,j,meas,pt⟩ := wide_measure t p.p.le (p.loops n _ y) d y
  obtain ⟨k,Z,⟨o⟩⟩ := reading_exists d j (fine_transport A)
  obtain ⟨_,a,ea⟩ := plus_choice n
  obtain ⟨_,b,eb⟩ := fine_choice A
  rw [doubleRead,ea,eb,markedFloor]
  refine le_trans ?_ (pair_compression (d:=d) rfl a b o size j meas l)
  rw [reading_size d Z] at size
  have hn₀ := size_eight t.1
  have c₀ : 16 ≤ n^4 := Nat.pow_le_pow_left (show 2 ≤ n by omega) 4
  have g := point_det o (injective_det Z j) (complementCost_pos p.p.le p.s) pt (by omega)
  rw [show 6*n^4-4 = k by omega]
  exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right g (by norm_num)) (sq_nonneg l)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.marked_floor_pos
#print axioms XuGap.MagneticGrid.empty_floor_pos
#print axioms XuGap.MagneticGrid.flat_ball
#print axioms XuGap.MagneticGrid.marked_ball
