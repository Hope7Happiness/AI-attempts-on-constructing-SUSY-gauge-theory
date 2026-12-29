import XuGap.NativeOriginalB7MeasuredStressPhase948

noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped BigOperators ComplexConjugate SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 3000000
set_option synthInstance.maxHeartbeats 250000
variable {V τ H Λ ι I : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
    (A₀ : SiteData I V) (P₀ : Separated I V) (s : ℕ → ℝ)
    (tb : TensorBasis V) {κ : ℝ}

/-- From the actual original Cartesian moment Ward, not an assumed
spin Ward: exact phase of the literal old measured physical FZ flux.
The moment uses the original annularMeasurement and fzStress of F. -/
theorem nativeMeasuredStressWard
    (hk : κ≠0)
    (ward : ∀ O i, ∀ᶠ n in atTop,
      nativeMeasuredMomentG (annularMeasurement A₀ s O) (fzStress F κ) n i =
        P₀.eval i (Complex.I • tb.axis diagonalRate O)) :
    ∀ O i, ∀ᶠ n in atTop,
      F.fields.flux annularCartan (annularMeasurement A₀ s O) n i =
        P₀.eval i ((-2*Complex.I*κ:ℂ) • tb.axis diagonalRate O) := by
  intro O i
  filter_upwards [ward O i] with n hn
  have h := physical_flux F annularCartan (annularMeasurement A₀ s O) hk
  rw [nativeMeasuredStress_spinFlux _ _ (fz_symmetric F κ)] at h
  rw [←h]
  simp only [Pi.smul_apply,smul_eq_mul,hn,map_smul,smul_eq_mul]
  ring_nf
  simp [Complex.I_sq]

theorem nativeMeasuredStressWard_nonzero (hk : κ≠0) :
    (-2*Complex.I*κ:ℂ)≠0 :=
  mul_ne_zero (mul_ne_zero (by norm_num) Complex.I_ne_zero) (by exact_mod_cast hk)

#print axioms XuGap.NativeSchwartz.nativeMeasuredStressWard
#print axioms XuGap.NativeSchwartz.nativeMeasuredStressWard_nonzero
end XuGap.NativeSchwartz
