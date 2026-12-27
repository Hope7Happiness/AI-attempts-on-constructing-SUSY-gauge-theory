import XuGap.TransferKernel

/-!
# Xu (1.3) and the invariant gap from the shell estimate

At fixed energy the coordinate derivatives and the divergence are given
only at the origin. Translation covariance supplies all the estimates
needed to interpolate. The bound on the annular smears is still an input.
-/

noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace
namespace XuGap
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

/-- Left and right factors of the finite energy translations. On a common
ambient space they may act as the identity on the complement. -/
structure Translations (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℂ H] where
  L : Spacetime → H →L[ℂ] H
  R : Spacetime → H →L[ℂ] H
  l0 : L 0 = 1
  r0 : R 0 = 1
  mulL : ∀ x y, L (x+y) = L x * L y
  mulR : ∀ x y, R (x+y) = R y * R x
  diffL : Differentiable ℝ L
  diffR : Differentiable ℝ R
  normL : ∀ x, ‖L x‖ ≤ 1
  normR : ∀ x, ‖R x‖ ≤ 1

def Translations.orbit (T : Translations H) (D : H →L[ℂ] H) (x : Spacetime) :=
  T.L x * D * T.R x

theorem Translations.origin (T : Translations H) (D : H →L[ℂ] H) : T.orbit D 0 = D := by
  simp only [Translations.orbit, T.l0, T.r0, one_mul, mul_one]

theorem Translations.bound (T : Translations H) (D : H →L[ℂ] H) (x : Spacetime) :
    ‖T.orbit D x‖ ≤ ‖D‖ := block_norm _ _ _ (T.normL x) (T.normR x)

theorem Translations.differentiable (T : Translations H) (D : H →L[ℂ] H) :
    Differentiable ℝ (T.orbit D) := (T.diffL.mul_const D).mul T.diffR

theorem Translations.direction (T : Translations H) {D B : H →L[ℂ] H}
    {v : Spacetime} (h : HasLineDerivAt ℝ (T.orbit D) B 0 v) (x : Spacetime) :
    HasLineDerivAt ℝ (T.orbit D) (T.orbit B x) x v := by
  unfold HasLineDerivAt at *
  have hz := (h.const_mul (T.L x)).mul_const (T.R x)
  simpa only [zero_add, Translations.orbit, T.mulL, T.mulR, mul_assoc] using hz

def Translations.term (T : Translations H) (D B : H →L[ℂ] H) (v : Spacetime)
    (h : HasLineDerivAt ℝ (T.orbit D) B 0 v) : DirectionalTerm unitCut (H →L[ℂ] H) where
  v := v
  df := SchwartzMap.pderivCLM ℂ v kernel
  idf := SchwartzMap.integrable _
  diff := fun x => by
    rw [SchwartzMap.pderivCLM_apply]
    exact kernel.differentiableAt.hasFDerivAt.hasLineDerivAt v
  U := T.orbit D
  A := T.orbit B
  cU := (T.differentiable D).continuous
  cA := (T.differentiable B).continuous
  M := ‖D‖
  bU := T.bound D
  bA := ⟨‖B‖,T.bound B⟩
  derive := T.direction h

variable {κ : Type*} [Fintype κ] [Nonempty κ]

/-- The finite derivative presentation includes the projections and real
coefficients in (7.1). No norm estimate for the primitives is required. -/
structure TensorBand (T : Translations H) (D : H →L[ℂ] H) (grad : κ → H →L[ℂ] H)
    (E K : ℝ) where
  derivatives : ∀ i : Fin 4, ∃ j, HasLineDerivAt ℝ (T.orbit D) (grad j) 0
    (fun k => if i = k then 1 else 0)
  count : ℕ
  U : Fin count → H →L[ℂ] H
  B : Fin count → H →L[ℂ] H
  v : Fin count → Spacetime
  directions : ∀ i, HasLineDerivAt ℝ (T.orbit (U i)) (B i) 0 (v i)
  divergence : D = ∑ i, B i
  shell : ∀ m : ℕ, ‖unitCut.cut (T.orbit D) (shellRadius E m) -
      unitCut.cut (T.orbit D) (shellRadius E (m+1))‖^2 ≤ K^2 * E^7 * (E / 2^(2*m))^3

