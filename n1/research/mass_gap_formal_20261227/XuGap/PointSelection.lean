import XuGap.DottedSpin

/-!
# From the Euclidean mean to an even weight-two primitive

The mean is taken on both sides of the separated first descent.
Use the rotation identity before contracting the undotted component.
The projection of the primitive takes place only after contraction.
-/
open Filter
noncomputable section
namespace XuGap

variable {V I Z T W J : Type*} [AddCommGroup V] [Module ℂ V]
  [AddCommGroup T] [Module ℂ T] [AddCommGroup W] [Module ℂ W]
  [AddCommGroup Z] [Module ℂ Z]
  {P : Separated I V} {D : DottedSpin V Z} {R : RotationFields V}
  {A : RotationTests T} {φ : T →ₗ[ℂ] V →ₗ[ℂ] W}

def RotationFields.along (R : RotationFields V) (u : Fin 2 → ℂ) : Module.End ℂ V :=
  ∑ i, u i • R.p i

def meanComponent (F : FinitePart) (U : Fin 2 → AngularWord P Unit)
    (u : Fin 2 → ℂ) : V := ∑ i, u i • (U i).part F ()

theorem RotationShell.contract_mean (S : RotationShell R A φ J)
    (F : FinitePart) (Φ : AngularWord P Unit) (U : Fin 2 → AngularWord P Unit)
    (Q : I → I) (L : Fin 2 → I → I)
    (hq : ∀ j v, P.eval j (R.q v) = P.eval (Q j) v)
    (hp : ∀ i j v, P.eval j (R.p i v) = P.eval (L i j) v)
    (h : ∀ i j, (U i).test () (Q j) =ᶠ[atTop] Φ.test () (L i j))
    (one Y : V) (ξ : ℂ) (hΦ : Φ.part F () - ξ • one = R.q Y)
    (h1 : ∀ i, R.p i one = 0)
    (t : Fin 2 → ℂ) (ht : ∀ i, t i ≠ 0)
    (hw : ∀ i, S.rotation ((U i).part F ()) = t i • (U i).part F ())
    (hy : ∀ i, S.rotation (R.p i Y) = t i • R.p i Y) (u : Fin 2 → ℂ) :
    ∃ X, meanComponent F U u = R.along u Y + R.q X := by
  have hu (i : Fin 2) : R.q ((U i).part F ()) = R.p i (Φ.part F ()) :=
    (U i).mean_relation F Φ () () _ _ Q (L i) hq (hp i) (h i)
  obtain ⟨X,hX⟩ := S.collision _ one Y ξ _ hu hΦ h1 t ht (fun i => by
    rw [map_sub, hw, hy, smul_sub])
  refine ⟨∑ i, u i • X i, ?_⟩
  simp only [meanComponent, hX, RotationFields.along, LinearMap.sum_apply,
    LinearMap.smul_apply, map_sum, map_smul, smul_add, Finset.sum_add_distrib]

theorem PointBoost.point_primitive (B : PointBoost R.q)
    {z : Z} (g : DottedFrame D z R.q) (v : V) (u : Fin 2 → ℂ) (U : V)
    (h : ∃ X, U = R.along u (g.Y v) + R.q X)
    (hu : B.Weight (3/2) U) (ho : B.parity U = -U)
    (hy : B.Weight (1/2) (g.Y v)) (he : B.parity (g.Y v) = -g.Y v)
    (hd : ∀ t x, B.act t (R.along u x) =
      (Real.exp t : ℂ) • R.along u (B.act t x))
    (hp : ∀ x, B.parity (R.along u x) = R.along u (B.parity x)) :
    ∃ X, U = R.along u (D.fundamental v z) + R.q X + R.along u (g.higher v) ∧
      B.Weight 2 X ∧ B.parity X = X := by
  obtain ⟨x,hx⟩ := h
  have eq : R.q x = U - R.along u (g.Y v) := by rw [hx, add_sub_cancel_left]
  have hw : B.Weight (3/2) (R.q x) := by
    intro t
    rw [eq, map_sub, hu, hd, hy, map_smul, smul_smul, ← Complex.ofReal_mul,
      ← Real.exp_add, show t + t*(1/2) = t*(3/2) by ring, smul_sub]
  have hodd : B.parity (R.q x) = -R.q x := by
    rw [eq, map_sub, ho, hp, he, map_neg]
    abel
  obtain ⟨X,hX,hB,hP⟩ := B.select x hw hodd
  refine ⟨X, ?_, hB, hP⟩
  rw [hX, hx, g.split, map_add]
  abel

#print axioms XuGap.RotationShell.contract_mean
#print axioms XuGap.PointBoost.point_primitive

end XuGap
