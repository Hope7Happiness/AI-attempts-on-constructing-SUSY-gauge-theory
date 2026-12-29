import D4Bridge.MatchedReadings
import XuGap.PairUnit

/-! A separated pair on the original core. The same index shrinks the two tests, with no energy projection between the insertions. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped ComplexConjugate ENNReal Classical
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}
    {D D' : ℝ → H →L[ℂ] H} {r : ℝ} {p q : Bool} {x y : Spatial}
theorem matched_pair (a : FieldApprox Z physicalUnit r p D)
    (b : FieldApprox Z physicalUnit r q D') (hr : 0 < r) (hs : 12*r < ‖y-x‖)
    (u v : J.resolution.smooth) :
    matched (fun j => ⟪(u:H),((((a.A j).placed physicalUnit x).product
      ((b.A j).placed physicalUnit y)).act v : H)⟫_ℂ)
      (fun n => ⟪(u:H),J.atPair physicalUnit x y D D' n (v:H)⟫_ℂ) := by
  let w : ContDiffBump (0:ℝ) := ⟨r/2,r,by positivity,by linarith⟩
  have hm : 6*(r+w.rOut) < ‖y-x‖ := by change 6*(r+r) < _; linarith
  let m := max a.k b.k
  let K := max a.K b.K
  obtain ⟨k,L,h⟩ := pairCost_exists J m w ((a.growth 0).nonneg.trans (le_max_left _ b.K))
  let P (j : ℕ) : PolynomialPair J physicalUnit m K w :=
    Z.spaced physicalUnit (a.radius j) (b.radius j) hm
      ((a.growth j).enlarge (le_max_left _ _) (le_max_left _ _))
      ((b.growth j).enlarge (le_max_right _ _) (le_max_right _ _))
  exact matched_core (U := fun j => ((a.A j).placed physicalUnit x).product
    ((b.A j).placed physicalUnit y)) (fun j => h.growth physicalUnit (P j))
    (a.pair_limit b hm) u v

#print axioms XuGap.NativeSchwartz.matched_pair
end XuGap.NativeSchwartz
