import XuGap.InnerMotion
import XuGap.TransferIdentity
import XuGap.Initial

/-!
# The two-site transfer identity from the collision, Xu §5

The same tested field at unit separation joins two limiting procedures.
Both are deduced by displacing the constituent smears and taking their
limits. The coefficient multiplying a is inverted on tests only.
-/
open Filter MeasureTheory
open scoped InnerProductSpace
noncomputable section
namespace XuGap

variable {E H V X Z O B' : Type}
  [NormedAddCommGroup E] [NormedSpace ℂ E] [CompleteSpace E]
  [NormedAddCommGroup H] [NormedSpace ℂ H] [CompleteSpace H]
  [AddCommGroup V] [Module ℂ V] [AddCommGroup X] [Module ℂ X]
  [AddCommGroup Z] [Module ℂ Z] [Ring O] [Algebra ℂ O]
  [NormedAddCommGroup B'] [NormedSpace ℝ B']
  {Ω A B I T W J : Type} [MeasurableSpace Ω]
  [NormedAddCommGroup A] [InnerProductSpace ℂ A] [FiniteDimensional ℂ A]
  [NormedAddCommGroup B] [InnerProductSpace ℂ B] [FiniteDimensional ℂ B]
  [AddCommGroup T] [Module ℂ T] [AddCommGroup W] [Module ℂ W]
  {D : AngularExpansion Ω A B} {P : Separated I V} {S : DottedSpin V Z}
  {R : RotationFields V} {A' : RotationTests T} {φ : T →ₗ[ℂ] V →ₗ[ℂ] W} {z : Z}
  {K : UnitGradient D S P E} {F : FinitePart} {g : DottedFrame S z R.q}
  {u : Fin 2 → ℂ} {L : PointBoost R.q} {shell : RotationShell R A' φ J}
  (A₀ : CollisionDescent K F g u L shell)
  (G : AngularMotion D K.N z (R.along u) R.q)

theorem CollisionDescent.main_identity (C : Region E)
    (U : WilsonWord H) (M : WilsonWord E) (p q : E →L[ℂ] H) (j : V →ₗ[ℂ] H)
    (match_ray : ∀ᶠ t in atTop, (∑ k, U.c k t • U.O k) =
      j ((∑ i, u i • (A₀.U i).localSum () t) + G.U.localSum (D.ev K.w) t))
    (inside : InnerMotion O B' p q U (K.ray z) M)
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
    (hm : ∀ t, 0 ≤ t → ∃ r : TwoSites C X, M.field t = r.word)
    {v : ℂ} (root : v^2 = A₀.ξ) (nonzero : A₀.ξ ≠ 0)
    {r : ℝ} (hr : 1 ≤ r) (outside : MotionLimit O B' v p q (Real.log r))
    (join : outside.U = U.field 0) (B₀ : RayGradient O E Z) (N : Z → ℝ → E)
    (limit : ∀ z, RayLimit (Real.log r) (fun j t => B₀.word j t z) (N z))
    (hz : B₀.Realizes outside z)
    (f : CompactTransfer) (axis : Ω → Momentum)
    {a : Momentum → H} (ha : Continuous a) {c : ℝ} (hb : ∀ x, ‖a x‖ ≤ c)
    (hx : outside.plus = offsetRead a ((1/2:ℝ) • axis K.w) f)
    (hy : outside.minus = offsetRead a (-((1/2:ℝ) • axis K.w)) f) :
    v ≠ 0 ∧ ∃ Z', C.Admissible Z' ∧ S.High (g.higher K.v) ∧
      offsetRead a 0 (f.root v (axis K.w)) =
        p ((K.gradient F + B₀.integrated N (Real.log_nonneg hr) limit) z) +
        q (Z' + ∫ t in (0:ℝ)..Real.log r, outside.M t) + p (K.i (g.higher K.v)) - outside.W := by
  have h₀ := hc A₀.primitive (by simp)
  have h₁ := hc (G.primitive F K.w) (by simp)
  have hw := G.point_weights F K.w L hpar hstab
  have hX := C.point L K.i _ h₀.1 h₀.2.1 h₀.2.2 A₀.weights.1 A₀.weights.2
  have hY := C.point L K.i _ h₁.1 h₁.2.1 h₁.2.2 hw.1 hw.2
  have hM : C.Admissible (M.integrated F) := by
    apply C.radial F M
    intro t ht
    obtain ⟨s,hs⟩ := hm t ht
    rw [hs]
    exact s.admissible
  refine ⟨fun h => nonzero (root.symm.trans (by rw [h, zero_pow (by decide)])),
    K.i A₀.primitive + K.i (G.primitive F K.w) + M.integrated F,
    C.add (C.add hX hY) hM, g.high K.v, ?_⟩
  refine outside.transfer hr B₀ N limit z hz (K.gradient F) _ _ ?_ f _ ha hb hx hy
  have hG : G.U.part F (D.ev K.w) = R.along u (K.angular F z) + R.q (G.primitive F K.w) :=
    G.displacement F K.w K.L K.hL
  rw [join, inside.unit F, U.directional F j A₀.U u G.U _ match_ray, A₀.identity, hG, K.apply]
  simp only [map_add, hp _ (Set.mem_insert _ _), hp _ (Set.mem_insert_of_mem _
    (Set.mem_insert _ _)), hp _ (Set.mem_insert_of_mem _ (Set.mem_insert_of_mem _
    (Set.mem_singleton _))), hq _ (Set.mem_insert _ _),
    hq _ (Set.mem_insert_of_mem _ (Set.mem_singleton _))]
  abel

#print axioms XuGap.CollisionDescent.main_identity

end XuGap
