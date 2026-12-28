import XuGap.RootedGradient

/-!
# From the two-site motions to the input on each real circle

The unfiltered primitive K is fixed before choosing a spinor or
test on the circle. The last two fields of CircleMotion identify
its filtered value and the action of the translation generator.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped ComplexConjugate SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {P : ℝ → H →L[ℂ] H} {Ω : H} {S : ℝ}
    {A : CompressedSpinor H} {v : ℂ} {w : Momentum}
    {K : WeylPair →ₗ[ℂ] ℝ → H →L[ℂ] H}
    {O V : Type} [Ring O] [Algebra ℂ O] [NormedAddCommGroup V] [NormedSpace ℝ V]
    {T : ShellTranslations P Ω}

theorem ShellTranslations.derivative (χ : CompactTransfer) (n : Momentum)
    (L : (H →L[ℂ] H) →L[ℂ] (H →L[ℂ] H))
    {E s : ℝ} (he : 0 < E) (hs : 0 < s) {z : WeylPair}
    (h : ∀ x, HasLineDerivAt ℝ (fun y => T.shift E y (K z E))
      (L (T.shift E x (K z E))) x n) :
    L (T.read χ.test (K z) E s) = T.gradient K z (χ.directional n).test E s := by
  obtain ⟨M,hm⟩ := (T.regular E (K z E)).bdd
  have b : RegularBand (fun x => L (T.shift E x (K z E))) :=
    ⟨L.continuous.comp (T.continuous E _),‖L‖*M,fun x =>
      (L.le_opNorm _).trans (mul_le_mul_of_nonneg_left (hm x) (norm_nonneg _))⟩
  refine Eq.trans ?_ (shell_derivative_eq (T.regular E _) b h (mul_pos hs he)
    (χ.directional_apply n))
  change L (shellRead χ.test (s*E) (fun x => T.shift E x (K z E))) = _
  unfold shellRead
  rw [← L.integral_comp_comm ((T.regular E _).integrable _ _)]
  simp only [map_smul]

structure CircleMotion (O V : Type) [Ring O] [Algebra ℂ O]
    [NormedAddCommGroup V] [NormedSpace ℝ V]
    (T : ShellTranslations P Ω) (S : ℝ) (A : CompressedSpinor H)
    (v : ℂ) (w : Momentum) (K : WeylPair →ₗ[ℂ] ℝ → H →L[ℂ] H)
    (u : WeylPair) (χ : CompactTransfer) where
  Q : ℝ → H →L[ℂ] H
  charge : ∀ E : ℝ, 0 < E → E ≤ 1 →
    ‖Q E‖ ≤ 2*√E ∧ Q E Ω = 0 ∧ Commute (P E) (Q E)
  M : ℝ → ℝ → ℝ → H →L[ℂ] H
  W : ℝ → ℝ → H →L[ℂ] H
  Z : ℝ → ℝ → H →L[ℂ] H
  Y : ℝ → ℝ → H →L[ℂ] H
  pair : ScaledPairFrame O V P Ω S χ (spinRay u) v Q M W
  terms : UnitTerms P Ω S χ (spinRay u) Z Y
  g : ℝ → ℝ → RayGradient O (H →L[ℂ] H) WeylPair
  B : ℝ → ℝ → WeylPair →ₗ[ℂ] (H →L[ℂ] H)
  N : ℝ → ℝ → WeylPair → ℝ → H →L[ℂ] H
  limit : ∀ E, 0 < E → E ≤ 1 → ∀ s, 0 < s → s ≤ S → ∀ z,
    RayLimit (log E⁻¹) (fun j t => (g E s).word j t z) (N E s z)
  site : ∀ E he hu s hs ht,
    (g E s).Realizes (pair.motion E he hu s hs ht) (conj u)
  start : ∀ E he hu s hs ht, (pair.motion E he hu s hs ht).U =
    pair.p E (B E s (conj u)) + bandAct (Q E) false (Z E s) + Y E s
  plus : ∀ E he hu s hs ht, (pair.motion E he hu s hs ht).plus =
    shellRead χ.test (s*E) (fun x => T.orbit A u E (x + (1/2:ℝ) • w))
  minus : ∀ E he hu s hs ht, (pair.motion E he hu s hs ht).minus =
    shellRead χ.test (s*E) (fun x => T.orbit A u E (x + -((1/2:ℝ) • w)))
  primitive : ∀ E : ℝ, 0 < E → E ≤ 1 → ∀ s : ℝ, 0 < s → s ≤ S →
    integratedPrimitive B N E s (conj u) = T.read χ.test (K (conj u)) E s
  generator : ∀ E, 0 < E → E ≤ 1 → ∀ x,
    HasLineDerivAt ℝ (fun y => T.shift E y (K (conj u) E))
      (pair.p E (T.shift E x (K (conj u) E))) x (spinRay u)

def CircleData (O V : Type) [Ring O] [Algebra ℂ O] [NormedAddCommGroup V] [NormedSpace ℝ V]
    (T : ShellTranslations P Ω) (S : ℝ) (A : CompressedSpinor H) (v : ℂ)
    (w : Momentum) : Prop :=
  ∃ K : WeylPair →ₗ[ℂ] ℝ → H →L[ℂ] H, ∀ u : WeylPair, spinRay u 0 = 1 →
    ⟪w,spinRay u⟫_ℝ = 0 → ∀ χ : CompactTransfer,
    (∀ k ∈ tsupport χ.f, ⟪k,spinRay u⟫_ℝ ≠ 0) →
    Nonempty (CircleMotion O V T S A v w K u χ)

theorem CircleData.rooted (d : CircleData O V T S A v w)
    (hp : ∀ E, 0 < E → ‖P E‖ ≤ 1) : T.RootedGradient S A v w := by
  obtain ⟨K,hK⟩ := d
  refine ⟨K,fun u hu hw χ hχ => ?_⟩
  obtain ⟨c⟩ := hK u hu hw χ hχ
  obtain ⟨R,r⟩ := χ.patch _ hχ
  have a : ∀ E, 0 < E → E ≤ 1 → RegularBand (T.orbit A u E) :=
    fun E _ _ => T.regular E _
  have e := c.pair.rooted c.g c.B c.N c.limit c.terms r w (conj u) hp c.charge
    a c.site c.start c.plus c.minus
  apply e.congr
  intro E he hb s hs ht
  rw [c.primitive E he hb s hs ht,T.derivative χ _ _ he hs (c.generator E he hb)]

#print axioms XuGap.ShellTranslations.derivative
#print axioms XuGap.CircleData.rooted

end XuGap
