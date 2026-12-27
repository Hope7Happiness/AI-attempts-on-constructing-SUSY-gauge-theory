import XuGap.TwoSiteWeights

/-!
# Unit separation from the local relation, Xu §5, equation (initial)

This version for two sites composes the mean, spin selection,
angular operation, common Wilson matching and radial displacement.
It does not require a primitive in the chosen boost eigenspace
or an angular inverse as an input.
-/
open Filter
noncomputable section
namespace XuGap

variable {E H V X : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
  [NormedAddCommGroup H] [NormedSpace ℂ H]
  [NormedSpace ℝ E] [CompleteSpace E] [NormedSpace ℝ H] [CompleteSpace H]
  [AddCommGroup V] [Module ℂ V] [AddCommGroup X] [Module ℂ X]

structure TwoSites (C : Region E) (X : Type*) [AddCommGroup X] [Module ℂ X] where
  D : SiteProduct C X
  s : Fin 2 → X
  a : Fin 2 → X
  e : Fin 2 → X
  b : Fin 2 → X
  hs : ∀ i, D.Component 0 1 (s i)
  ha : ∀ i, D.Component (3/2) (-1) (a i)
  he : ∀ i, D.Component (1/2) (-1) (e i)
  hb : ∀ i, D.Component 2 1 (b i)

variable {C : Region E}

def TwoSites.word (r : TwoSites C X) : E :=
  r.D.pair (r.b 0) (r.s 1) + r.D.pair (r.s 0) (r.b 1) +
    (r.D.pair (r.e 0) (r.a 1) - r.D.pair (r.a 0) (r.e 1))

omit [NormedSpace ℝ E] [CompleteSpace E] in
theorem TwoSites.admissible (r : TwoSites C X) : C.Admissible r.word :=
  r.D.two_site (r.hs 0) (r.hs 1) (r.ha 0) (r.ha 1) (r.he 0) (r.he 1) (r.hb 0) (r.hb 1)

variable {Ω A B I Z T W J : Type*} [MeasurableSpace Ω]
  [NormedAddCommGroup A] [InnerProductSpace ℂ A] [FiniteDimensional ℂ A]
  [NormedAddCommGroup B] [InnerProductSpace ℂ B] [FiniteDimensional ℂ B]
  [AddCommGroup Z] [Module ℂ Z] [AddCommGroup T] [Module ℂ T]
  [AddCommGroup W] [Module ℂ W]
  {D : AngularExpansion Ω A B} {P : Separated I V} {S : DottedSpin V Z}
  {R : RotationFields V} {A' : RotationTests T} {φ : T →ₗ[ℂ] V →ₗ[ℂ] W} {z : Z}
  {K : UnitGradient D S P E} {F : FinitePart} {g : DottedFrame S z R.q}
  {u : Fin 2 → ℂ} {L : PointBoost R.q} {shell : RotationShell R A' φ J}
  (A₀ : CollisionDescent K F g u L shell)
  (G : AngularMotion D K.N z (R.along u) R.q)

theorem CollisionDescent.initial (C : Region E)
    (U : WilsonWord H) (M : WilsonWord E) (p q : E →L[ℂ] H) (j : V →ₗ[ℂ] H)
    (match_ray : ∀ᶠ t in atTop, (∑ k, U.c k t • U.O k) =
      j ((∑ i, u i • (A₀.U i).localSum () t) + G.U.localSum (D.ev K.w) t))
    (hr : ∀ t, 0 ≤ t → HasDerivAt U.field
      (-(p ((K.ray z).field t) + q (M.field t))) t)
    (hp : ∀ x ∈ ({S.fundamental K.v z, K.angular F z, g.higher K.v} : Set V),
      j (R.along u x) = p (K.i x))
    (hq : ∀ x ∈ ({A₀.primitive, G.primitive F K.w} : Set V), j (R.q x) = q (K.i x))
    (hc : ∀ x ∈ ({A₀.primitive, G.primitive F K.w} : Set V),
      C.Local (K.i x) ∧ C.parity (K.i x) = K.i (L.parity x) ∧
      ∀ t, C.boost t (K.i x) = K.i (L.act t x))
    (hpar : ∀ b k, L.parity (G.M.field b k) = G.M.field b k)
    (hstab : ∀ t, ∃ (T' : Module.End ℂ B) (R' R'' : Module.End ℂ A),
      (∀ b, D.d (T' b) = R' (D.d b)) ∧
      (∀ b, D.d (LinearMap.adjoint T' b) = R'' (D.d b)) ∧ R' (D.ev K.w) = D.ev K.w ∧
      ∀ b k, L.act t (G.M.field b k) = (Real.exp (t*2) : ℂ) • G.M.field (T' b) k)
    (hm : ∀ t, 0 ≤ t → ∃ r : TwoSites C X, M.field t = r.word) :
    ∃ Z', U.field 0 = p (K.gradient F z) + q Z' + p (K.i (g.higher K.v)) ∧
      C.Admissible Z' ∧ S.High (g.higher K.v) := by
  have h₀ := hc A₀.primitive (by simp)
  have h₁ := hc (G.primitive F K.w) (by simp)
  have hw := G.point_weights F K.w L hpar hstab
  refine K.unit_separation F g u G C U M A₀.U p q j A₀.primitive
    A₀.identity match_ray hr hp hq
    (C.point L K.i _ h₀.1 h₀.2.1 h₀.2.2 A₀.weights.1 A₀.weights.2)
    (C.point L K.i _ h₁.1 h₁.2.1 h₁.2.2 hw.1 hw.2) ?_
  intro t ht
  obtain ⟨r,h⟩ := hm t ht
  rw [h]
  exact r.admissible

#print axioms XuGap.TwoSites.admissible
#print axioms XuGap.CollisionDescent.initial

end XuGap
