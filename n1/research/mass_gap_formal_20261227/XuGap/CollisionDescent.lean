import XuGap.UnitSeparation

/-!
# From the scalar relation to the projected collision

A single scalar relation is assumed in the reference frame.
In a moving frame the first descent is supplied only at nonzero
separation in the Euclidean mean. Rotation and boost hypotheses
are given on the separate components, before forming their difference.
-/
open Filter
noncomputable section
namespace XuGap

variable {Ω A B I V Z E T W J : Type*} [MeasurableSpace Ω]
  [NormedAddCommGroup A] [InnerProductSpace ℂ A]
  [NormedAddCommGroup B] [InnerProductSpace ℂ B]
  [AddCommGroup V] [Module ℂ V] [AddCommGroup Z] [Module ℂ Z]
  [AddCommGroup T] [Module ℂ T] [AddCommGroup W] [Module ℂ W]
  [NormedAddCommGroup E] [NormedSpace ℂ E]
  {D : AngularExpansion Ω A B} {P : Separated I V} {S : DottedSpin V Z}
  {R : RotationFields V} {A' : RotationTests T} {φ : T →ₗ[ℂ] V →ₗ[ℂ] W} {z : Z}
  (K : UnitGradient D S P E) (F : FinitePart) (g : DottedFrame S z R.q)
  (u : Fin 2 → ℂ) (C : PointBoost R.q) (shell : RotationShell R A' φ J)

structure CollisionDescent where
  Φ : AngularWord P Unit
  U : Fin 2 → AngularWord P Unit
  one : V
  ξ : ℂ
  scalar : Φ.part F () - ξ • one = S.q K.v
  target : S.target (Φ.part F () - ξ • one) = Φ.part F () - ξ • one
  invariant : g.act (Φ.part F () - ξ • one) = Φ.part F () - ξ • one
  Q : I → I
  L : Fin 2 → I → I
  move_q : ∀ j x, P.eval j (R.q x) = P.eval (Q j) x
  move_p : ∀ i j x, P.eval j (R.p i x) = P.eval (L i j) x
  descent : ∀ i j, (U i).test () (Q j) =ᶠ[atTop] Φ.test () (L i j)
  constant : ∀ i, R.p i one = 0
  t : Fin 2 → ℂ
  nonzero : ∀ i, t i ≠ 0
  spin_U : ∀ i, shell.rotation ((U i).part F ()) = t i • (U i).part F ()
  spin_Y : ∀ i, shell.rotation (R.p i (g.Y K.v)) = t i • R.p i (g.Y K.v)
  weight_U : C.Weight (3/2) (meanComponent F U u)
  odd_U : C.parity (meanComponent F U u) = -meanComponent F U u
  weight_Y : C.Weight (1/2) (g.Y K.v)
  odd_Y : C.parity (g.Y K.v) = -g.Y K.v
  derivative : ∀ s x, C.act s (R.along u x) =
    (Real.exp s : ℂ) • R.along u (C.act s x)
  even_p : ∀ x, C.parity (R.along u x) = R.along u (C.parity x)

variable {K F g u C shell} (A₀ : CollisionDescent K F g u C shell)

theorem CollisionDescent.select :
    ∃ X, meanComponent F A₀.U u =
      R.along u (S.fundamental K.v z) + R.q X + R.along u (g.higher K.v) ∧
      C.Weight 2 X ∧ C.parity X = X := by
  have h := g.project_root K.v _ A₀.scalar A₀.target A₀.invariant
  have e := shell.contract_mean F A₀.Φ A₀.U A₀.Q A₀.L A₀.move_q A₀.move_p
    A₀.descent A₀.one (g.Y K.v) A₀.ξ h A₀.constant A₀.t A₀.nonzero
    A₀.spin_U A₀.spin_Y u
  exact C.point_primitive g K.v u _ e A₀.weight_U A₀.odd_U A₀.weight_Y
    A₀.odd_Y A₀.derivative A₀.even_p

def CollisionDescent.primitive : V := A₀.select.choose

theorem CollisionDescent.identity :
    meanComponent F A₀.U u = R.along u (S.fundamental K.v z) +
      R.q A₀.primitive + R.along u (g.higher K.v) := A₀.select.choose_spec.1

theorem CollisionDescent.weights :
    C.parity A₀.primitive = A₀.primitive ∧ C.Weight 2 A₀.primitive :=
  ⟨A₀.select.choose_spec.2.2,A₀.select.choose_spec.2.1⟩

#print axioms XuGap.CollisionDescent.select
#print axioms XuGap.CollisionDescent.identity
#print axioms XuGap.CollisionDescent.weights

end XuGap