def TensorBand.control {T : Translations H} {D : H →L[ℂ] H}
    {grad : κ → ℝ → H →L[ℂ] H} {E K : ℝ}
    (w : TensorBand T D (fun j => grad j E) E K) :
    ShellControl unitCut D (magnitude grad E) E K where
  A := T.orbit D
  atZero := T.origin D
  regular := by
    refine ⟨⟨‖D‖,T.bound D⟩,T.differentiable D,?_⟩
    intro x i
    obtain ⟨j,hj⟩ := w.derivatives i
    have hu := ((T.differentiable D x).hasFDerivAt.hasLineDerivAt _).unique (T.direction hj x)
    rw [hu]
    exact (T.bound _ x).trans (le_magnitude grad E j)
  count := w.count
  terms := fun i => T.term (w.U i) (w.B i) (w.v i) (w.directions i)
  primitive := by
    intro x
    change T.L x * D * T.R x = ∑ i, T.L x * w.B i * T.R x
    exact (congrArg (fun z => T.L x * z * T.R x) w.divergence).trans
      (by rw [Finset.mul_sum, Finset.sum_mul])
  shell := w.shell

variable [CompleteSpace H] {ι : Type*} [Fintype ι] [Nonempty ι]
variable {X : Type*} [MeasurableSpace X] {α : Type*}

theorem gap_of_tensor_shells (ν : Measure X) (U : X → H →L[ℂ] H)
    (Ω : H) (u : α → H) (P HP : ℝ → H →L[ℂ] H)
    (D : ι → ℝ → H →L[ℂ] H) (grad : κ → ℝ → H →L[ℂ] H) (e₀ : ℝ)
    (contract : ∀ x, 0 < x → ‖P x‖ ≤ 1)
    (restrict : ∀ i x y, 0 < x → x ≤ y → D i x = (P x).comp ((D i y).comp (P x)))
    (small : ∀ δ : ℝ, 0 < δ → ∃ e, 0 < e ∧ e ≤ e₀ ∧ magnitude D e ≤ δ * e^5)
    (shells : ∃ K : ℝ, 0 ≤ K ∧ ∀ E, 0 < E → E ≤ e₀ → ∃ T : Translations H,
      ∀ i, Nonempty (TensorBand T (D i E) (fun j => grad j E) E K))
    (smeared : SmearedFamily D grad e₀)
    (cyclic : Dense (↑(Submodule.span ℂ (range u)) : Set H))
    (ward : ∀ d x : ℝ, 0 < d → d < x → x ≤ e₀ →
      ResolvedWard ν U Ω u (P d) (P x) (HP d) (fun i => D i x))
    (fixes : ∀ d : ℝ, 0 < d → P d Ω = Ω)
    (unique : ∀ d : ℝ, 0 < d → ∀ v, HP d v = 0 →
      P d v ∈ Submodule.span ℂ ({Ω} : Set H))
    {V : Type*} [NormedAddCommGroup V] [MeasurableSpace V]
    (μ : H → Measure (ℝ × V))
    (spectral : ∀ d : ℝ, 0 < d → ∀ v,
      (∫⁻ p in {p : ℝ × V | p.1 ≤ d}, ENNReal.ofReal p.1 ∂μ v) =
        ENNReal.ofReal (⟪v, HP d v⟫_ℂ).re)
    (future : ∀ p ∈ jointSupport μ, ‖p.2‖ ≤ p.1)
    (boost : ∀ p ∈ jointSupport μ, ∀ u : ℝ, 0 < u → ∃ q ∈ jointSupport μ,
      q.1 = (u * (p.1 - ‖p.2‖) + (p.1 + ‖p.2‖)/u)/2) :
    ∃ d : ℝ, 0 < d ∧ HP d = 0 ∧
      LinearMap.range (P d).toLinearMap = Submodule.span ℂ ({Ω} : Set H) ∧
      ∀ p ∈ jointSupport μ, p = 0 ∨ d^2 ≤ p.1^2 - ‖p.2‖^2 := by
  have sf : ShellFamily D grad e₀ := by
    obtain ⟨K,hk,hs⟩ := shells
    refine ⟨unitCut,K,hk,?_⟩
    intro E he he₀ i
    obtain ⟨T,ht⟩ := hs E he he₀
    obtain ⟨w⟩ := ht i
    exact ⟨TensorBand.control (grad := grad) w⟩
  obtain ⟨d,hd,hz,hr⟩ := gap_of_resolutions ν U Ω u P HP D grad e₀ contract restrict
    small (split_of_shell sf) smeared cyclic ward fixes unique
  exact ⟨d,hd,hz,hr,sector_invariant_mass μ HP spectral future boost hd hz⟩

#print axioms XuGap.Translations.origin
#print axioms XuGap.Translations.bound
#print axioms XuGap.Translations.differentiable
#print axioms XuGap.Translations.direction
#print axioms XuGap.gap_of_tensor_shells

end XuGap
