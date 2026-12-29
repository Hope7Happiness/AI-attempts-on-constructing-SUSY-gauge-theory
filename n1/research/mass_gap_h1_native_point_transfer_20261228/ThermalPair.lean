import D4Bridge.ThermalKernel
import D4Bridge.CoreObservation

/-! Separated spacetime bumps yield bounded operators between fixed heat buffers, with norm convergence before measuring any spectator. -/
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
def heatsTo (J : JointSpectrum H) (X : H → H → ℕ → ℂ) (B : ℝ → H →L[ℂ] H) : Prop :=
  ∃ (S : ℕ → H →L[ℂ] H) (L : H →L[ℂ] H), Tendsto S atTop (𝓝 L) ∧
    (∀ j u v, ⟪u,S j v⟫_ℂ = X u v j) ∧
    ∀ u v, Tendsto (fun n : ℕ => ⟪J.buffer u,B n (J.buffer v)⟫_ℂ) atTop (𝓝 ⟪u,L v⟫_ℂ)

theorem heat_pair (a : FieldApprox Z physicalUnit r p D)
    (b : FieldApprox Z physicalUnit r q D') (hr : 0 < r) (hs : 12*r < ‖y-x‖) :
    heatsTo J (fun u v j => ⟪J.buffer u,((((a.A j).placed physicalUnit x).product
      ((b.A j).placed physicalUnit y)).act (J.buffered v) : H)⟫_ℂ)
      (J.atPair physicalUnit x y D D') := by
  let w : ContDiffBump (0:ℝ) := ⟨r/2,r,by positivity,by linarith⟩
  have hm : 6*(r+w.rOut) < ‖y-x‖ := by change 6*(r+r) < _; linarith
  let m := max a.k b.k
  let K := max a.K b.K
  obtain ⟨k,L,h⟩ := pairCost_exists J m w ((a.growth 0).nonneg.trans (le_max_left _ b.K))
  let P (j : ℕ) : PolynomialPair J physicalUnit m K w :=
    Z.spaced physicalUnit (a.radius j) (b.radius j) hm
      ((a.growth j).enlarge (le_max_left _ _) (le_max_left _ _))
      ((b.growth j).enlarge (le_max_right _ _) (le_max_right _ _))
  exact heat_kernel (U := fun j => ((a.A j).placed physicalUnit x).product
    ((b.A j).placed physicalUnit y)) (fun j => h.growth physicalUnit (P j))
    (a.pair_limit b hm)

variable {F : PointMultiplet Z.fields.susy V τ} {s a : V}

theorem heat_observation (C : MultipletChart Z F) (hs : SingleParity F p s)
    (ha : SingleParity F q a) (h : x ≠ y) :
    heatsTo J (fun u v => coreObservation C x y p q s a (J.buffered u) (J.buffered v))
      (J.atPair physicalUnit x y (C.scaledPoint physicalUnit s) (C.scaledPoint physicalUnit a)) := by
  have hx : 0 < ‖y-x‖ := norm_pos_iff.mpr (sub_ne_zero.mpr h.symm)
  have hr : 0 < ‖y-x‖/16 := by positivity
  have he : C.scaledPoint physicalUnit s = Z.pointSlice (C.label p s) physicalUnit :=
    funext fun _ => C.single hs _
  have hf : C.scaledPoint physicalUnit a = Z.pointSlice (C.label q a) physicalUnit :=
    funext fun _ => C.single ha _
  rw [he,hf]
  unfold coreObservation
  simp only [dif_pos hx]
  exact heat_pair (x := x) (y := y) (Z.pointApprox (C.label p s) physicalUnit hr)
    (Z.pointApprox (C.label q a) physicalUnit hr) hr (by linarith)

#print axioms XuGap.NativeSchwartz.heatsTo
#print axioms XuGap.NativeSchwartz.heat_pair
#print axioms XuGap.NativeSchwartz.heat_observation
end XuGap.NativeSchwartz
