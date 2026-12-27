import XuGap.DisplacementError

/-!
# The error on the original shell in the two-site relation
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

variable {P : ℝ → H →L[ℂ] H} {Ω : H}
    {S : ℝ} {A B : ℝ → ℝ → H →L[ℂ] H}

variable [CompleteSpace H] {χ : CompactTransfer} {v : Momentum}
    {R : ℝ} {w : ℂ} {Q : ℝ → H →L[ℂ] H}
    {M : ℝ → ℝ → ℝ → H →L[ℂ] H}
    {W Y Z : ℝ → ℝ → H →L[ℂ] H}
    {O V : Type} [Ring O] [Algebra ℂ O] [NormedAddCommGroup V] [NormedSpace ℝ V]

variable (d : ScaledPairFrame O V P Ω S χ v w Q M W)
  {T : Type} [AddCommGroup T] [Module ℂ T]
  {E s : ℝ} {a : Momentum → H →L[ℂ] H}

omit [CompleteSpace H] in
theorem shell_offset (χ : CompactTransfer) (τ : ℝ) (u : Momentum)
    (f : Momentum → H →L[ℂ] H) (hτ : 0 < τ) :
    offsetRead (fun z => f (τ⁻¹ • z)) (τ • u) χ =
      shellRead χ.test τ (fun x => f (x+u)) := by
  have h := hτ.ne'
  unfold offsetRead shellRead
  apply integral_congr_ae
  filter_upwards with x
  rw [smul_add,inv_smul_smul₀ h,smul_comm,shellShift_apply,smul_smul]

omit [CompleteSpace H] in
theorem shell_root (χ : CompactTransfer) (w : ℂ) (u : Momentum)
    (a' : RegularBand a) (h : 0 < s) :
    w • (shellRead χ.test s (fun x => a (x + (1/2:ℝ) • u)) +
         shellRead χ.test s (fun x => a (x + -((1/2:ℝ) • u)))) =
      shellRead (χ.root w (s • u)).test s a := by
  obtain ⟨C,hC⟩ := a'.bdd
  have hc : Continuous (fun z => a (s⁻¹ • z)) :=
    a'.cont.comp (continuous_const.smul continuous_id)
  have hb : ∀ z, ‖a (s⁻¹ • z)‖ ≤ C := fun z => hC _
  have e := offsetRead_root χ w (s • u) hc hb
  rw [smul_comm (1/2:ℝ) s,← smul_neg, shell_offset χ s ((1/2:ℝ) • u) _ h,
    shell_offset χ s (-((1/2:ℝ) • u)) _ h] at e
  rw [e]
  simpa only [smul_zero,add_zero] using shell_offset (χ.root w (s • u)) s 0 a h

theorem ScaledPairFrame.key
    (he : 0 < E) (hu : E ≤ 1) (hs : 0 < s) (ht : s ≤ S)
    (u : Momentum) (ha : RegularBand a)
    (g : RayGradient O (H →L[ℂ] H) T) (N : T → ℝ → H →L[ℂ] H)
    (hN : ∀ z, RayLimit (log E⁻¹) (fun j t => g.word j t z) (N z))
    (z : T) (hz : g.Realizes (d.motion E he hu s hs ht) z)
    (K : T →ₗ[ℂ] (H →L[ℂ] H))
    (hU : (d.motion E he hu s hs ht).U =
      d.p E (K z) + bandAct (Q E) false (Z E s) + Y E s)
    (hx : (d.motion E he hu s hs ht).plus =
      shellRead χ.test (s*E) (fun x => a (x + (1/2:ℝ) • u)))
    (hy : (d.motion E he hu s hs ht).minus =
      shellRead χ.test (s*E) (fun x => a (x + -((1/2:ℝ) • u)))) :
    shellRead (χ.root w ((s*E) • u)).test (s*E) a =
      d.p E ((K + g.integrated N (log_radius he hu) hN) z) +
      displacementError Q Z M Y W E s := by
  have h := (d.motion E he hu s hs ht).identity (log_radius he hu)
  rw [hx,hy,shell_root χ w u ha (mul_pos hs he),hU,d.move,d.far] at h
  rw [h,LinearMap.add_apply,g.matches (log_radius he hu) N hN _ _ hz,
    displacementError,radialSum,map_add,map_add]
  abel

#print axioms XuGap.shell_offset
#print axioms XuGap.shell_root
#print axioms XuGap.ScaledPairFrame.key

end XuGap
