import XuGap.CollisionDescent

/-!
# Boost and parity of the two-site primitive

Use the ordered product at the first and second sites. Its locality
and covariance are tested on spaces of fields with these fixed
supports. No product on the completed weighted space is required.
-/
noncomputable section
namespace XuGap
variable {E V : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
  [AddCommGroup V] [Module ℂ V]

structure SiteProduct (C : Region E) (V : Type*) [AddCommGroup V] [Module ℂ V] where
  pair : V →ₗ[ℂ] V →ₗ[ℂ] E
  act : ℝ → Module.End ℂ V
  parity : Module.End ℂ V
  support : ∀ x y, C.Local (pair x y)
  par : ∀ x y, C.parity (pair x y) = pair (parity x) (parity y)
  cov : ∀ t x y, C.boost t (pair x y) = pair (act t x) (act t y)

variable {C : Region E} (D : SiteProduct C V)

def SiteProduct.Component (j : ℝ) (ε : ℂ) (x : V) :=
  D.parity x = ε • x ∧ ∀ t, D.act t x = (Real.exp (t*j) : ℂ) • x

theorem SiteProduct.product {x y : V} {j k : ℝ} {ε δ : ℂ}
    (hx : D.Component j ε x) (hy : D.Component k δ y)
    (he : ε * δ = 1) (hw : j+k = 2) : C.Admissible (D.pair x y) := by
  refine ⟨D.support _ _, ?_, fun t => ?_⟩
  · rw [D.par, hx.1, hy.1, D.pair.map_smul, LinearMap.smul_apply, map_smul,
      smul_smul, he, one_smul]
  · rw [D.cov, hx.2, hy.2, D.pair.map_smul, LinearMap.smul_apply, map_smul,
      smul_smul, ← Complex.ofReal_mul, ← Real.exp_add, ← mul_add, hw]

theorem Region.neg {x : E} (h : C.Admissible x) : C.Admissible (-x) := by
  refine ⟨fun l hl => ?_, ?_, fun t => ?_⟩
  · rw [map_neg, h.1 l hl, neg_zero]
  · rw [map_neg, h.2.1]
  · rw [map_neg, h.2.2, smul_neg]

/-- x and y have fixed noncoincident offsets. The displacements
are included in e and b. The same proof applies with centered s. -/
theorem SiteProduct.two_site {sx sy ax ay ex ey bx by' : V}
    (hsx : D.Component 0 1 sx) (hsy : D.Component 0 1 sy)
    (hax : D.Component (3/2) (-1) ax) (hay : D.Component (3/2) (-1) ay)
    (hex : D.Component (1/2) (-1) ex) (hey : D.Component (1/2) (-1) ey)
    (hbx : D.Component 2 1 bx) (hby : D.Component 2 1 by') :
    C.Admissible (D.pair bx sy + D.pair sx by' + (D.pair ex ay - D.pair ax ey)) := by
  rw [sub_eq_add_neg]
  exact C.add (C.add (D.product hbx hsy (by norm_num) (by norm_num))
    (D.product hsx hby (by norm_num) (by norm_num)))
      (C.add (D.product hex hay (by norm_num) (by norm_num))
        (Region.neg (D.product hax hey (by norm_num) (by norm_num))))

#print axioms XuGap.SiteProduct.product
#print axioms XuGap.Region.neg
#print axioms XuGap.SiteProduct.two_site

end XuGap
