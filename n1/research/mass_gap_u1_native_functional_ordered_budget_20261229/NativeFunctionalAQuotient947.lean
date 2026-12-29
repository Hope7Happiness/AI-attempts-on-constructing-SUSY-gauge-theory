import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Analysis.Complex.Basic
import Mathlib.LinearAlgebra.Quotient.Basic
import Mathlib.Analysis.Normed.Group.Continuity

namespace XuGap.NativeFunctionalAQuotient947
noncomputable section
open Filter
open scoped Topology

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℂ V]

/-- The actual centered raw P coefficient uses the A mean times the
same raw P spectator word, divided by the same compensated P vacuum. -/
def centeredRead (Z : ℝ) (raw Amean : V →ₗ[ℂ] ℂ) (W : ℂ) : V →ₗ[ℂ] ℂ :=
  ((Z : ℂ)⁻¹) • (raw - W • Amean)

/-- The denominator need not converge in the chosen cutoff limit.
The physical positive floor alone pays both pieces of the original
undivided FE row and centered error. -/
theorem raw_FE_vanish
    (Z : ℕ → ℝ) (R G : ℕ → ℂ) (c : ℝ) (hc : 0 < c)
    (hZ : ∀ᶠ n in atTop, c ≤ Z n)
    (hR : Tendsto R atTop (𝓝 0)) (hG : Tendsto G atTop (𝓝 0)) :
    Tendsto (fun n => (R n - G n) / (Z n : ℂ)) atTop (𝓝 0) := by
  have hRG : Tendsto (fun n => ‖R n - G n‖) atTop (𝓝 0) := by
    simpa using (hR.sub hG).norm
  refine squeeze_zero_norm' ?_ (by simpa using hRG.div_const c)
  filter_upwards [hZ] with n hn
  rw [norm_div, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (hc.le.trans hn)]
  exact div_le_div_of_nonneg_left (norm_nonneg _) hc hn

/-- A moving actual FE null coordinate may be used without choosing
a different point limit for each cutoff. The fixed separated-word
bound is on the entire centered read, not its individual raw summands. -/
theorem moving_read
    (L : ℕ → V →ₗ[ℂ] ℂ) (v : ℕ → V) (x : V) (K : ℝ)
    (hK : ∀ᶠ n in atTop, ∀y : V, ‖L n y‖ ≤ K * ‖y‖)
    (hv : Tendsto v atTop (𝓝 x))
    (hx : Tendsto (fun n => L n x) atTop (𝓝 (0 : ℂ))) :
    Tendsto (fun n => L n (v n)) atTop (𝓝 0) := by
  have hd : Tendsto (fun n => ‖v n - x‖) atTop (𝓝 0) := by
    simpa using (hv.sub (tendsto_const_nhds (x := x))).norm
  have he : Tendsto (fun n => L n (v n - x)) atTop (𝓝 0) :=
    squeeze_zero_norm' (by
      filter_upwards [hK] with n hn
      exact hn _) (by simpa using tendsto_const_nhds.mul hd)
  convert he.add hx using 1
  · ext n
    rw [map_sub]
    ring
  · simp

/-- Converse moving-coordinate transport: true limiting evaluation
of the fixed coordinate is zero if the moving null approximants read zero. -/
theorem moving_read_zero
    (L : ℕ → V →ₗ[ℂ] ℂ) (v : ℕ → V) (x : V) (K : ℝ) (a : ℂ)
    (hK : ∀ᶠ n in atTop, ∀y : V, ‖L n y‖ ≤ K * ‖y‖)
    (hv : Tendsto v atTop (𝓝 x))
    (hzero : Tendsto (fun n => L n (v n)) atTop (𝓝 0))
    (hx : Tendsto (fun n => L n x) atTop (𝓝 a)) : a = 0 := by
  have hd : Tendsto (fun n => ‖v n - x‖) atTop (𝓝 0) := by
    simpa using (hv.sub (tendsto_const_nhds (x := x))).norm
  have he : Tendsto (fun n => L n (v n - x)) atTop (𝓝 0) :=
    squeeze_zero_norm' (by
      filter_upwards [hK] with n hn
      exact hn _) (by simpa using tendsto_const_nhds.mul hd)
  have hfixed : Tendsto (fun n => L n x) atTop (𝓝 0) := by
    convert hzero.sub he using 1
    · ext n
      rw [map_sub]
      ring
    · simp
  exact tendsto_nhds_unique hx hfixed

