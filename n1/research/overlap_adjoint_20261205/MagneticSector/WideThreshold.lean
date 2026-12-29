import WideIntegral

/-!
# One microscopic threshold independent of the common wave and vacuum scalars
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
open MeasureTheory Filter Topology
open XuGap.ActualFiniteSU2OverlapU01 (SU2 Mat2 fundamental traceReal collar cutoffBump gaugeHaar
  linkMeasure plaquetteWeight)
open XuGap.ActualU1GaugeAdmissionU01 (fund_mul fund_inv fund_unitaryL fund_norm_one fundamental_chord_sq)
open XuGap.NativePTransitions947 (Mat)
open scoped Matrix.L2OpNorm
variable {n : ℕ} [NeZero n] {β C : ℝ} {A : Config n}
open XuGap.ActualFiniteSU2OverlapU01 (Link)
variable {M : ℕ} {ρ : ℝ} {U : Config n}
variable {S : MagneticScales} {b : Micro S} {p : PatchChoice}
local instance (S : MagneticScales) : NeZero S.n := ⟨S.hn.ne'⟩
local instance (a : Micro S) : NeZero a.side := ⟨(micro_side a).ne'⟩
local instance (n : ℕ) : IsProbabilityMeasure (linkMeasure n) := by unfold linkMeasure; infer_instance

def fineTime (p : PatchChoice) (M n : ℕ) :=
  (0+4*(M:ℝ)⁻¹*n)*(n:ℝ)⁻¹^2 ≤ 1/960 ∧
  (chartPrice p.s+4*(M:ℝ)⁻¹*n)*(n:ℝ)⁻¹^2 ≤ 1/960 ∧
  flatLate (meshCost 0 (M:ℝ)⁻¹ n) vacuumPath n ∧
  wideTime p.s (meshCost (chartPrice p.s) (M:ℝ)⁻¹ n) n (3^p.j)

theorem common_depth (p : PatchChoice) :
    ∃ M : ℕ, 0 < M ∧ ∃ L : ℕ, ∀ i l : ℕ, L ≤ l → fineTime p M (32*3^i*3^l) := by
  obtain ⟨M,m,a⟩ := narrow_exists p.s
  obtain ⟨J,z⟩ := marked_after p a
  obtain ⟨X,x⟩ := flat_after a
  obtain ⟨Y,y⟩ := small_lift (M:ℝ)⁻¹ (chartPrice p.s)
  obtain ⟨W,w⟩ := small_lift (M:ℝ)⁻¹ 0
  obtain ⟨k,g⟩ := pow_unbounded_of_one_lt (W+X+Y) (by decide : 1 < (3:ℕ))
  refine ⟨M,m,max k J,?_⟩
  intro i l h
  have u : 3^k ≤ (3:ℕ)^l := Nat.pow_le_pow_right (by decide) (by omega)
  have e : W+X+Y ≤ 32*3^i*3^l := g.le.trans (u.trans (Nat.le_mul_of_pos_left _ (by positivity)))
  exact ⟨w _ (by omega),y _ (by omega),x _ (by omega),z i l (by omega)⟩

theorem fixed_time (p : PatchChoice) (Y : Boxes S) :
    ∃ M : ℕ, 0 < M ∧ ∃ J : ℕ, ∀ l j : ℕ, J ≤ j → fineTime p M (Y.fixed l j).side := by
  obtain ⟨M,m,L,h⟩ := common_depth p
  refine ⟨M,m,L,?_⟩
  intro l j r
  change fineTime p M (S.n*(3^Y.k)^(Y.N j))
  rw [Y.side,←pow_mul,mul_assoc,←pow_add]
  apply h
  have a : j ≤ Y.N j := Y.deeper.id_le j
  exact (r.trans a).trans ((Nat.le_mul_of_pos_left _ Y.kpos).trans (Nat.le_add_left _ _))

def finiteRatio (b : Micro S) (p : PatchChoice) (M : ℕ) :=
  sectorFloor M b.side b.β (chartPrice p.s) (markedFloor p b.side b.mass) /
    (Real.exp b.β)^(6*b.side^4)

theorem raw_sector_margins (m : 0 < M) (a : fineTime p M b.side) :
    0 < b.vac.integral ∧ 0 < (b.pair (3^p.j)).integral ∧
    0 < finiteRatio b p M ∧ finiteRatio b p M ≤ b.quotient (3^p.j) := by
  have t := (sector_pos m (empty_floor_pos _)).trans_le (vacuum_integral m a.1 a.2.2.1)
  have u := marked_floor_pos p b.side (micro_mass b).2
  have v := marked_integral (b:=b) (p:=p) m a.2.1 a.2.2.2
  have z := sector_pos (β:=b.β) (C:=chartPrice p.s) (n:=b.side) m u
  exact ⟨t,z.trans_le v,div_pos z (by positivity),
    (div_le_div_of_nonneg_left z.le t (vacuum_upper b)).trans
      (div_le_div_of_nonneg_right v t.le)⟩

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.common_depth
#print axioms XuGap.MagneticGrid.fixed_time
#print axioms XuGap.MagneticGrid.raw_sector_margins
