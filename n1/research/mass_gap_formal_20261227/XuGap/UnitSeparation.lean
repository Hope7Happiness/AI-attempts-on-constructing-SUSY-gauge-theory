import XuGap.UnitPrimitive

/-!
# Unit separation, Xu §5 and Appendix B.3

Fix w, one reference primitive, and both first displacement words
before choosing the null spinor. Their sum K is linear on the entire
dotted spinor space. Both weighted spaces may depend on a common
finite tensor list. Compatibility of the actions is used only on
the displayed point fields.
-/
open Filter
noncomputable section
namespace XuGap

variable {Ω A B I V Z E H : Type*} [MeasurableSpace Ω]
  [NormedAddCommGroup A] [InnerProductSpace ℂ A]
  [NormedAddCommGroup B] [InnerProductSpace ℂ B]
  [FiniteDimensional ℂ A] [FiniteDimensional ℂ B]
  [AddCommGroup V] [Module ℂ V] [AddCommGroup Z] [Module ℂ Z]
  [NormedAddCommGroup E] [NormedSpace ℂ E]
  [NormedAddCommGroup H] [NormedSpace ℂ H]
  [NormedSpace ℝ E] [CompleteSpace E] [NormedSpace ℝ H] [CompleteSpace H]
  {P : Separated I V}

structure UnitGradient (D : AngularExpansion Ω A B) (J : DottedSpin V Z)
    (P : Separated I V) (E : Type*) [NormedAddCommGroup E] [NormedSpace ℂ E] where
  w : Ω
  v : V
  i : V →ₗ[ℂ] E
  N : AngularWord P (B × Z)
  L : B → I → ℝ → Z →ₗ[ℂ] ℂ
  hL : ∀ b j z, N.test (b,z) j =ᶠ[atTop] fun t => L b j t z
  ray : Z → WilsonWord E
  lin : ℝ → Z →ₗ[ℂ] E
  hlin : ∀ z t, 0 ≤ t → (ray z).field t = lin t z

variable {D : AngularExpansion Ω A B} {J : DottedSpin V Z}
  (K : UnitGradient D J P E) (F : FinitePart)

def UnitGradient.angular : Z →ₗ[ℂ] V := K.N.linear F (D.lift K.w) K.L K.hL

def UnitGradient.gradient : Z →ₗ[ℂ] E :=
  K.i.comp (J.fundamental K.v + K.angular F) + integratedLinear F K.ray K.lin K.hlin

theorem UnitGradient.apply (z : Z) : K.gradient F z =
    K.i (J.fundamental K.v z + K.angular F z) + (K.ray z).integrated F := rfl

theorem UnitGradient.locality (C : Region E) (z : Z)
    (hp : C.Local (K.i (J.fundamental K.v z))) (ha : C.Local (K.i (K.angular F z)))
    (hr : ∀ t, 0 ≤ t → C.Local ((K.ray z).field t)) :
    C.Local (K.gradient F z) := by
  rw [K.apply, map_add]
  exact C.local_add (C.local_add hp ha) (C.local_ray F _ hr)

variable {R : RotationFields V} {z : Z} (g : DottedFrame J z R.q) (u : Fin 2 → ℂ)
  (G : AngularMotion D K.N z (R.along u) R.q)

theorem UnitGradient.unit_separation (C : Region E)
    (U : WilsonWord H) (M : WilsonWord E) (W : Fin 2 → AngularWord P Unit)
    (p q : E →L[ℂ] H) (j : V →ₗ[ℂ] H) (X : V)
    (hpoint : meanComponent F W u = R.along u (J.fundamental K.v z) +
      R.q X + R.along u (g.higher K.v))
    (match_ray : ∀ᶠ t in atTop, (∑ k, U.c k t • U.O k) =
      j ((∑ i, u i • (W i).localSum () t) + G.U.localSum (D.ev K.w) t))
    (hr : ∀ t, 0 ≤ t → HasDerivAt U.field
      (-(p ((K.ray z).field t) + q (M.field t))) t)
    (hp : ∀ x ∈ ({J.fundamental K.v z, K.angular F z, g.higher K.v} : Set V),
      j (R.along u x) = p (K.i x))
    (hq : ∀ x ∈ ({X, G.primitive F K.w} : Set V), j (R.q x) = q (K.i x))
    (hx : C.Admissible (K.i X)) (ha : C.Admissible (K.i (G.primitive F K.w)))
    (hm : ∀ t, 0 ≤ t → C.Admissible (M.field t)) :
    ∃ Z', U.field 0 = p (K.gradient F z) + q Z' + p (K.i (g.higher K.v)) ∧
      C.Admissible Z' ∧ J.High (g.higher K.v) := by
  refine ⟨K.i X + K.i (G.primitive F K.w) + M.integrated F, ?_,
    C.add (C.add hx ha) (C.radial F _ hm), g.high K.v⟩
  have hG : G.U.part F (D.ev K.w) =
      R.along u (K.angular F z) + R.q (G.primitive F K.w) :=
    G.displacement F K.w K.L K.hL
  rw [unit_from_ray p q U (K.ray z) M F hr, U.directional F j W u G.U _ match_ray,
    hpoint, hG, K.apply]
  simp only [map_add, hp _ (Set.mem_insert _ _), hp _ (Set.mem_insert_of_mem _
    (Set.mem_insert _ _)), hp _ (Set.mem_insert_of_mem _ (Set.mem_insert_of_mem _
    (Set.mem_singleton _))), hq _ (Set.mem_insert _ _),
    hq _ (Set.mem_insert_of_mem _ (Set.mem_singleton _))]
  abel

#print axioms XuGap.UnitGradient.apply
#print axioms XuGap.UnitGradient.locality
#print axioms XuGap.UnitGradient.unit_separation

end XuGap