/-- Original Functional(7) on the same ordered regulator sequence.
Moving A null coordinates first converge at fixed retained physical
period, then their period limits converge to the selected A null.
No uniform choice of an inner cutoff from the outer period is used.
The input raw coefficient, A scalar and P spectator share the
compensated denominator already supplied by the actual P vacuum. -/
theorem actual_ordered_centered_quotient
    (N : Submodule ℂ V)
    (Z : ℕ → ℕ → ℝ) (raw Amean : ℕ → ℕ → V →ₗ[ℂ] ℂ)
    (W : ℕ → ℕ → ℂ) (L : ℕ → V →ₗ[ℂ] ℂ) (F : V →ₗ[ℂ] ℂ)
    (c : ℝ) (hc : 0 < c) (K : ℝ)
    (hZ : ∀ p, ∀ᶠ n in atTop, c ≤ Z p n)
    (hBound : ∀ p, ∀ᶠ n in atTop, ∀y : V,
      ‖centeredRead (Z p n) (raw p n) (Amean p n) (W p n) y‖ ≤ K * ‖y‖)
    (hInner : ∀ p y, Tendsto (fun n =>
      centeredRead (Z p n) (raw p n) (Amean p n) (W p n) y) atTop (𝓝 (L p y)))
    (hOuter : ∀ y, Tendsto (fun p => L p y) atTop (𝓝 (F y)))
    (hFE : ∀ x ∈ N, ∃ (v : ℕ → ℕ → V) (vLim : ℕ → V)
      (R G : ℕ → ℕ → ℂ),
       (∀ p, Tendsto (v p) atTop (𝓝 (vLim p))) ∧
       Tendsto vLim atTop (𝓝 x) ∧
       (∀ p, Tendsto (R p) atTop (𝓝 0)) ∧
       (∀ p, Tendsto (G p) atTop (𝓝 0)) ∧
       (∀ p n, raw p n (v p n) - W p n * Amean p n (v p n) = R p n - G p n)) :
    ∃ Q : V ⧸ N →ₗ[ℂ] ℂ, ∀ y, Q (N.mkQ y) = F y := by
  have hker : N ≤ LinearMap.ker F := by
    intro x hx
    rw [LinearMap.mem_ker]
    obtain ⟨v,vLim,R,G,hv,hvLim,hR,hG,hEq⟩ := hFE x hx
    have hP : ∀ p, L p (vLim p) = 0 := by
      intro p
      have hz := raw_FE_vanish (Z p) (R p) (G p) c hc (hZ p) (hR p) (hG p)
      have hvzero : Tendsto (fun n =>
        centeredRead (Z p n) (raw p n) (Amean p n) (W p n) (v p n)) atTop (𝓝 0) := by
        convert hz using 1
        ext n
        simp only [centeredRead, LinearMap.smul_apply, LinearMap.sub_apply, smul_eq_mul]
        rw [hEq p n, div_eq_mul_inv, mul_comm]
      exact moving_read_zero _ (v p) (vLim p) K _ (hBound p) (hv p) hvzero (hInner p _)
    have hz : Tendsto (fun p => L p (vLim p)) atTop (𝓝 0) := by
      simp only [hP]
      exact tendsto_const_nhds
    have hLimBound : ∀ p y, ‖L p y‖ ≤ K * ‖y‖ := by
      intro p y
      exact le_of_tendsto (hInner p y).norm ((hBound p).mono fun n hn => hn y)
    exact moving_read_zero L vLim x K _ (Eventually.of_forall hLimBound) hvLim hz (hOuter x)
  exact ⟨N.liftQ F hker, fun y => rfl⟩

end
end XuGap.NativeFunctionalAQuotient947
#print axioms XuGap.NativeFunctionalAQuotient947.raw_FE_vanish
#print axioms XuGap.NativeFunctionalAQuotient947.moving_read_zero
#print axioms XuGap.NativeFunctionalAQuotient947.actual_ordered_centered_quotient

