import D4Bridge.CoreKernels

/-! The unprojected core matrix element as the test shrinks and the limiting corner as the energy grows have a common limit. The two indices are independent. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
variable [CompleteSpace H] {m : ℕ} {D : H →L[ℂ] H} {A : CoreField J.resolution.smooth}
    {x y : J.resolution.smooth} {u v : H}
variable {U : ℕ → CoreField J.resolution.smooth} {B : ℝ → H →L[ℂ] H} {b : ℝ}
def matched (f g : ℕ → ℂ) : Prop :=
  ∃ z, Tendsto f atTop (𝓝 z) ∧ Tendsto g atTop (𝓝 z)

theorem matched_plus {f g u v : ℕ → ℂ} (a : matched f g) (b : matched u v) :
    matched (fun i => f i + u i) (fun i => g i + v i) := by
  obtain ⟨x,hx,hx'⟩ := a
  obtain ⟨y,hy,hy'⟩ := b
  exact ⟨x+y,hx.add hy,hx'.add hy'⟩

theorem matched_minus {f g u v : ℕ → ℂ} (a : matched f g) (b : matched u v) :
    matched (fun i => f i - u i) (fun i => g i - v i) := by
  obtain ⟨x,hx,hx'⟩ := a
  obtain ⟨y,hy,hy'⟩ := b
  exact ⟨x-y,hx.sub hy,hx'.sub hy'⟩

theorem matched_core (h : ∀ j, SliceGrowth ((U j).corner physicalUnit) m b)
    (e : ∀ c, Tendsto (fun j => (U j).corner physicalUnit c) atTop (𝓝 (B c)))
    (x y : J.resolution.smooth) :
    matched (fun j => ⟪(x:H),((U j).act y : H)⟫_ℂ)
      (fun n => ⟪(x:H),B n (y:H)⟫_ℂ) := by
  obtain ⟨W,K,hW,hk,hr⟩ := core_kernels h e
  obtain ⟨u,hu⟩ := lift_smooth J (m+2+1) x
  obtain ⟨v,hv⟩ := lift_smooth J (m+2+1) y
  refine ⟨⟪u,K v⟫_ℂ,?_,?_⟩
  · have a := (continuous_id (X := H →L[ℂ] H)).clm_apply (continuous_const (y := v))
    refine ((tendsto_const_nhds (x := u)).inner (𝕜 := ℂ)
      ((a.tendsto K).comp hW)).congr' (Eventually.of_forall fun j => ?_)
    exact (core_matrix (hk j) hu hv).symm
  · refine (J.cut_inner K u v).congr' ?_
    filter_upwards [eventually_gt_atTop 0] with n hn
    have hp : 0 < (n:ℝ) := by exact_mod_cast hn
    rw [← J.lower_restore K (m+2+1) hp,hr _ hp,← hu,← hv,damp_inner]
    rfl

#print axioms XuGap.NativeSchwartz.matched
#print axioms XuGap.NativeSchwartz.matched_plus
#print axioms XuGap.NativeSchwartz.matched_minus
#print axioms XuGap.NativeSchwartz.matched_core
end XuGap.NativeSchwartz
