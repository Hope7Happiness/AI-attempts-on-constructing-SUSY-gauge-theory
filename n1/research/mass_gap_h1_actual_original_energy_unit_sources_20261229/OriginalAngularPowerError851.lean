import XuGap.CollisionList
import XuGap.AngularTests

/-! Original fixed spectator's Euclidean scalar power error has every
required finite angular moment. The radius bit is exactly the original
0/1 factor; no derivative of the remainder is taken. This is a direct
official recipient and does not require the optional row-repair stack. -/
noncomputable section
open Filter Topology MeasureTheory
open scoped ComplexConjugate InnerProductSpace Classical
namespace XuGap
variable {V I : Type} [AddCommGroup V] [Module ℂ V]
  {G : SphereFlows PlanePair} {ρ : SphereLaw}
  {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  (A : AngleModes ρ G E) (P₀ : Separated I V) (A₀ : SiteData I V) (O : WilsonTable E V)
  (b : Bool) (v w : V)
attribute [local instance] sphere_compact

theorem originalAngular_powerError
    [IsProbabilityMeasure ρ.μ]
    (raw : ∀ k : I, ∃ C δ : ℝ, 0 ≤ C ∧ 0 < δ ∧ ∀ᶠ t in atTop,
      ∀ᵐ ω : UnitSphere₃ ∂ρ.μ,
        ‖A₀.obs k (relativeSite t ω.val) v w -
          P₀.eval k (O.value v w (1,A.eval ω) t)‖ ≤ C * Real.exp (-δ*t)) :
    SiteData.powerError P₀ A₀ A O b v w := by
  intro k
  obtain ⟨C,δ,hC,hδ,h⟩ := raw k
  refine ⟨C,δ,hδ,?_⟩
  filter_upwards [h,eventually_ge_atTop (0:ℝ)] with t he ht
  let R := fun ω : UnitSphere₃ =>
    ‖A₀.obs k (relativeSite t ω.val) v w - P₀.eval k (O.value v w (1,A.eval ω) t)‖
  have nr (ω : UnitSphere₃) : 0 ≤ R ω := norm_nonneg _
  have hb : ∀ᵐ ω ∂ρ.μ, ‖R ω‖ ≤ C * Real.exp (-δ*t) := by
    filter_upwards [he] with ω hω
    rw [Real.norm_of_nonneg (nr ω)]
    exact hω
  have hi : 0 ≤ ∫ ω,R ω ∂ρ.μ := integral_nonneg nr
  have hb' := norm_integral_le_of_norm_le_const hb
  rw [Real.norm_of_nonneg hi] at hb'
  have hr : ‖SiteData.rate b t‖ ≤ 1 := by
    cases b
    · simp [SiteData.rate]
    · change ‖(Real.exp (-t) : ℂ)‖ ≤ 1
      rw [Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (Real.exp_pos _).le]
      exact Real.exp_le_one_iff.mpr (neg_nonpos.mpr ht)
  change ‖SiteData.rate b t‖ * (∫ ω,R ω ∂ρ.μ) ≤ _
  exact (mul_le_mul_of_nonneg_right hr hi).trans (by simpa using hb')

#print axioms XuGap.originalAngular_powerError
end XuGap
