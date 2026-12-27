import XuGap.DirectionalSite
import XuGap.RadialDescent

/-!
# Differentiating separated products on test functions

The topology is placed on the smearing data. Only a tested ordered
product must extend continuously in the two smears. Neither an
operator norm on the common domain nor multiplication of weighted
operators is used. The orbits for the scalar are already centered.
-/
noncomputable section
namespace XuGap

variable {R V H : Type} [Ring R] [Algebra ℂ R]
  [NormedAddCommGroup V] [NormedSpace ℝ V]
  [NormedAddCommGroup H] [NormedSpace ℂ H] [NormedSpace ℝ H]
  {Q P T : R}

/-- Smear translation along the positive spatial axis, in a norm
controlling the finite set of test function seminorms used here. -/
structure TestOrbit (T : R) (A : ℝ → R) (V : Type) [NormedAddCommGroup V]
    [NormedSpace ℝ V] where
  test : ℝ → V
  speed : ℝ → V
  field : V →ₗ[ℝ] R
  smooth : ∀ u, HasDerivAt test (speed u) u
  value : ∀ u, field (test u) = A u
  covariance : ∀ u, field (speed u) = translationAction T (A u)

variable {A B : ℝ → R} (X : TestOrbit T A V) (Y : TestOrbit T B V)
  (read : R →ₗ[ℂ] H)

/-- Just one matrix of test products is needed for each ordered pair. -/
def TestOrbit.Paired : Prop :=
  ∃ K : V →L[ℝ] V →L[ℝ] H, ∀ f g, K f g = read (X.field f * Y.field g)

theorem TestOrbit.opposite (h : X.Paired Y read) (u : ℝ) :
    HasDerivAt (fun t => read (A t * B (-t)))
      (read (translationAction T (A u) * B (-u) - A u * translationAction T (B (-u)))) u := by
  obtain ⟨K,hK⟩ := h
  have hf := K.hasFDerivAt.comp_hasDerivAt u (X.smooth u)
  have hg := (Y.smooth (-u)).scomp u (hasDerivAt_id' u).neg
  have e := hf.clm_apply hg
  simpa only [Function.comp_apply, Function.comp_def, neg_smul, one_smul,
    map_neg, map_add, mul_neg, hK, X.value, X.covariance, Y.value, Y.covariance, map_sub, sub_eq_add_neg] using e

/-- Translations of the two ordered products in W. -/
structure PairTests (x y : ℝ → SeparatedSite Q P T) (v : ℂ)
    (read : R →ₗ[ℂ] H) (V : Type) [NormedAddCommGroup V] [NormedSpace ℝ V] where
  ax : TestOrbit T (fun t => (x t).a) V
  ay : TestOrbit T (fun t => (y t).a) V
  sx : TestOrbit T (fun t => ((x t).center v).s) V
  sy : TestOrbit T (fun t => ((y t).center v).s) V
  left : ax.Paired sy read
  right : sx.Paired ay read

variable {x y : ℝ → SeparatedSite Q P T} {v : ℂ} {read : R →ₗ[ℂ] H}
  (D : PairTests x y v read V)

include D in
theorem PairTests.derivative (u : ℝ) :
    HasDerivAt (fun t => read ((x t).W (y (-t)) v))
      (read ((x u).relative (y (-u)) v)) u := by
  have e := (D.ax.opposite D.sy read D.left u).add (D.sx.opposite D.ay read D.right u)
  simpa only [SeparatedSite.W, SeparatedSite.U, SeparatedSite.center, SeparatedSite.relative,
    map_add, map_sub, map_smul, translationAction_one, smul_zero, sub_zero] using e

/-- Positive half-distance for the first site when t = log r. -/
def halfDistance (t : ℝ) := Real.exp t / 2

include D in
theorem PairTests.log_derivative (t : ℝ) :
    HasDerivAt (fun s => read ((x (halfDistance s)).W (y (-halfDistance s)) v))
      (halfDistance t • read ((x (halfDistance t)).relative (y (-halfDistance t)) v)) t :=
  (D.derivative (halfDistance t)).scomp t ((Real.hasDerivAt_exp t).div_const 2)

#print axioms XuGap.TestOrbit.opposite
#print axioms XuGap.PairTests.derivative
#print axioms XuGap.PairTests.log_derivative

end XuGap
