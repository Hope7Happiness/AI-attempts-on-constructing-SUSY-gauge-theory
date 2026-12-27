import XuGap.DirectionalMatch

/-!
# Primitives in a bounded region at unit separation

The source weighted space is E. Each map in tests is a linear
locality test after a compact time smear. One can vary the smear,
the separated probe and the two external vectors. Fixed boosts and
parity act on E. The maps from point fields need only be compatible
on the finite list of local tensors used in the calculation.
-/
open Filter
noncomputable section
namespace XuGap

structure Region (E : Type*) [NormedAddCommGroup E] [NormedSpace ℂ E] where
  tests : Set (E →L[ℂ] ℂ)
  boost : ℝ → E →L[ℂ] E
  parity : E →L[ℂ] E

variable {E H : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
  [NormedAddCommGroup H] [NormedSpace ℂ H] (C : Region E)

def Region.Local (x : E) := ∀ l ∈ C.tests, l x = 0

def Region.Admissible (x : E) :=
  C.Local x ∧ C.parity x = x ∧ ∀ t, C.boost t x = (Real.exp (t*2) : ℂ) • x

theorem Region.local_add {x y : E} (hx : C.Local x) (hy : C.Local y) : C.Local (x+y) := by
  intro l hl
  rw [map_add, hx l hl, hy l hl, add_zero]

theorem Region.add {x y : E} (hx : C.Admissible x) (hy : C.Admissible y) :
    C.Admissible (x+y) := by
  refine ⟨C.local_add hx.1 hy.1, ?_, ?_⟩
  · rw [map_add, hx.2.1, hy.2.1]
  · intro t
    rw [map_add, hx.2.2, hy.2.2, smul_add]

theorem Region.energy (x : E) (cut : ℝ → E →L[ℂ] H) (c : ℝ) (m : ℕ)
    (hc : ∀ L, 0 ≤ L → ‖cut L‖ ≤ c * (1 + L)^m) (L : ℝ) (hL : 0 ≤ L) :
    ‖cut L x‖ ≤ (c * ‖x‖) * (1 + L)^m := by
  calc
    _ ≤ c * (1 + L)^m * ‖x‖ := (cut L).le_of_opNorm_le (hc L hL) _
    _ = _ := by ring

variable [NormedSpace ℝ E] [CompleteSpace E] (F : FinitePart)

theorem Region.local_ray (M : WilsonWord E) (h : ∀ t, 0 ≤ t → C.Local (M.field t)) :
    C.Local (M.integrated F) := by
  intro l hl
  exact M.kernel F l (fun t ht => h t ht l hl)

theorem Region.radial (M : WilsonWord E) (h : ∀ t, 0 ≤ t → C.Admissible (M.field t)) :
    C.Admissible (M.integrated F) := by
  refine ⟨C.local_ray F M (fun t ht => (h t ht).1), ?_, ?_⟩
  · exact M.integral_map F C.parity M (fun t ht => (h t ht).2.1)
  · intro s
    exact M.eigen F (C.boost s) (ContinuousLinearMap.id ℂ E) _
      (fun t ht => (h t ht).2.2 s)

variable {V : Type*} [AddCommGroup V] [Module ℂ V] {q : Module.End ℂ V}

omit [NormedSpace ℝ E] [CompleteSpace E] in
theorem Region.point (B : PointBoost q) (i : V →ₗ[ℂ] E) (x : V)
    (h : C.Local (i x)) (hp : C.parity (i x) = i (B.parity x))
    (hb : ∀ t, C.boost t (i x) = i (B.act t x))
    (he : B.parity x = x) (hw : B.Weight 2 x) : C.Admissible (i x) := by
  refine ⟨h, hp.trans (congrArg i he), fun t => ?_⟩
  rw [hb, hw, map_smul]

variable {Ω A B I Z : Type*} [MeasurableSpace Ω]
  [NormedAddCommGroup A] [InnerProductSpace ℂ A]
  [NormedAddCommGroup B] [InnerProductSpace ℂ B]
  {D : AngularExpansion Ω A B} {P : Separated I V}
  {N : AngularWord P (B × Z)} {z : Z} {p : Module.End ℂ V}
  [FiniteDimensional ℂ A] [FiniteDimensional ℂ B]

theorem AngularMotion.point_weights (G : AngularMotion D N z p q) (w : Ω) (J : PointBoost q)
    (hpar : ∀ b k, J.parity (G.M.field b k) = G.M.field b k)
    (hstab : ∀ t, ∃ (T : Module.End ℂ B) (R R' : Module.End ℂ A),
      (∀ b, D.d (T b) = R (D.d b)) ∧
      (∀ b, D.d (LinearMap.adjoint T b) = R' (D.d b)) ∧ R (D.ev w) = D.ev w ∧
      ∀ b k, J.act t (G.M.field b k) = (Real.exp (t*2) : ℂ) • G.M.field (T b) k) :
    J.parity (G.primitive F w) = G.primitive F w ∧ J.Weight 2 (G.primitive F w) := by
  refine ⟨?_, fun t => ?_⟩
  · simpa only [one_smul] using G.fixed F w J.parity 1 (fun b k => by
      rw [hpar, one_smul])
  · obtain ⟨T,R,R',hd,ha,he,h⟩ := hstab t
    exact G.weight F w (J.act t) _ T R R' hd ha he h

#print axioms XuGap.Region.local_add
#print axioms XuGap.Region.add
#print axioms XuGap.Region.energy
#print axioms XuGap.Region.local_ray
#print axioms XuGap.Region.radial
#print axioms XuGap.Region.point
#print axioms XuGap.AngularMotion.point_weights

end XuGap
